#!/bin/bash
# run.sh [tours] : voir PROTOCOLE.md (environ deux minutes)
set -eu
cd "$(dirname "$0")"; P=cronbis; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db $P-init $P-php >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name $P-init --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
i=0; until docker exec $P-init php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-init test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > .tmp/wp.phar; docker run --rm --entrypoint cat wordpress:cli-php8.6 /usr/local/bin/wp > .tmp/wp3.phar
docker run -d --name $P-php --user 33:33 -e HOME=/tmp --network $P-net -v $P-wp:/var/www/html -v "$ICI":/b:ro -v "$ICI/.tmp/wp.phar":/wp.phar:ro -v "$ICI/.tmp/wp3.phar":/wp3.phar:ro $E phpbanc-fpm sleep 3600 >/dev/null
x() { docker exec $P-php "$@"; }
x php /wp.phar --path=/var/www/html core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
docker exec $P-init sh -c 'mkdir -p wp-content/mu-plugins; chown -R 33:33 wp-content; chmod 777 .'; docker cp mu.php $P-init:/var/www/html/wp-content/mu-plugins/mu.php >/dev/null
{ echo "WordPress $(x php /wp.phar --path=/var/www/html core version)"; x php /wp.phar --version; x php /wp3.phar --version; x php -r 'echo "PHP ", PHP_VERSION, "\n";'; } | tee brut/versions.txt
x sh /b/scenario.sh ${1:-5} > brut/taches.tsv; wc -l brut/taches.tsv
