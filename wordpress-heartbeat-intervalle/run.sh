#!/bin/bash
# Banc complet : npm install, puis bash run.sh (Docker, Node, Playwright)
set -euo pipefail
cd "$(dirname "$0")"; P=edl-cache-perf-wordpress-hb-; PORT=8471; mkdir -p brut
menage(){ docker rm -f ${P}web ${P}db >/dev/null 2>&1 || true; docker volume rm ${P}wp >/dev/null 2>&1 || true; docker network rm ${P}net >/dev/null 2>&1 || true; }
menage; trap menage EXIT
docker network create ${P}net >/dev/null; docker volume create ${P}wp >/dev/null
E_="-e WORDPRESS_DB_HOST=${P}db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name ${P}db --network ${P}net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
docker run -d --name ${P}web --network ${P}net -p 127.0.0.1:$PORT:80 -v ${P}wp:/var/www/html $E_ wordpress:7.2-php8.4-apache >/dev/null
wp(){ docker run --rm -i --user 33:33 --network ${P}net -v ${P}wp:/var/www/html $E_ wordpress:cli-php8.4 wp "$@"; }
for i in $(seq 1 60); do docker exec ${P}db mariadb -uwp -pbanc wp -e 'SELECT 1' >/dev/null 2>&1 && docker exec ${P}web test -f /var/www/html/wp-config.php && break; sleep 1; done
wp core install --url=http://localhost:$PORT --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email
docker exec ${P}web mkdir -p /var/www/html/wp-content/mu-plugins
docker cp reglage.php ${P}web:/var/www/html/wp-content/mu-plugins/reglage.php
{ echo "WordPress $(wp core version)"; docker exec ${P}web php -r 'echo "PHP ", PHP_VERSION, "\n";'; } | tee brut/versions.txt
BASE=http://localhost:$PORT WEB=${P}web node banc.mjs | tee brut/sortie.txt
