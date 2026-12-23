#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=cmdfts; N=${1:-12}; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.4 --innodb-buffer-pool-size=2G --innodb-log-file-size=1G --innodb-flush-log-at-trx-commit=2 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc"
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html -v "$ICI":/b:ro $E -e HOME=/tmp wordpress:cli-php8.4 php -d memory_limit=1G /usr/local/bin/wp "$@"; }
sql() { docker exec $P-db mariadb -uroot -pbanc -N wp -e "$1"; }
i=0; until docker run --rm --network $P-net phpbanc-fpm php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","root","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
docker run -d --name $P-wp --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null; sleep 4
docker exec $P-wp sh -c 'mkdir -p wp-content/mu-plugins; chown 33:33 wp-content/mu-plugins'; docker cp mu.php $P-wp:/var/www/html/wp-content/mu-plugins/mu.php >/dev/null
wp core install --url=http://$P-wp --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null; wp plugin install woocommerce --version=11.4.0 --activate >/dev/null; wp rewrite structure '/%postname%/' >/dev/null
wp eval 'WC_Install::newly_installed(); WC_Install::create_pages(); update_option("woocommerce_coming_soon","no"); update_option("woocommerce_custom_orders_table_data_sync_enabled","no"); update_option("woocommerce_custom_orders_table_enabled","yes"); flush_rewrite_rules();' >/dev/null
wp eval-file /b/prepare.php | tee brut/etat.txt; wp eval-file /b/multiplie.php; wp eval 'wp_cache_flush(); $GLOBALS["wpdb"]->query("DELETE FROM wp_options WHERE option_name LIKE \"_transient%\"");'; sql 'OPTIMIZE TABLE wp_wc_order_addresses, wp_woocommerce_order_items' >/dev/null; sql 'ANALYZE TABLE wp_wc_orders, wp_wc_order_addresses, wp_wc_orders_meta, wp_woocommerce_order_items' >/dev/null
{ echo "WordPress $(wp core version)"; echo "WooCommerce $(wp plugin get woocommerce --field=version)"; docker exec $P-wp php -r 'echo "PHP ", PHP_VERSION, "\n";'; echo "MariaDB $(docker exec $P-db mariadbd --version | sed -E 's/.*Ver ([0-9.]+).*/\1/')"; } | tee brut/versions.txt
taille() { docker exec $P-db sh -c 'cd /var/lib/mysql/wp; echo "$(cat wp_wc_order_addresses.ibd wp_woocommerce_order_items.ibd | wc -c) $(cat FTS_*.ibd fts_*.ibd 2>/dev/null | wc -c)"'; }
mesure() { docker run --rm --network $P-net -v "$ICI/cherche.php":/c.php:ro phpbanc-fpm php /c.php $N $1 "$CLIENT" >> brut/mesures.tsv; }
CLIENT=$(sql "SELECT CONCAT(first_name, ' ', last_name) FROM wp_wc_order_addresses WHERE last_name REGEXP 'c57Z[0-9]{2}\$' ORDER BY order_id LIMIT 1"); : > brut/mesures.tsv; : > brut/index.txt; echo "commandes $(sql 'SELECT COUNT(*) FROM wp_wc_orders')" >> brut/index.txt; echo "avant $(taille)" >> brut/index.txt; mesure sans
t=$(date +%s); wp option update woocommerce_hpos_fts_index_enabled yes >/dev/null; echo "duree $(( $(date +%s) - t ))" >> brut/index.txt; echo "options $(wp option get woocommerce_hpos_fts_index_enabled) $(wp option get woocommerce_hpos_address_fts_index_created) $(wp option get woocommerce_hpos_order_item_fts_index_created)" >> brut/index.txt
echo "apres $(taille)" >> brut/index.txt; sql "SHOW INDEX FROM wp_wc_order_addresses WHERE Index_type='FULLTEXT'" | cut -f3 | sort -u >> brut/index.txt; mesure avec; cat brut/index.txt; wc -l brut/mesures.tsv
