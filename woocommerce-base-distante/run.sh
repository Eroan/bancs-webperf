#!/bin/bash
# run.sh [tours] : voir PROTOCOLE.md. Image banc-wp-redis:7.1 = wordpress:php8.4-apache et l'extension redis.
set -eu
cd "$(dirname "$0")"; P=wcdist; N=${1:-15}; ICI=$PWD; Z=../woocommerce-page-produit-galerie-et-stripe/vendor; [ -s $Z/woocommerce.11.4.1.zip ] || { echo "lancer $Z/recuperer-zips.sh"; exit 1; }
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
docker run -d --name $P-redis --network $P-net redis:8.10.2 redis-server --save '' >/dev/null
docker run -d --name $P-php --network $P-net -v "$ICI":/b:ro -v "$ICI/$Z":/zips:ro --entrypoint sh banc-wp-redis:7.1 -c 'printf "opcache.memory_consumption=256\nopcache.interned_strings_buffer=32\nopcache.max_accelerated_files=20000\n" > /usr/local/etc/php/conf.d/zz.ini; exec apache2-foreground' >/dev/null
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > brut/.wp.phar; docker cp brut/.wp.phar $P-php:/wp.phar >/dev/null; rm -f brut/.wp.phar
docker exec $P-php sh -c 'rm -rf /var/www/html/*; chown 33:33 /var/www/html; chmod 644 /wp.phar'
x() { docker exec -u 33 -e HOME=/tmp $P-php "$@"; }; wp() { x php -d memory_limit=1G /wp.phar --path=/var/www/html "$@"; }
wp core download --version=7.2 >/dev/null; wp config create --dbname=wp --dbuser=wp --dbpass=banc --dbhost=$P-db --skip-check --extra-php >/dev/null <<'X'
X
i=0; until x php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp config set DISABLE_WP_CRON true --raw >/dev/null; wp config set WP_REDIS_HOST $P-redis >/dev/null; wp config set WP_REDIS_DISABLED "isset( \$_SERVER['HTTP_X_SANS_REDIS'] )" --raw >/dev/null
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp theme install /zips/storefront.4.6.2.zip --activate >/dev/null; wp plugin install /zips/woocommerce.11.4.1.zip --activate >/dev/null; wp eval-file /b/peupler.php | tee brut/boutique.txt
wp plugin install redis-cache --activate >/dev/null; wp redis enable >/dev/null; docker exec $P-php sh -c 'mkdir -p /var/www/html/wp-content/mu-plugins; cp /b/mu.php /var/www/html/wp-content/mu-plugins/'
echo "$(wp option get woocommerce_cart_page_id) $(wp option get woocommerce_checkout_page_id)" > brut/pages.txt; wp config set WP_HTTP_BLOCK_EXTERNAL true --raw >/dev/null
{ echo "WordPress $(wp core version)"; echo "WooCommerce $(wp plugin get woocommerce --field=version)"; echo "Redis Object Cache $(wp plugin get redis-cache --field=version)"; x php -r 'echo "PHP ", PHP_VERSION, " ; phpredis ", phpversion("redis"), "\n";'; echo "MariaDB $(docker exec $P-db mariadbd --version | sed -E 's/.*Ver ([0-9.]+).*/\1/')"; echo "Redis 8.10.2"; } | tee brut/versions.txt
retard() { docker run --rm --cap-add NET_ADMIN --network container:$1 phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; tc qdisc del dev eth0 root 2>/dev/null; [ $2 = 0 ] || tc qdisc add dev eth0 root netem delay ${2}us limit 20000; echo \"$1 $2 us : \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
: > brut/mesures.tsv; : > brut/reglages.txt; ID=$(sed -n 's/^produit //p' brut/boutique.txt)
for L in 0 500 1500; do retard $P-db $L
  docker run --rm --network $P-net phpbanc-fpm php -r 'mysqli_report(0); $m=mysqli_connect("'$P-db'","wp","banc","wp"); $t=[]; for($i=0;$i<200;$i++){$a=hrtime(true);$m->query("SELECT 1");$t[]=(hrtime(true)-$a)/1e6;} sort($t); printf("%d\tbase\t%.3f\n",'$L',$t[100]);' >> brut/reglages.txt
  for mode in sans voisin distant; do [ $mode = distant ] && [ $L = 0 ] && continue; retard $P-redis $([ $mode = distant ] && echo $L || echo 0)
    docker run --rm --network $P-net -v "$ICI/mesure.php":/m.php:ro -v "$ICI/brut":/r:ro phpbanc-fpm php /m.php $N $ID $L $mode $P-redis >> brut/mesures.tsv; done; done; wc -l brut/mesures.tsv
