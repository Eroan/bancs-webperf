#!/bin/bash
# run.sh [tours] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=wcphp; ICI=$PWD; VS="8.1 8.2 8.3 8.4 8.5 8.6"; Z=../woocommerce-page-produit-galerie-et-stripe/vendor; [ -s $Z/woocommerce.11.4.1.zip ] || { echo "lancer $Z/recuperer-zips.sh"; exit 1; }
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db $P-init $(for v in $VS; do echo $P-$v; done) >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"; X="define('DISABLE_WP_CRON', true); define('WP_HTTP_BLOCK_EXTERNAL', true);"
docker run -d --name $P-init --network $P-net -v $P-wp:/var/www/html $E -e WORDPRESS_CONFIG_EXTRA="$X" wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html -v "$ICI/$Z":/zips:ro -v "$ICI/peupler.php":/p.php:ro $E -e WORDPRESS_CONFIG_EXTRA="$X" -e HOME=/tmp wordpress:cli-php8.4 php -d memory_limit=512M /usr/local/bin/wp "$@"; }
i=0; until docker exec $P-init php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-init test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp theme install /zips/storefront.4.6.2.zip --activate >/dev/null; wp plugin install /zips/woocommerce.11.4.1.zip --activate >/dev/null; wp eval-file /p.php | tee brut/boutique.txt; wp option get woocommerce_cart_page_id > brut/panier.txt
: > brut/versions.txt; for v in $VS; do docker run -d --name $P-$v --cpus 4 --network $P-net -v $P-wp:/var/www/html $E -e WORDPRESS_CONFIG_EXTRA="$X" --entrypoint sh wordpress:php$v-apache -c 'printf "opcache.memory_consumption=256\nopcache.interned_strings_buffer=32\nopcache.max_accelerated_files=20000\n" > /usr/local/etc/php/conf.d/zz.ini; exec apache2-foreground' >/dev/null; docker exec $P-$v php -r 'echo PHP_MAJOR_VERSION,".",PHP_MINOR_VERSION,"\t",PHP_VERSION,"\t",PHP_ZTS?"ZTS":"NTS","\n";' >> brut/versions.txt; done; sleep 1; cat brut/versions.txt
docker run --rm --network $P-net -v "$ICI/mesure.php":/m.php:ro -v "$ICI/brut":/r phpbanc-fpm php /m.php ${1:-40} "$(sed -n 's/^produit //p' brut/boutique.txt)" $VS > brut/mesures.tsv; wc -l brut/mesures.tsv; mkdir -p ../compression-niveaux-a-la-volee/fichiers; D=../compression-niveaux-a-la-volee/fichiers/boutique.html; if [ -s $D ]; then rm brut/boutique.html; else mv brut/boutique.html $D; fi # l'entrée du banc de compression ne change plus une fois mesurée
