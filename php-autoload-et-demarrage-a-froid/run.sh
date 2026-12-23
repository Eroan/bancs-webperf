#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=autobanc; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db $P-wp $P-app $P-froid $P-comp >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name $P-wp --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
docker create --name $P-app -v "$ICI":/b:ro phpbanc-fpm bash /b/dedans.sh >/dev/null; docker create --name $P-comp composer:2 >/dev/null; docker cp $P-comp:/usr/bin/composer - | docker cp - $P-app:/
docker start -a $P-app > brut/autoload.tsv; wc -l brut/autoload.tsv
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html $E -e HOME=/tmp wordpress:cli-php8.4 wp "$@"; }
i=0; until docker exec $P-wp php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-wp test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://banc-wp --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
{ echo "WordPress $(wp core version)"; docker run --rm phpbanc-fpm php -r 'echo "PHP ", PHP_VERSION, "\n";'; docker run --rm composer:2 composer --version 2>/dev/null | sed 's/ [0-9-]* [0-9:]*$//'; } | tee brut/versions.txt
docker run --rm --name $P-froid --network $P-net -v "$ICI":/b:ro -v $P-wp:/wp $E phpbanc-fpm bash -c 'printf "[www]\nclear_env = no\n" > /usr/local/etc/php-fpm.d/zy.conf; bash /b/froid.sh' > brut/froid.tsv 2> brut/fichiers.txt; wc -l brut/froid.tsv; cat brut/fichiers.txt
docker run --rm -v "$ICI":/b:ro phpbanc-fpm bash /b/perime.sh | tee brut/perime.txt
