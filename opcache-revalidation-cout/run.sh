#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md (environ deux minutes)
set -eu
cd "$(dirname "$0")"; P=ocreval; ICI=$PWD; N=${1:-150}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db $P-init $P-php-f0 $P-php-f2 $P-php-v0 $P-web-f0 $P-web-f2 $P-web-v0 >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name $P-init --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html $E -e HOME=/tmp wordpress:cli-php8.4 php -d memory_limit=1G /usr/local/bin/wp "$@"; }
i=0; until docker exec $P-init php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-init test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp plugin install woocommerce --version=11.4.0 --activate >/dev/null; wp eval 'WC_Install::newly_installed(); WC_Install::create_pages(); update_option("woocommerce_coming_soon","no"); for ($i=0;$i<16;$i++) { $p=new WC_Product_Simple(); $p->set_name("Produit $i"); $p->set_regular_price("10"); $p->save(); }' >/dev/null
docker exec $P-init mkdir -p wp-content/mu-plugins; docker cp mu.php $P-init:/var/www/html/wp-content/mu-plugins/mu.php >/dev/null
s() { # nom, validate_timestamps, revalidate_freq ; SYS_PTRACE pour compter les appels système
  docker run -d --name $P-php-$1 --cap-add SYS_PTRACE --network $P-net -v $P-wp:/var/www/html $E phpbanc-fpm sh -c "printf '[www]\nclear_env = no\npm = static\npm.max_children = 1\n' > /usr/local/etc/php-fpm.d/zz.conf; printf 'opcache.memory_consumption=256\nopcache.max_accelerated_files=20000\nopcache.validate_timestamps=$2\nopcache.revalidate_freq=$3\n' > /usr/local/etc/php/conf.d/zz.ini; exec php-fpm" >/dev/null
  sed "s/@PHP@/$P-php-$1/" fpm.conf > .tmp/$1.conf; docker run -d --name $P-web-$1 --network $P-net -v "$ICI/.tmp/$1.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null; }
s f0 1 0; s f2 1 2; s v0 0 2; sleep 2
{ echo "WordPress $(wp core version)"; echo "WooCommerce 11.4.0"; docker exec $P-php-f0 php -r 'echo "PHP ", PHP_VERSION, "\n";'; } | tee brut/versions.txt
docker run --rm --network $P-net -v "$ICI/mesure.php":/m.php:ro phpbanc-fpm php /m.php $N > brut/mesures.tsv 2> brut/etats.txt; cat brut/etats.txt; wc -l brut/mesures.tsv
# Appels système d'une page, comptés par strace sur le seul processus du pool
: > brut/appels.tsv
for v in f0 f2 v0; do docker exec -u root $P-php-$v sh -c 'apt-get update >/dev/null 2>&1 && apt-get install -y strace procps >/dev/null 2>&1; which strace >/dev/null' || { echo "strace absent"; exit 1; }
  for p in / '/?post_type=product'; do for pause in 0 3; do
    docker exec $P-init curl -s -o /dev/null -H 'Host: banc' "http://$P-web-$v$p"; sleep $pause
    docker exec -d -u root $P-php-$v sh -c 'timeout -s INT 3 strace -f -e trace=stat,lstat,newfstatat,fstatat64,statx,access,faccessat,openat -o /tmp/s.txt -p $(pgrep -P 1 | head -1)'; sleep 1
    docker exec $P-init curl -s -o /dev/null -H 'Host: banc' "http://$P-web-$v$p"; sleep 2.5
    printf '%s\t%s\t%s\t%s\t%s\n' $v "$p" $pause "$(docker exec $P-php-$v grep -c 'newfstatat(\|statx(\|stat(' /tmp/s.txt)" "$(docker exec $P-php-$v grep -c '\.php"' /tmp/s.txt)" | tee -a brut/appels.tsv; done; done; done
