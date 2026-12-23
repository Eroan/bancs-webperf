#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=gdbanc; ICI=$PWD; N=${1:-3}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut kodak; for k in 01 04 07 10 13 16 19 22; do [ -s kodak/kodim$k.png ] || curl -sSfo kodak/kodim$k.png https://r0k.us/graphics/kodak/kodak/kodim$k.png & done; wait
docker network create $P-net >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
docker run -d --name $P-wp --cpus 2 --network $P-net -v "$ICI/kodak":/kodak:ro -v "$ICI/cas.php":/cas.php:ro -v "$ICI/images.php":/images.php:ro -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc wordpress:7.2-php8.4-apache >/dev/null
i=0; until docker exec $P-wp php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-wp test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
docker exec $P-wp php -r 'define("WP_INSTALLING",true); $_SERVER["HTTP_HOST"]="banc"; require "/var/www/html/wp-load.php"; require ABSPATH."wp-admin/includes/upgrade.php"; add_filter("pre_wp_mail","__return_true"); wp_install("Banc","banc","banc@example.test",false,"","banc"); echo "WordPress ",$wp_version,"\nPHP ",PHP_VERSION,"\n",gd_info()["GD Version"],"\n",explode(" https",Imagick::getVersion()["versionString"])[0],"\n";' | tee brut/versions.txt
docker exec $P-wp mkdir -p /images; docker exec $P-wp php -d memory_limit=1G /images.php | tee brut/images.txt
: > brut/mesures.jsonl; c() { docker exec $P-wp php -d memory_limit=128M -d log_errors=0 /cas.php "$@" | grep -a -o '{"ed".*' >> brut/mesures.jsonl || true; }
for p in $(seq $N); do for f in jpeg webp avif; do for e in GD Imagick; do c $e $f 24mp.jpg; done; done; c Imagick jpeg 24mp.jpg 128; c GD jpeg 48mp.jpg; c Imagick jpeg 48mp.jpg; c Imagick jpeg 48mp.jpg 128; done; wc -l brut/mesures.jsonl
