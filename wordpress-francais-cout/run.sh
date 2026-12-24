#!/bin/bash
# run.sh [tours] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=wpfr; ICI=$PWD; Z=../woocommerce-page-produit-galerie-et-stripe/vendor; [ -s $Z/woocommerce.11.4.1.zip ] || { echo "lancer $Z/recuperer-zips.sh"; exit 1; }
# nom:langue:format:tampon des chaînes (Mo)
R="anglais::php:32 francais:fr_FR:php:32 francais-mo:fr_FR:mo:32 anglais-8::php:8 francais-8:fr_FR:php:8"; N=$(for r in $R; do echo ${r%%:*}; done)
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db $P-init $(for v in $N; do echo $P-$v; done) >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"; X="define('DISABLE_WP_CRON', true); if (!getenv('BANC_OUVERT')) define('WP_HTTP_BLOCK_EXTERNAL', true);"
docker run -d --name $P-init --network $P-net -v $P-wp:/var/www/html $E -e WORDPRESS_CONFIG_EXTRA="$X" wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html -v "$ICI/$Z":/zips:ro -v "$ICI/../versions-php-woocommerce/peupler.php":/p.php:ro $E -e BANC_OUVERT=1 -e WORDPRESS_CONFIG_EXTRA="$X" -e HOME=/tmp wordpress:cli-php8.4 php -d memory_limit=512M /usr/local/bin/wp "$@"; }
i=0; until docker exec $P-init php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-init test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp theme install /zips/storefront.4.6.2.zip --activate >/dev/null; wp plugin install /zips/woocommerce.11.4.1.zip --activate >/dev/null; wp plugin install wordpress-seo contact-form-7 redirection --activate >/dev/null
wp eval-file /p.php | tee brut/boutique.txt; wp option get woocommerce_cart_page_id > brut/panier.txt
wp language core install fr_FR >/dev/null; wp language plugin install --all fr_FR >/dev/null; wp language theme install storefront fr_FR >/dev/null
docker exec $P-init sh -c 'cd wp-content/languages; for e in mo l10n.php json; do echo "$e $(find . -name "*.$e" | wc -l) $(find . -name "*.$e" -exec cat {} + | wc -c)"; done' | tee brut/fichiers.txt
{ echo "WordPress $(wp core version)"; wp plugin list --status=active --fields=name,version --format=csv | sed 1d | tr , ' '; } | tee brut/versions.txt
docker exec $P-init mkdir -p /var/www/html/wp-content/mu-plugins; docker cp mu.php $P-init:/var/www/html/wp-content/mu-plugins/mu.php >/dev/null; docker rm -f $P-init >/dev/null
for r in $R; do IFS=: read v l f s <<< "$r"; docker run -d --name $P-$v --cpus 4 --network $P-net -v $P-wp:/var/www/html $E -e BANC_LANGUE=$l -e BANC_FORMAT=$f -e WORDPRESS_CONFIG_EXTRA="$X" --entrypoint sh wordpress:7.2-php8.4-apache -c "printf 'memory_limit=512M\nopcache.memory_consumption=512\nopcache.interned_strings_buffer=$s\nopcache.max_accelerated_files=20000\n' > /usr/local/etc/php/conf.d/zz.ini; exec apache2-foreground" >/dev/null; done; sleep 3
docker exec $P-anglais php -r 'echo "PHP ", PHP_VERSION, "\n";' | tee -a brut/versions.txt
docker run --rm --network $P-net -v "$ICI/mesure.php":/m.php:ro -v "$ICI/brut":/r phpbanc-fpm php /m.php ${1:-30} "$(sed -n 's/^produit //p' brut/boutique.txt)" $N > brut/mesures.tsv; wc -l brut/mesures.tsv; cat brut/etat-*.json
