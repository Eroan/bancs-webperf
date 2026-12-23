#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=asmillion; N=${1:-20}; ICI=$PWD; Z=../woocommerce-page-produit-galerie-et-stripe/vendor; [ -s $Z/woocommerce.11.4.1.zip ] || { echo "lancer $Z/recuperer-zips.sh"; exit 1; }
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -f "$ICI/brut/.wp.phar"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null
docker run -d --name $P-db --network $P-net -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 --innodb-buffer-pool-size=512M --innodb-flush-log-at-trx-commit=2 --innodb-log-file-size=512M >/dev/null
docker run -d --name $P-php --network $P-net -v "$ICI":/b:ro -v "$ICI/$Z":/zips:ro --entrypoint sh banc-wp-redis:7.1 -c 'printf "opcache.memory_consumption=256\nopcache.max_accelerated_files=20000\nmemory_limit=512M\n" > /usr/local/etc/php/conf.d/zz.ini; exec apache2-foreground' >/dev/null
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > brut/.wp.phar; docker cp brut/.wp.phar $P-php:/wp.phar >/dev/null; rm -f brut/.wp.phar
docker exec $P-php sh -c 'rm -rf /var/www/html/*; chown 33:33 /var/www/html; chmod 644 /wp.phar'
x() { docker exec -u 33 -e HOME=/tmp $P-php "$@"; }; wp() { x php -d memory_limit=1G /wp.phar --path=/var/www/html "$@"; }
wp core download --version=7.2 >/dev/null; wp config create --dbname=wp --dbuser=wp --dbpass=banc --dbhost=$P-db --skip-check >/dev/null
i=0; until x php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp config set DISABLE_WP_CRON true --raw >/dev/null; wp config set SAVEQUERIES "isset( \$_SERVER['HTTP_X_BANC'] )" --raw >/dev/null
wp core install --url=http://$P-php --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp theme install /zips/storefront.4.6.2.zip --activate >/dev/null; wp plugin install /zips/woocommerce.11.4.1.zip --activate >/dev/null
wp eval 'WC_Install::newly_installed(); update_option( "woocommerce_coming_soon", "no" ); $p = new WC_Product_Simple(); $p->set_name( "Produit" ); $p->set_regular_price( 10 ); $p->save();'
wp config set WP_HTTP_BLOCK_EXTERNAL true --raw >/dev/null; docker exec $P-php sh -c 'mkdir -p /var/www/html/wp-content/mu-plugins; cp /b/mu.php /var/www/html/wp-content/mu-plugins/'
{ echo "WordPress $(wp core version)"; echo "WooCommerce $(wp plugin get woocommerce --field=version)"; echo "Action Scheduler $(wp eval 'echo ActionScheduler_Versions::instance()->latest_version();')"; x php -r 'echo "PHP ", PHP_VERSION, "\n";'; echo "MariaDB $(docker exec $P-db mariadbd --version | sed -E 's/.*Ver ([0-9.]+).*/\1/')"; } | tee brut/versions.txt
: > brut/volumes.tsv; : > brut/gestes.tsv; : > brut/pages.tsv
page() { docker exec $P-php curl -s -o /tmp/r.html -w '%{http_code}\t%{time_total}' -H 'X-Banc: 1' $3 "http://$P-php$2"; printf '\t%s\t%s\n' "$(docker exec $P-php sh -c "grep -oE '<!-- banc [0-9. ]+ fin' /tmp/r.html | tail -1 | cut -d' ' -f3-6")" "$(docker exec $P-php grep -cE "$4" /tmp/r.html || true)"; }
etat() { # terminées retard
  wp eval-file /b/remplir.php $1 $2 | tee -a brut/volumes.tsv; wp eval-file /b/gestes.php "$1+$2" $N >> brut/gestes.tsv
  for k in $(seq 0 $N); do for c in "fiche produit|/?product=produit||single_add_to_cart_button" "écran des actions planifiées|/wp-admin/admin.php?page=wc-status&tab=action-scheduler|-HX-Admin:1|banc_|" "tableau de bord|/wp-admin/index.php|-HX-Admin:1|dashboard-widgets"; do IFS='|' read -r n u h m <<< "$c"; r=$(page "$1+$2" "$u" "$h" "${m%|}"); [ $k = 0 ] || printf '%s\t%s\t%s\n' "$1+$2" "$n" "$r" >> brut/pages.tsv; done; done; }
etat 1000 0; etat 100000 0; etat 1000000 0; etat 1000000 100000; wc -l brut/*.tsv
