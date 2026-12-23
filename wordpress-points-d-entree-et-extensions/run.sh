#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=entree; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db $P-init $P-php $P-web >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name $P-init --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html $E -e HOME=/tmp wordpress:cli-php8.4 wp "$@"; }
i=0; until docker exec $P-init php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-init test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp option add banc_valeur quarante-deux >/dev/null
docker exec $P-init mkdir -p wp-content/mu-plugins; docker cp mu.php $P-init:/var/www/html/wp-content/mu-plugins/mu.php >/dev/null; for f in court nu fausses; do docker cp $f.php $P-init:/var/www/html/$f.php >/dev/null; done
docker exec $P-init php /var/www/html/fausses.php
docker run -d --name $P-php --network $P-net -v $P-wp:/var/www/html $E phpbanc-fpm sh -c 'printf "[www]\nclear_env = no\npm = static\npm.max_children = 2\n" > /usr/local/etc/php-fpm.d/zz.conf; printf "opcache.max_accelerated_files=20000\nopcache.memory_consumption=256\nopcache.file_update_protection=0\n" > /usr/local/etc/php/conf.d/zz.ini; exec php-fpm' >/dev/null
docker run -d --name $P-web --network $P-net -v "$ICI/fpm.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null; sleep 1
{ echo "WordPress $(wp core version)"; docker exec $P-php php -r 'echo "PHP ", PHP_VERSION, "\n";'; } | tee brut/versions.txt
docker run --rm --name $P-client --network $P-net -v "$ICI/mesure.php":/m.php:ro phpbanc-fpm php /m.php ${1:-60} > brut/mesures.tsv; wc -l brut/mesures.tsv
