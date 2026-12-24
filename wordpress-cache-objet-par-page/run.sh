#!/bin/bash
# run.sh [tours] : voir PROTOCOLE.md. Image banc-wp-redis:7.1 = wordpress:php8.4-apache + phpredis 6 et igbinary.
set -eu
cd "$(dirname "$0")"; P=wpobj; N=${1:-30}; ICI=$PWD; Z=../woocommerce-page-produit-galerie-et-stripe/vendor; [ -s $Z/woocommerce.11.4.1.zip ] || { echo "lancer $Z/recuperer-zips.sh"; exit 1; }
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -f "$ICI/brut/.wp.phar"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --cpus 1 --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 --innodb-buffer-pool-size=1G >/dev/null
docker run -d --name $P-redis --network $P-net redis:8.10.2 redis-server --save '' --appendonly no --maxmemory 512mb --maxmemory-policy allkeys-lru >/dev/null
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > brut/.wp.phar
for v in avec sans; do docker run -d --name $P-$v --cpus 4 --network $P-net -e BANC_CACHE=$v -v $P-wp:/var/www/html -v "$ICI":/b:ro -v "$ICI/$Z":/zips:ro --entrypoint sh banc-wp-redis:7.1 -c 'printf "opcache.memory_consumption=256\nopcache.interned_strings_buffer=32\nopcache.max_accelerated_files=20000\nmemory_limit=512M\n" > /usr/local/etc/php/conf.d/zz.ini; exec apache2-foreground' >/dev/null; docker cp brut/.wp.phar $P-$v:/wp.phar >/dev/null; done; rm -f brut/.wp.phar
docker exec $P-avec sh -c 'chown 33:33 /var/www/html; chmod 644 /wp.phar'
x() { docker exec -u 33 -e HOME=/tmp $P-avec "$@"; }; wp() { x php -d memory_limit=1G /wp.phar --path=/var/www/html "$@"; }
wp core download --version=7.2 --force >/dev/null; wp config create --dbname=wp --dbuser=wp --dbpass=banc --dbhost=$P-db --skip-check >/dev/null
i=0; until x php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp config set DISABLE_WP_CRON true --raw >/dev/null; wp config set WP_HOME http://banc >/dev/null; wp config set WP_SITEURL http://banc >/dev/null; wp config set WP_REDIS_HOST $P-redis >/dev/null; wp config set WP_REDIS_DISABLED "getenv('BANC_CACHE') !== 'avec'" --raw >/dev/null
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp theme install /zips/storefront.4.6.2.zip --activate >/dev/null; wp plugin install /zips/woocommerce.11.4.1.zip --activate >/dev/null; wp eval-file /b/peupler.php; wp eval 'WC_Install::create_pages();'
wp option get woocommerce_cart_page_id > brut/panier.txt; wp option get woocommerce_myaccount_page_id > brut/compte.txt; wp eval 'echo wc_get_product_id_by_sku( "SKU7" );' > brut/produit.txt
wp plugin install redis-cache --activate >/dev/null; wp redis enable >/dev/null; wp config set WP_HTTP_BLOCK_EXTERNAL true --raw >/dev/null
x sh -c 'mkdir -p /var/www/html/wp-content/mu-plugins; cp /b/mu.php /var/www/html/wp-content/mu-plugins/'
{ echo "WordPress $(wp core version)"; echo "WooCommerce $(wp plugin get woocommerce --field=version)"; echo "Redis Object Cache $(wp plugin get redis-cache --field=version)"; x php -r 'echo "PHP ", PHP_VERSION, "\nphpredis ", phpversion("redis"), "\n";'; echo "Redis $(docker exec $P-redis redis-server --version | sed -E 's/.*v=([0-9.]+).*/\1/')"; echo "MariaDB $(docker exec $P-db mariadb --version | sed -E 's/.*from ([0-9.]+).*/\1/')"; } | tee brut/versions.txt
: > brut/catalogue.txt; for v in avec sans; do docker restart $P-$v >/dev/null; done; sleep 3
serie() { docker exec $P-redis redis-cli flushall >/dev/null; docker run --rm --network $P-net -v "$ICI/mesure.php":/m.php:ro -v "$ICI/brut":/r --entrypoint php banc-wp-redis:7.1 -d memory_limit=512M /m.php $1 $N; docker exec $P-redis redis-cli info memory | grep '^used_memory_human' | sed "s/^/$1 /" >> brut/catalogue.txt; }
serie 200 > brut/mesures.tsv; wp eval-file /b/multiplie.php 1 49 >> brut/catalogue.txt; serie 10000 >> brut/mesures.tsv
docker run --rm --network container:$P-db --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; tc qdisc add dev eth0 root netem delay 1ms; tc qdisc show dev eth0 | head -1" > brut/reglages.txt; serie 10000-distante >> brut/mesures.tsv
cat brut/catalogue.txt; wc -l brut/mesures.tsv
