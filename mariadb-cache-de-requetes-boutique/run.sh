#!/bin/bash
# run.sh [passages par page] : voir PROTOCOLE.md (environ 12 minutes)
set -eu
cd "$(dirname "$0")"; P=qcwc; N=${1:-20}; ICI=$PWD; Z=../woocommerce-page-produit-galerie-et-stripe/vendor; O=../wordpress-cache-objet-par-page; [ -s $Z/woocommerce.11.4.1.zip ] || { echo "lancer $Z/recuperer-zips.sh"; exit 1; }
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker volume rm $P-wp $P-data >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp; rm -f brut/*; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null; docker volume create $P-data >/dev/null
base() { docker rm -f $P-db >/dev/null 2>&1 || true; docker run -d --name $P-db --cpus 2 --network $P-net -v $P-data:/var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_ROOT_PASSWORD=banc mariadb:11.4 --innodb-buffer-pool-size=1G "$@" >/dev/null; i=0; until docker exec $P-php php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 90 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done; }
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > .tmp/wp.phar
docker run -d --name $P-php --cpus 4 --network $P-net -v $P-wp:/var/www/html -v "$ICI":/b:ro -v "$ICI/$O":/o:ro -v "$ICI/$Z":/zips:ro --entrypoint sh wordpress:7.2-php8.4-apache -c 'printf "opcache.memory_consumption=256\nopcache.interned_strings_buffer=32\nopcache.max_accelerated_files=20000\nmemory_limit=512M\n" > /usr/local/etc/php/conf.d/zz.ini; exec apache2-foreground' >/dev/null
docker cp .tmp/wp.phar $P-php:/wp.phar >/dev/null; docker exec $P-php sh -c 'chown 33:33 /var/www/html; chmod 644 /wp.phar'; base
x() { docker exec -u 33 -e HOME=/tmp $P-php "$@"; }; wp() { x php -d memory_limit=1G /wp.phar --path=/var/www/html "$@"; }
wp core download --version=7.2 --force >/dev/null; wp config create --dbname=wp --dbuser=wp --dbpass=banc --dbhost=$P-db --skip-check >/dev/null
wp config set DISABLE_WP_CRON true --raw >/dev/null; wp config set WP_HOME http://banc >/dev/null; wp config set WP_SITEURL http://banc >/dev/null
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp theme install /zips/storefront.4.6.2.zip --activate >/dev/null; wp plugin install /zips/woocommerce.11.4.1.zip --activate >/dev/null; wp eval-file /o/peupler.php; wp eval 'WC_Install::create_pages();'; wp config set WP_HTTP_BLOCK_EXTERNAL true --raw >/dev/null
x sh -c 'mkdir -p /var/www/html/wp-content/mu-plugins; cp /o/mu.php /var/www/html/wp-content/mu-plugins/'; wp eval-file /o/multiplie.php 1 49 > brut/catalogue.txt; cat brut/catalogue.txt
{ echo "WordPress $(wp core version)"; echo "WooCommerce $(wp plugin get woocommerce --field=version)"; x php -r 'echo "PHP ", PHP_VERSION, "\n";'; docker exec $P-db mariadb --version | sed -E 's/.*from ([0-9.]+).*/MariaDB \1/'; } > brut/versions.txt; cat brut/versions.txt
for serie in A B; do L="0 64 256"; [ $serie = B ] && L="256 64 0"
  for mo in $L; do if [ $mo = 0 ]; then base; else base --query-cache-type=1 --query-cache-size=${mo}M; fi
    docker restart $P-php >/dev/null; sleep 3; docker exec $P-db mariadb -uroot -pbanc -Ne "SELECT '$serie $mo', @@query_cache_type, @@query_cache_size" >> brut/reglages.txt
    for etat in calme vivante; do
      if [ $etat = vivante ]; then docker exec $P-php rm -f /tmp/stop; docker exec -d -u 33 -e HOME=/tmp $P-php sh -c 'php -d memory_limit=1G /wp.phar --path=/var/www/html eval-file /b/ecrivain.php > /tmp/ecrivain.txt 2>&1'; i=0; until docker exec $P-php grep -q pret /tmp/ecrivain.txt 2>/dev/null; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : écrivain muet"; docker exec $P-php cat /tmp/ecrivain.txt; exit 1; }; sleep 1; done; fi
      d=$(date +%s); docker exec $P-php php /b/client.php 127.0.0.1 $N "{\"serie\":\"$serie\",\"mo\":$mo,\"etat\":\"$etat\"}" >> brut/mesures.jsonl
      if [ $etat = vivante ]; then docker exec $P-php touch /tmp/stop; sleep 2; echo "$serie $mo $(docker exec $P-php tail -1 /tmp/ecrivain.txt) en $(($(date +%s) - d)) s" >> brut/ecritures.txt; docker exec $P-php rm -f /tmp/ecrivain.txt; fi
    done; done; done
cat brut/reglages.txt brut/ecritures.txt; wc -l brut/mesures.jsonl
