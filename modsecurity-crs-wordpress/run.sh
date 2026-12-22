#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"; B="$PWD"; X=bancwaf; mkdir -p brut vendor
menage() { docker rm -f -v $X-db $X-wp $X-defaut $X-greffon $X-greffon-pl2 $X-exception $X-ancien-format >/dev/null 2>&1 || true; docker volume rm $X-www >/dev/null 2>&1 || true; docker network rm $X >/dev/null 2>&1 || true; }
menage; trap menage EXIT
for f in before config; do [ -f vendor/wordpress-rule-exclusions-$f.conf ] || curl -sf -o vendor/wordpress-rule-exclusions-$f.conf https://raw.githubusercontent.com/coreruleset/wordpress-rule-exclusions-plugin/v1.2.0/plugins/wordpress-rule-exclusions-$f.conf; done
docker network create $X >/dev/null; docker volume create $X-www >/dev/null
V="-e WORDPRESS_DB_HOST=$X-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp"
docker run -d --name $X-db --network $X --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.8 >/dev/null
docker run -d --name $X-wp --network $X --network-alias wp.banc.test -v $X-www:/var/www/html $V wordpress:7.2-php8.4-apache >/dev/null
P=/etc/modsecurity.d/owasp-crs
G="-v $B/vendor/wordpress-rule-exclusions-before.conf:$P/plugins/wordpress-rule-exclusions-before.conf:ro -v $B/vendor/wordpress-rule-exclusions-config.conf:$P/plugins/wordpress-rule-exclusions-config.conf:ro"
relais() { n=$1; shift; docker run -d --name $X-$n --network $X --network-alias $n.banc.test -e BACKEND=http://$X-wp:80 "$@" owasp/modsecurity-crs:nginx >/dev/null; }
relais defaut; relais greffon $G; relais greffon-pl2 $G -e BLOCKING_PARANOIA=2
relais exception $G -e MODSEC_REQ_BODY_NOFILES_LIMIT=1048576 -v "$B/exception.conf:$P/rules/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf:ro"
relais ancien-format $G -v "$B/ancien-format.conf:$P/rules/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf:ro"
docker run --rm --network $X -v $X-www:/var/www/html -v "$B":/b:ro --user 33:33 -e HOME=/tmp $V wordpress:cli-php8.4 bash /b/scenario.sh > brut/serie.txt 2>brut/erreurs.txt || { tail -5 brut/serie.txt brut/erreurs.txt; docker logs $X-greffon 2>&1 | tail -5; exit 1; }
for n in defaut greffon greffon-pl2 exception ancien-format; do docker logs $X-$n 2>/dev/null | grep '^{"transaction"' > brut/audit-$n.jsonl || true; done
docker exec $X-defaut awk 'NR==2' $P/crs-setup.conf > brut/version-crs.txt
python3 epurer.py
python3 synthese.py | tee RESULTATS.md
