#!/bin/bash
# Banc redis-object-cache-acl-info (non chronométré) : WordPress 7.1.5 + MariaDB 11.8 + Redis 8.12.1, utilisateur ACL
# limité à son préfixe, avec ou sans +info, sous Redis Object Cache 3.0.0 puis 3.0.2.
# Tout ce qui est créé est préfixé bw-acl- et retiré en fin de banc ; le mot de passe ACL est tiré au hasard et jamais écrit.
set -uo pipefail
cd "$(dirname "$0")"
H=$(date -u +%Y-%m-%dT%H-%M); J="brut/serie-$H.jsonl"; : > "$J"
e() { python3 -c 'import json,sys; print(json.dumps(dict(zip(sys.argv[1::2], sys.argv[2::2])), ensure_ascii=False))' "$@" >> "$J"; }
nettoie() { docker rm -f bw-acl-wp bw-acl-db bw-acl-rd > /dev/null 2>&1; docker network rm bw-acl-net > /dev/null 2>&1; }
nettoie
docker build -q -t bw-acl-wp-redis . > /dev/null || { echo "construction en échec"; exit 1; }
docker network create bw-acl-net > /dev/null
docker run -d --name bw-acl-db --network bw-acl-net -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.8 > /dev/null
docker run -d --name bw-acl-rd --network bw-acl-net redis:8.12.1 > /dev/null
docker run -d --name bw-acl-wp --network bw-acl-net -e WORDPRESS_DB_HOST=bw-acl-db -e WORDPRESS_DB_USER=root \
  -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp bw-acl-wp-redis > /dev/null
pret=0
for i in $(seq 1 60); do
  docker exec bw-acl-wp test -f /var/www/html/wp-config.php 2>/dev/null \
    && docker exec bw-acl-wp php -r 'exit(@mysqli_connect("bw-acl-db","root","banc","wp") ? 0 : 1);' 2>/dev/null && { pret=1; break; }
  sleep 2
done
[ "$pret" = 1 ] || { echo "WordPress ou MariaDB pas prêt"; nettoie; exit 1; }
wpc() { docker exec bw-acl-wp wp --allow-root --path=/var/www/html "$@"; }
R() { docker exec bw-acl-rd redis-cli "$@" | tr -d '\r'; }
recharge() { docker exec bw-acl-wp apache2ctl -k graceful 2>/dev/null; sleep 2; }
wpc core install --url=http://localhost --title=banc --admin_user=admin --admin_password="banc-$RANDOM$RANDOM" \
  --admin_email=admin@exemple.com --skip-email > /dev/null
wpc config set WP_REDIS_HOST bw-acl-rd > /dev/null
e wordpress "$(wpc core version)" php "$(docker exec bw-acl-wp php -r 'echo PHP_VERSION;')" \
  phpredis "$(docker exec bw-acl-wp php -r 'echo phpversion("redis");')" redis "$(R INFO server | grep -o 'redis_version:[0-9.]*' | cut -d: -f2)" \
  wp_cli "$(wpc cli version | cut -d' ' -f2)"
PW="banc-$RANDOM$RANDOM$RANDOM"
for v in 3.0.0 3.0.2; do
  wpc plugin install redis-cache --version=$v --force --activate > /dev/null 2>&1
  wpc config delete WP_REDIS_PASSWORD > /dev/null 2>&1; wpc config set WP_REDIS_PREFIX site2: > /dev/null; recharge
  wpc redis enable --force > /dev/null 2>&1 || wpc redis update-dropin > /dev/null 2>&1
  for regle in "sans +info|+@all -@dangerous" "avec +info|+@all -@dangerous +info"; do
    nom="${regle%%|*}"; cmds="${regle#*|}"
    R ACL DELUSER site2 > /dev/null; R FLUSHALL > /dev/null; R ACL LOG RESET > /dev/null
    R ACL SETUSER site2 on ">$PW" resetkeys '~site2:*' resetchannels $cmds > /dev/null
    wpc config set WP_REDIS_PASSWORD "['site2','$PW']" --raw > /dev/null; recharge
    page=$(docker exec bw-acl-wp curl -sL -o /tmp/page.html -w '%{http_code} %{num_redirects}' 'http://localhost/?p=1')
    msg=$(docker exec bw-acl-wp grep -c 'Error establishing a Redis connection' /tmp/page.html)
    sortie=$(wpc redis status 2>&1)
    st=$(printf '%s\n' "$sortie" | grep -E '^Status:|Error establishing' | head -1 | cut -c1-80)
    noperm=$(printf '%s\n' "$sortie" | grep -o 'NOPERM[^`]*' | head -1)
    refus=$(R ACL LOG 20 | grep -A1 '^object$' | grep -v -e '^object$' -e '^--$' | sort | uniq -c | awk '{printf "%s×%s ", $1, $2}' | sed 's/ $//')
    e version_demandee "$v" version_lue "$(docker exec bw-acl-wp sed -n "s/^ \* Version: *//p" /var/www/html/wp-content/plugins/redis-cache/redis-cache.php | head -1)" regle "$nom" acl "$cmds" \
      page "$page" message_erreur_dans_la_page "$msg" wp_redis_status "$st" erreur_redis "${noperm:-}" \
      cles_prefixe "$(R --scan --pattern 'site2:*' | wc -l | tr -d ' ')" commandes_refusees "${refus:-aucune}"
  done
done
grep -q "$PW" "$J" && { echo "MOT DE PASSE DANS LE BRUT : série retirée"; rm -f "$J"; nettoie; exit 1; }
nettoie
python3 synthese.py "$J"
