#!/bin/bash
# run.sh [tours par phase] : voir PROTOCOLE.md. Image banc-wp-redis:7.1 = wordpress:php8.4-apache (l'extension redis n'est pas employée ici).
set -eu
cd "$(dirname "$0")"; P=wcidx; N=${1:-8}; ICI=$PWD; Z=../woocommerce-page-produit-galerie-et-stripe/vendor; [ -s $Z/woocommerce.11.4.1.zip ] || { echo "lancer $Z/recuperer-zips.sh"; exit 1; }
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -f "$ICI/brut/.wp.phar"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 --innodb-buffer-pool-size=1G >/dev/null
docker run -d --name $P-php --network $P-net -v "$ICI":/b:ro -v "$ICI/$Z":/zips:ro --entrypoint sh banc-wp-redis:7.1 -c 'printf "opcache.memory_consumption=256\nopcache.interned_strings_buffer=32\nopcache.max_accelerated_files=20000\nmemory_limit=512M\n" > /usr/local/etc/php/conf.d/zz.ini; exec apache2-foreground' >/dev/null
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > brut/.wp.phar; docker cp brut/.wp.phar $P-php:/wp.phar >/dev/null; rm -f brut/.wp.phar
docker exec $P-php sh -c 'chown 33:33 /var/www/html; chmod 644 /wp.phar'
x() { docker exec -u 33 -e HOME=/tmp $P-php "$@"; }; wp() { x php -d memory_limit=1G /wp.phar --path=/var/www/html "$@"; }
wp core download --version=7.2 --force >/dev/null; wp config create --dbname=wp --dbuser=wp --dbpass=banc --dbhost=$P-db --skip-check >/dev/null
i=0; until x php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
for c in DISABLE_WP_CRON SAVEQUERIES; do wp config set $c true --raw >/dev/null; done; wp config set WP_HOME http://banc >/dev/null; wp config set WP_SITEURL http://banc >/dev/null
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp theme install /zips/storefront.4.6.2.zip --activate >/dev/null; wp plugin install /zips/woocommerce.11.4.1.zip --activate >/dev/null; wp eval-file /b/peupler.php
wp eval-file /b/multiplie.php 1 49 | tee brut/catalogue.txt; docker exec $P-php sh -c 'mkdir -p /var/www/html/wp-content/mu-plugins; cp /b/mu.php /var/www/html/wp-content/mu-plugins/; chown -R 33:33 /var/www/html/wp-content/mu-plugins'; wp eval-file /b/annonces.php | tee -a brut/catalogue.txt
wp plugin install index-wp-mysql-for-speed --activate >/dev/null; wp config set WP_HTTP_BLOCK_EXTERNAL true --raw >/dev/null
{ echo "WordPress $(wp core version)"; echo "WooCommerce $(wp plugin get woocommerce --field=version)"; echo "Index WP MySQL For Speed $(wp plugin get index-wp-mysql-for-speed --field=version)"; x php -r 'echo "PHP ", PHP_VERSION, "\n";'; echo "MariaDB $(docker exec $P-db mariadb --version | sed -E 's/.*from ([0-9.]+).*/\1/')"; } | tee brut/versions.txt
: > brut/mesures.tsv; : > brut/tables.tsv; : > brut/bascules.txt
for ph in 1 2 3 4; do
  if [ $((ph % 2)) = 1 ]; then e=origine; a=disable; else e=extension; a=enable; fi
  if [ $ph -gt 1 ]; then d=$(date +%s); wp index-mysql $a --all > brut/bascule-$ph.txt 2>&1; echo "$a $(( $(date +%s) - d )) s" >> brut/bascules.txt; fi
  wp eval-file /b/tables.php $e $ph >> brut/tables.tsv; wp eval-file /b/mesure.php $e $ph $N >> brut/mesures.tsv; done
# retour final à l'origine, puis remise des clés du schéma de WordPress par dbDelta
wp index-mysql disable --all >/dev/null 2>&1; wp eval-file /b/tables.php retour 5 >> brut/tables.tsv
wp eval 'require_once ABSPATH . "wp-admin/includes/upgrade.php"; echo implode( "\n", dbDelta( wp_get_db_schema( "blog" ) ) ), "\n";' | tee brut/dbdelta.txt; wp eval-file /b/tables.php dbdelta 6 >> brut/tables.tsv
cat brut/bascules.txt; wc -l brut/mesures.tsv
