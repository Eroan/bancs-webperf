#!/bin/bash
# run.sh [tours] [secondes par cas] : voir PROTOCOLE.md. Image phpbanc-fpm = php:8.4-fpm avec mysqli, redis et igbinary.
set -eu
cd "$(dirname "$0")"; P=wcrobot; N=${1:-3}; D=${2:-20}; ICI=$PWD; Z=../woocommerce-page-produit-galerie-et-stripe/vendor; [ -s $Z/woocommerce.11.4.1.zip ] || { echo "lancer $Z/recuperer-zips.sh"; exit 1; }
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -f "$ICI/brut/.wp.phar"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 --innodb-buffer-pool-size=1G >/dev/null
docker run -d --name $P-redis --network $P-net redis:8.10.2 redis-server --save '' >/dev/null
docker run -d --name $P-php --network $P-net -v "$ICI":/b:ro -v "$ICI/$Z":/zips:ro --entrypoint sh phpbanc-fpm -c 'printf "opcache.memory_consumption=256\nopcache.interned_strings_buffer=32\nopcache.max_accelerated_files=20000\nmemory_limit=256M\n" > /usr/local/etc/php/conf.d/zz.ini; exec php-fpm -F -y /b/fpm.conf' >/dev/null
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > brut/.wp.phar; docker cp brut/.wp.phar $P-php:/wp.phar >/dev/null; rm -f brut/.wp.phar
docker exec $P-php sh -c 'mkdir -p /var/www/html; chown 33:33 /var/www/html; chmod 644 /wp.phar'
x() { docker exec -u 33 -e HOME=/tmp $P-php "$@"; }; wp() { x php -d memory_limit=1G /wp.phar --path=/var/www/html "$@"; }
wp core download --version=7.2 >/dev/null; wp config create --dbname=wp --dbuser=wp --dbpass=banc --dbhost=$P-db --skip-check >/dev/null
i=0; until x php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp config set WP_HOME http://banc >/dev/null; wp config set WP_SITEURL http://banc >/dev/null; wp config set DISABLE_WP_CRON true --raw >/dev/null; wp config set WP_REDIS_HOST $P-redis >/dev/null
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp theme install /zips/storefront.4.6.2.zip --activate >/dev/null; wp plugin install /zips/woocommerce.11.4.1.zip --activate >/dev/null; wp eval-file /b/peupler.php
wp wc palt regenerate --force >/dev/null 2>&1 || wp wc palt regenerate; wp wc palt enable >/dev/null 2>&1 || true
wp plugin install redis-cache --activate >/dev/null; wp config set WP_HTTP_BLOCK_EXTERNAL true --raw >/dev/null
wp redis enable >/dev/null; wp eval-file /b/multiplie.php 1 49 | tee brut/catalogue.txt
docker update --cpus 2 $P-php >/dev/null
docker run -d --name $P-nginx --network $P-net -v "$ICI/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null; sleep 1
{ echo "WordPress $(wp core version)"; echo "WooCommerce $(wp plugin get woocommerce --field=version)"; x php -r 'echo "PHP ", PHP_VERSION, "\n";'; docker exec $P-nginx nginx -v 2>&1 | sed 's/.*nginx\//nginx /'; echo "PHP limité à $(docker inspect -f '{{.HostConfig.NanoCpus}}' $P-php | cut -c1) cœurs"; } | tee brut/versions.txt
docker run --rm --network $P-net -v "$ICI/charge.mjs":/c.mjs:ro node:24-alpine node /c.mjs $N $D > brut/mesures.jsonl; wc -l brut/mesures.jsonl
