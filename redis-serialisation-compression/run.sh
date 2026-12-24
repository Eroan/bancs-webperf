#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md ; « --relevé » refait le jeu de valeurs
set -eu
cd "$(dirname "$0")"; P=rcbanc; ICI=$PWD; N=${1:-20}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-web $P-db $P-redis >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null
if [ ! -s brut/jeu.ser ]; then
  docker volume create $P-wp >/dev/null; docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
  E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
  docker run -d --name $P-web --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
  wp() { docker run -i --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html -e HOME=/tmp $E wordpress:cli-php8.4 php -d memory_limit=1024M /usr/local/bin/wp "$@"; }
  i=0; until docker exec $P-web php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-web test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
  wp core install --url=http://$P-web --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
  wp plugin install woocommerce --version=11.4.0 --activate >/dev/null; wp option update woocommerce_coming_soon no >/dev/null
  wp eval '$mots = array_values(array_unique(preg_split("/[^a-z]+/", strtolower(file_get_contents(ABSPATH . "license.txt"))))); mt_srand(7); $texte = function ($i) use ($mots) { $o = []; for ($k = 0; $k < 220; $k++) $o[] = $mots[(int) (count($mots) * (mt_rand() / mt_getrandmax()) ** 2 * 0.999)]; return implode(" ", $o); }; WC_Install::create_pages(); $c = wp_insert_term("Banc", "product_cat")["term_id"]; for ($i = 0; $i < 200; $i++) { $p = new WC_Product_Simple(); $p->set_name("Produit de banc $i"); $p->set_regular_price((string) (10 + $i)); $p->set_description($texte($i)); $p->set_category_ids([$c]); $p->save(); }' >/dev/null
  { echo "WordPress $(wp core version) ; WooCommerce $(wp plugin get woocommerce --field=version)"; } > brut/versions.txt
  docker cp object-cache.php $P-web:/var/www/html/wp-content/object-cache.php >/dev/null; docker exec $P-web sh -c 'mkdir -p /tmp/jeu; chown 33:33 /tmp/jeu'
  id=$(wp post list --post_type=product --posts_per_page=1 --field=ID); pan=$(wp option get woocommerce_cart_page_id); bou=$(wp option get woocommerce_shop_page_id); cat=$(wp term list product_cat --slug=banc --field=term_id)
  for u in / "/?page_id=$bou" "/?product_cat=banc" "/?p=$id" "/?page_id=$pan"; do docker exec $P-web curl -sL -o /dev/null -w "%{http_code} $u\n" -H "Host: $P-web" "http://localhost$u"; done | tee brut/pages.txt
  docker exec $P-web php -r '$j=[]; foreach (glob("/tmp/jeu/*") as $f) { [$u,$v]=unserialize(file_get_contents($f)); fwrite(STDERR, count($v)." valeurs $u\n"); $j += $v; } echo serialize($j);' > brut/jeu.ser 2> brut/releve.txt; cat brut/releve.txt; docker rm -f $P-web $P-db >/dev/null
fi
docker run -d --name $P-redis --network $P-net redis:8.10.2 redis-server --save '' >/dev/null; sleep 1
docker run --rm phpbanc-fpm php -r 'echo "PHP ", PHP_VERSION, " ; phpredis ", phpversion("redis"), " ; igbinary ", phpversion("igbinary"), " ; Redis 8.10.2\n";' > brut/versions2.txt
docker run --rm --network container:$P-redis -v "$ICI":/b:ro phpbanc-fpm php -d memory_limit=1G /b/mesure.php 127.0.0.1 local "$N" > brut/mesures.tsv 2> brut/classes.txt
docker run --rm --cap-add NET_ADMIN --network container:$P-redis phpbanc-fpm sh -c 'ip link set dev eth0 mtu 1500; tc qdisc add dev eth0 root netem delay 500us limit 10000'
docker run --rm --network $P-net -v "$ICI":/b:ro phpbanc-fpm php -d memory_limit=1G /b/mesure.php $P-redis distant 3 >> brut/mesures.tsv 2>> brut/classes.txt
wc -l brut/mesures.tsv; cat brut/classes.txt
