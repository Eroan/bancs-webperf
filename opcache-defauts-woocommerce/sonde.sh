#!/bin/bash
# sonde.sh : la sonde sans opcache_get_status() (fonction désactivée, comme chez SpinupWP) reconnaît-elle un cache saturé ? Troisième appel après trois tours des pages du banc
set -eu
cd "$(dirname "$0")"; P=ocsonde; ICI=$PWD; Z=../woocommerce-page-produit-galerie-et-stripe/vendor; N="defaut memoire cles"
menage() { docker rm -f $P-db $P-defaut $P-memoire $P-cles >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; }
trap menage EXIT; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"; X="define('DISABLE_WP_CRON', true); define('WP_HTTP_BLOCK_EXTERNAL', true);"
for r in defaut:128:8:10000 memoire:48:8:10000 cles:512:32:900; do IFS=: read v m s f <<< "$r"; docker run -d --name $P-$v --network $P-net -v $P-wp:/var/www/html $E -e WORDPRESS_CONFIG_EXTRA="$X" --entrypoint sh wordpress:php8.6-apache -c "printf 'memory_limit=512M\ndisable_functions=opcache_get_status,opcache_get_configuration\nopcache.memory_consumption=$m\nopcache.interned_strings_buffer=$s\nopcache.max_accelerated_files=$f\n' > /usr/local/etc/php/conf.d/zz.ini; exec docker-entrypoint.sh apache2-foreground" >/dev/null; i=0; until docker exec $P-$v test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || exit 1; sleep 0.5; done; done
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html -v "$ICI/$Z":/zips:ro $E -e WORDPRESS_CONFIG_EXTRA="$X" -e HOME=/tmp wordpress:cli-php8.4 php -d memory_limit=512M /usr/local/bin/wp "$@"; }
i=0; until docker exec $P-defaut php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || exit 1; sleep 1; done
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null; wp theme install /zips/storefront.4.6.2.zip --activate >/dev/null; wp plugin install /zips/woocommerce.11.4.1.zip --activate >/dev/null
docker cp sonde.php $P-defaut:/var/www/html/sonde.php >/dev/null; sleep 3
for v in $N; do for i in 1 2 3; do for u in '/?p=1' '/?post_type=product' '/wp-login.php' '/sonde.php'; do docker exec $P-$v curl -s -o /tmp/s -H 'Host: banc' "http://127.0.0.1$u"; done; done; echo "== $v"; docker exec $P-$v cat /tmp/s; done | tee brut/sonde.txt
