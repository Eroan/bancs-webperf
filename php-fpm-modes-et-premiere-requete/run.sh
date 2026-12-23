#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=modes; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db $P-init $P-php-static $P-php-dynamic $P-php-ondemand $P-php-rang $P-web-rang $P-web-static $P-web-dynamic $P-web-ondemand >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name $P-init --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html $E -e HOME=/tmp wordpress:cli-php8.4 wp "$@"; }
i=0; until docker exec $P-init php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-init test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
docker exec $P-init mkdir -p wp-content/mu-plugins; docker cp mu.php $P-init:/var/www/html/wp-content/mu-plugins/mu.php >/dev/null
s() { # mode, réglages : inactivité d'un processus à la demande ramenée à 1 s
  docker run -d --name $P-php-$1 --cpus 4 --network $P-net -v $P-wp:/var/www/html $E phpbanc-fpm sh -c "printf '[www]\nclear_env = no\npm.max_children = ${3:-20}\n$2' > /usr/local/etc/php-fpm.d/zz.conf; exec php-fpm" >/dev/null
  mkdir -p .tmp; sed "s/ruee-php/$P-php-$1/" fpm.conf > .tmp/$1.conf; docker run -d --name $P-web-$1 --network $P-net -v "$ICI/.tmp/$1.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null; }
s static 'pm = static\n'; s dynamic 'pm = dynamic\npm.start_servers = 2\npm.min_spare_servers = 1\npm.max_spare_servers = 3\n'; s ondemand 'pm = ondemand\npm.process_idle_timeout = 1s\n'; s rang 'pm = static\npm.max_requests = 20\n' 1; sleep 1
{ echo "WordPress $(wp core version)"; docker exec $P-php-static php -r 'echo "PHP ", PHP_VERSION, "\n";'; for m in static dynamic ondemand; do docker exec $P-php-$m sh -c 'ls /usr/local/etc/php/conf.d' | wc -l; done; } > brut/versions.txt
: > brut/mesures.jsonl; docker run --rm --network $P-net -v "$ICI/mesure.php":/m.php:ro phpbanc-fpm php /m.php $P-web-rang rang 0 0 >> brut/mesures.jsonl; for m in static dynamic ondemand; do docker run --rm --network $P-net -v "$ICI/mesure.php":/m.php:ro phpbanc-fpm php /m.php $P-web-$m $m ${1:-6} 3 >> brut/mesures.jsonl; done; wc -l brut/mesures.jsonl; rm -rf .tmp
