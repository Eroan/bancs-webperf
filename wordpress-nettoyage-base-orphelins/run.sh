#!/bin/bash
# Essai fonctionnel des commandes de nettoyage : bash run.sh ; sortie dans brut/sortie.txt
set -euo pipefail
cd "$(dirname "$0")"; P=edl-cache-perf-wordpress-nb-; ICI=$PWD; mkdir -p brut
menage(){ docker rm -f ${P}web ${P}db >/dev/null 2>&1 || true; docker volume rm ${P}wp >/dev/null 2>&1 || true; docker network rm ${P}net >/dev/null 2>&1 || true; }
menage; trap menage EXIT
docker network create ${P}net >/dev/null; docker volume create ${P}wp >/dev/null
E_="-e WORDPRESS_DB_HOST=${P}db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name ${P}db --network ${P}net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
docker run -d --name ${P}web --network ${P}net -v ${P}wp:/var/www/html $E_ wordpress:7.2-php8.4-apache >/dev/null
wp(){ docker run --rm -i --user 33:33 --network ${P}net -v ${P}wp:/var/www/html -v "$ICI":/b:ro $E_ wordpress:cli-php8.4 wp "$@" </dev/null; }
sql(){ docker exec -i ${P}db mariadb --default-character-set=utf8mb4 -uwp -pbanc wp; }
for i in $(seq 1 60); do docker exec ${P}db mariadb -uwp -pbanc wp -e 'SELECT 1' >/dev/null 2>&1 && docker exec ${P}web test -f /var/www/html/wp-config.php && break; sleep 1; done
wp core install --url=http://localhost --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
{
  echo "WordPress $(wp core version) ; $(wp cli version)"; docker exec ${P}db mariadb --version
  wp eval-file /b/remplir.php
  echo '## avant'; sql < compter.sql
  echo '$ wp transient delete --expired'; wp transient delete --expired
  echo '$ wp transient delete --expired --network'; wp transient delete --expired --network
  echo '$ wp post delete $(wp post list --post_type=any --post_status=trash --format=ids) --force'; wp post delete $(wp post list --post_type=any --post_status=trash --format=ids) --force
  echo '$ wp comment delete $(wp comment list --status=spam --format=ids) --force'; wp comment delete $(wp comment list --status=spam --format=ids) --force
  echo '## après WP-CLI'; sql < compter.sql
  sql < supprimer.sql
  echo '## après SQL'; sql < compter.sql
  echo '## témoins'; wp eval-file /b/temoins.php
} 2>&1 | tee brut/sortie.txt
