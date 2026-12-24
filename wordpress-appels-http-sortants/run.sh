#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=wphttp; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-web $P-db $P-api $P-muet $P-trou >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
docker run -d --name $P-api --network $P-net --network-alias banc-api --cap-add NET_ADMIN -v "$ICI":/b:ro phpbanc-fpm sh -c 'openssl req -x509 -newkey rsa:2048 -nodes -keyout /tmp/k.pem -out /tmp/c.pem -days 2 -subj /CN=banc-api 2>/dev/null; nginx -c /b/api.conf; exec php-fpm' >/dev/null
docker run -d --name $P-muet --network $P-net --network-alias banc-muet -v "$ICI":/b:ro phpbanc-fpm php /b/muet.php >/dev/null
docker run -d --name $P-trou --network $P-net --network-alias banc-trou --cap-add NET_ADMIN -v "$ICI":/b:ro phpbanc-fpm sh -c 'ip rule add from all to $(ip -4 route show dev eth0 | grep -o "^[0-9./]*" | head -1) table 7 pref 10; ip route add blackhole default table 7; exec php /b/muet.php' >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name $P-web --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html -v "$ICI":/b:ro -e HOME=/tmp $E wordpress:cli-php8.4 wp "$@"; }
i=0; until docker exec $P-web php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-web test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://$P-web --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
docker exec $P-web mkdir -p wp-content/mu-plugins; docker cp mu.php $P-web:/var/www/html/wp-content/mu-plugins/mu.php >/dev/null
{ echo "WordPress $(wp core version)"; docker exec $P-web php -r 'echo "PHP ", PHP_VERSION, "\n";'; docker exec $P-api nginx -v 2>&1; } | tee brut/versions.txt
wp eval-file /b/appels.php 0 longs > brut/longs.tsv & L=$!
# cinq processus Apache, cinq visiteurs sur la page qui interroge le service muet, un sixième sur une page sans appel
docker exec $P-web sh -c 'printf "<IfModule mpm_prefork_module>\nStartServers 5\nMinSpareServers 5\nMaxSpareServers 5\nServerLimit 5\nMaxRequestWorkers 5\n</IfModule>\nKeepAlive Off\n" > /etc/apache2/conf-enabled/banc.conf'; docker restart $P-web >/dev/null; sleep 3
c() { docker exec $P-api curl -s -o /dev/null -w "$1\t%{http_code}\t%{time_total}\n" "http://$P-web/$2"; }
c amorce '?p=1' >/dev/null; : > brut/pages.tsv
for r in 1 2 3; do c 'page sans appel, serveur libre' '?p=1' >> brut/pages.tsv; V=; for v in 1 2 3 4 5; do c 'page qui interroge le service muet' '?m=direct' >> brut/pages.tsv & V="$V $!"; done; sleep 0.5; c 'page sans appel, pendant ces cinq attentes' '?p=1' >> brut/pages.tsv; wait $V; done
c 'échec gardé 5 minutes, première page' '?m=echec-garde' >> brut/pages.tsv; for r in 1 2 3; do c 'échec gardé 5 minutes, pages suivantes' '?m=echec-garde' >> brut/pages.tsv; done
wait $L; sleep 3; echo "traitements terminés côté service : $(docker exec $P-api sh -c 'wc -l < /tmp/finis')" | tee brut/finis.txt
# appels courts : seuls sur la machine, une fois les attentes finies
wp eval-file /b/appels.php 0 courts > brut/courts.tsv
docker exec $P-api sh -c 'ip link set dev eth0 mtu 1500; tc qdisc add dev eth0 root netem delay 20ms limit 10000'; wp eval-file /b/appels.php 20 courts >> brut/courts.tsv
cat brut/pages.tsv
