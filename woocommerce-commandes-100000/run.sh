#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=cmd100k; N=${1:-15}; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net -e MARIADB_ROOT_PASSWORD=banc mariadb:11.4 --innodb-buffer-pool-size=2G --innodb-log-file-size=1G --innodb-flush-log-at-trx-commit=2 >/dev/null
env_() { echo "-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=$1 -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc"; }
wp() { local b=$1; shift; docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html -v "$ICI":/b:ro $(env_ $b) -e HOME=/tmp wordpress:cli-php8.4 php -d memory_limit=1G /usr/local/bin/wp "$@"; }
i=0; until docker run --rm --network $P-net phpbanc-fpm php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","root","banc")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
for m in hpos posts; do docker exec $P-db mariadb -uroot -pbanc -e "CREATE DATABASE $m"; docker run -d --name $P-$m --network $P-net -v $P-wp:/var/www/html $(env_ $m) wordpress:7.2-php8.4-apache >/dev/null; sleep 4; done
docker exec $P-hpos sh -c 'mkdir -p wp-content/mu-plugins; chown 33:33 wp-content/mu-plugins'; docker cp mu.php $P-hpos:/var/www/html/wp-content/mu-plugins/mu.php >/dev/null
for m in hpos posts; do wp $m core install --url=http://$P-$m --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null; done
wp hpos plugin install woocommerce --version=11.4.0 >/dev/null
prep() { local m=$1; wp $m plugin activate woocommerce >/dev/null; wp $m rewrite structure '/%postname%/' >/dev/null; wp $m eval 'WC_Install::newly_installed(); WC_Install::create_pages(); update_option("woocommerce_coming_soon","no"); update_option("woocommerce_custom_orders_table_data_sync_enabled","no"); update_option("woocommerce_custom_orders_table_enabled", "'$([ $m = hpos ] && echo yes || echo no)'"); flush_rewrite_rules();' >/dev/null; echo "$m $(wp $m eval-file /b/prepare.php)"; }
prep hpos > brut/etat-hpos.txt & prep posts > brut/etat-posts.txt & wait; cat brut/etat-*.txt
{ echo "WordPress $(wp hpos core version)"; echo "WooCommerce $(wp hpos plugin get woocommerce --field=version)"; docker exec $P-hpos php -r 'echo "PHP ", PHP_VERSION, "\n";'; docker exec $P-db mariadb --version; } | tee brut/versions.txt
: > brut/volumes.tsv; : > brut/mesures.tsv
q() { docker exec $P-hpos curl -s -o /tmp/r.html -w '%{http_code}' -H "X-Banc: $2" "http://$P-$1$3"; docker exec $P-hpos sh -c "grep -oE '<!-- banc [0-9.]+ ms [0-9]+' /tmp/r.html | tail -1 | cut -d' ' -f3,5; grep -cE '$4' /tmp/r.html" | tr '\n' ' '; }
serie() { # volume
  local CL; CL=$(wp hpos user get client7 --field=ID)
  for k in $(seq 0 $N); do for m in $([ $((k%2)) = 0 ] && echo hpos posts || echo posts hpos); do
    if [ $m = hpos ]; then L='/wp-admin/admin.php?page=wc-orders'; R='&s='$2'&search-filter=customers'; R2='&s=client7%40example.test&search-filter=all'; else L='/wp-admin/edit.php?post_type=shop_order'; R='&s='$2; R2='&s=client7%40example.test'; fi
    for c in "liste|1|$L" "en cours|1|$L&$([ $m = hpos ] && echo status || echo post_status)=wc-processing" "recherche nom|1|$L$R" "recherche courriel|1|$L$R2" "compte client|$CL|/my-account/orders/" "création|1|/?cree=1"; do IFS='|' read -r nom u url <<< "$c"; r=$(q $m $u "$url" 'order-preview|woocommerce-orders-table__row '); [ $k = 0 ] || printf '%s\t%s\t%s\t%s\n' "$1" $m "$nom" "$r" >> brut/mesures.tsv; done; done; done; }
for m in hpos posts; do wp $m eval-file /b/volumes.php $m 1000 >> brut/volumes.tsv; done; serie 1000 Durandx
for m in hpos posts; do s=$(date +%s); wp $m eval-file /b/multiplie.php; echo "$m multiplié en $(( $(date +%s) - s )) s"; wp $m eval-file /b/volumes.php $m 100000 >> brut/volumes.tsv; done; serie 100000 Durandc57
wc -l brut/mesures.tsv; docker exec $P-db df -h /var/lib/mysql | tail -1
