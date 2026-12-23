#!/bin/bash
# run.sh [secondes par mesure] : voir PROTOCOLE.md (environ 5 minutes)
set -eu
cd "$(dirname "$0")"; P=nbproc; ICI=$PWD; S=${1:-6}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs -r docker rm -f >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name $P-init --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html $E -e HOME=/tmp wordpress:cli-php8.4 wp "$@"; }
i=0; until docker exec $P-init php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-init test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
docker exec $P-init mkdir -p wp-content/mu-plugins; docker cp mu.php $P-init:/var/www/html/wp-content/mu-plugins/mu.php >/dev/null
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > .tmp/wp.phar; docker cp .tmp/wp.phar $P-init:/var/www/wp.phar >/dev/null
docker exec $P-init sh -c 'echo rien > mode.txt; chown -R 33:33 /var/www/html/mode.txt wp-content/mu-plugins; chmod 777 /var/www/html'
pool() { # taille, alias éventuel du serveur web (« banc » pour que WordPress puisse s'appeler lui-même)
  docker run -d --name $P-php-$1 --cpus 4 --network $P-net -v $P-wp:/var/www/html $E phpbanc-fpm sh -c "printf '[www]\nclear_env = no\npm = static\npm.max_children = $1\nlisten.backlog = 511\n' > /usr/local/etc/php-fpm.d/zz.conf; exec php-fpm" >/dev/null
  sed "s/@PHP@/$P-php-$1/" nginx.conf > .tmp/$1.conf; docker run -d --name $P-web-$1 --network $P-net ${2:+--network-alias $2} -v "$ICI/.tmp/$1.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null; sleep 1; }
charge() { docker run --rm --network $P-net -v "$ICI/charge.php":/c.php:ro phpbanc-fpm php /c.php "$@"; }
{ echo "WordPress $(wp core version)"; docker run --rm phpbanc-fpm php -r 'echo "PHP ", PHP_VERSION, "\n";'; docker run --rm nginx:1.30.9 nginx -v 2>&1; } > brut/versions.txt
[ -s brut/pools.jsonl ] && [ "${2:-}" = cron ] || { : > brut/pools.jsonl; : > brut/memoire.txt
for t in 5 10 20 40; do pool $t; charge $P-web-$t chauffe 8 3 / >/dev/null; done
for serie in A B; do L="5 10 20 40"; [ $serie = B ] && L="40 20 10 5"
  for t in $L; do
    charge $P-web-$t "$serie;$t;calcul" 40 $S / >> brut/pools.jsonl
    charge $P-web-$t "$serie;$t;attente" 40 $S '/?attente=500' >> brut/pools.jsonl
    charge $P-web-$t "$serie;$t;mixte" 4 $S / 5 '/?attente=3000' >> brut/pools.jsonl
  done; done
for t in 5 10 20 40; do docker exec $P-php-$t sh -c 'for p in /proc/[0-9]*; do grep -q "pool www" $p/cmdline 2>/dev/null && awk "/^RssAnon/ {print \$2}" $p/status; done' | awk -v t=$t '{s+=$1; n++} END {printf "%s\t%d\t%.1f\n", t, n, s/1024}' >> brut/memoire.txt; done
docker ps -aq --filter "name=^$P-php-" | xargs docker rm -f >/dev/null; docker ps -aq --filter "name=^$P-web-" | xargs docker rm -f >/dev/null; }
# Tâches planifiées : pool de 5, douze tâches d'une seconde de calcul pendant que cinq visiteurs naviguent
: > brut/cron.jsonl; : > brut/taches.txt; pool 5 banc; docker cp $P-init:/var/www/wp.phar .tmp/wp2.phar; docker cp .tmp/wp2.phar $P-php-5:/wp.phar >/dev/null; charge $P-web-5 chauffe 8 3 / >/dev/null
q() { docker run --rm --network $P-net phpbanc-fpm curl -s -H 'Host: banc' "http://$P-web-5$1"; }
for serie in ${SERIES:-A B}; do for page in / '/?attente=200'; do M="rien visite http cli wp"; [ $serie = B ] && M="wp cli http visite rien"
  for m in $M; do docker exec $P-init sh -c "echo $m > mode.txt"; n=12; [ $m = rien ] && n=0; q "/?prepare=$n" >/dev/null
    case $m in http) docker run -d --rm --name $P-appel --network $P-net phpbanc-fpm curl -s "http://$P-web-5/wp-cron.php?doing_wp_cron" >/dev/null;; cli) docker exec -d -u 33 $P-php-5 php /var/www/html/wp-cron.php;; wp) docker exec -d -u 33 -e HOME=/tmp $P-php-5 php /wp.phar --path=/var/www/html cron event run --due-now;; esac
    charge $P-web-5 "$serie;$m;$page" 5 $S "$page" >> brut/cron.jsonl
    # fin réelle : autant de tâches distinctes que prévu, puis 3 s sans nouvelle ligne
    i=0; while [ $n -gt 0 ] && [ "$(q '/?etat=1' | cut -f1 | sort -u | wc -l)" -lt $n ] && [ $i -lt 40 ]; do sleep 1; i=$((i+1)); done
    a=-1; while b=$(q '/?etat=1' | wc -l); [ "$a" != "$b" ]; do a=$b; sleep 3; done
    q '/?etat=1' | awk -v e="$serie;$m;$page" 'NF {print e "\t" $0}' >> brut/taches.txt
  done; done; done
wc -l brut/*.jsonl brut/*.txt
