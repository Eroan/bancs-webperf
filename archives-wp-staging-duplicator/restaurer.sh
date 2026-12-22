#!/bin/bash
# Dans le conteneur web : remonte les deux sites extraits (/tmp/site-w, /tmp/site-d) sur les bases importées.
set -u
wp() { php -d memory_limit=1024M /usr/local/bin/wp --allow-root "$@"; }
for v in w:8081 d:8082; do
  c=${v%:*}; p=${v#*:}; cd "/tmp/site-$c" || exit 1
  if [ "$c" = w ]; then wp core download --skip-content --version=7.2 --quiet; else mkdir -p /tmp/hors-racine && mv dup-installer ./*_installer-backup.php /tmp/hors-racine/; fi
  wp config create --dbname="banc_$c" --dbuser=root --dbpass=banc --dbhost=archwp-db --dbprefix=wp_ --skip-check --quiet
  wp config set WP_HOME "http://127.0.0.1:$p" --quiet; wp config set WP_SITEURL "http://127.0.0.1:$p" --quiet
  wp core verify-checksums --version=7.2 2>&1 | tail -1 | sed "s/^/$c checksums : /"
  echo "$c extensions : $(wp plugin list --fields=name,status --format=csv 2>/dev/null | tail -n +2 | tr '\n' ' ')"
  echo "$c options wpstg : $(wp option list --search='wpstg*' --field=option_name 2>/dev/null | wc -l) ; tables duplicator : $(wp db query --skip-ssl 'show tables' 2>/dev/null | grep -c duplicator)"
  php -S "127.0.0.1:$p" >/dev/null 2>&1 & s=$!; sleep 1
  echo "$c accueil : $(curl -s -o /tmp/page -w '%{http_code}' "http://127.0.0.1:$p/") ; fin du document : $(grep -c '</html>' /tmp/page) ; titre : $(grep -oE '<title>[^<]*' /tmp/page | head -1)"
  kill $s
done
