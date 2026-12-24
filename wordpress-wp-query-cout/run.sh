#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=wpqbanc; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-web $P-db $P-php >/dev/null 2>&1 || true; docker volume rm $P-wp $P-sock >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null; docker volume create $P-sock >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -v $P-sock:/run/mysqld -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name $P-web --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html -v "$ICI":/b:ro -e HOME=/tmp $E wordpress:cli-php8.4 php -d memory_limit=1024M /usr/local/bin/wp "$@"; }
i=0; until docker exec $P-web php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-web test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://$P-web --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
docker exec $P-web mkdir -p wp-content/mu-plugins; docker cp mu.php $P-web:/var/www/html/wp-content/mu-plugins/mu.php >/dev/null
{ echo "WordPress $(wp core version)"; docker exec $P-web php -r 'echo "PHP ", PHP_VERSION, "\n";'; docker exec $P-db mariadb --version; } | tee brut/versions.txt
wp eval-file /b/genere.php | tee brut/temoins.txt
if [ "${1:-tout}" != latence ]; then wp eval-file /b/requetes.php > brut/requetes.tsv; wc -l brut/requetes.tsv; fi
: > brut/latence.tsv; : > brut/page.tsv
lat() { docker run --rm --network "$2" -v $P-sock:/run/mysqld -v "$ICI":/b:ro phpbanc-fpm php /b/latence.php "$1" "$3" | tee -a brut/latence.tsv; }
lat 'socket Unix' container:$P-db /run/mysqld/mysqld.sock; lat 'TCP, 127.0.0.1' container:$P-db 127.0.0.1
delai() { docker run --rm --cap-add NET_ADMIN --network container:$P-db phpbanc-fpm sh -c "ip link set dev eth0 mtu 1500; tc qdisc del dev eth0 root 2>/dev/null; [ $1 = 0 ] || tc qdisc add dev eth0 root netem delay ${1}ms limit 10000"; }
for d in 0 0.5 1 2; do delai $d; lat "TCP, autre hôte, + $d ms" $P-net $P-db
  docker exec $P-web bash -c "curl -s http://localhost/ -H 'Host: $P-web' >/dev/null; for i in \$(seq 20); do curl -s -o /tmp/p -w '%{http_code}\t%{time_starttransfer}\t' -H 'Host: $P-web' http://localhost/; grep -o 'requetes=[0-9]*' /tmp/p; done" | sed "s/^/$d	/" >> brut/page.tsv; done; tail -1 brut/page.tsv
