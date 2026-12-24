#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=wpfront; ICI=$PWD; N=${1:-9}; H=18840
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
export IMAGE; : ${IMAGE:?chemin d un fichier local}; trap menage EXIT; mkdir -p brut .tmp; cp nginx.conf .tmp/; cp "$IMAGE" .tmp/hero.jpg; docker network create $P-net >/dev/null
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/cert.pem -days 10 -subj /CN=banc.test -addext "subjectAltName=DNS:*.banc.test" >/dev/null 2>&1; chmod 644 .tmp/k.pem; S=$(openssl pkey -in .tmp/k.pem -pubout -outform der | openssl dgst -sha256 -binary | base64)
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > .tmp/wp.phar; chmod 644 .tmp/wp.phar
docker run -d --name $P-php --network $P-net -v "$ICI":/b:ro -v "$ICI/.tmp":/i:ro --entrypoint sh wordpress:7.2-php8.4-apache -c 'a2enmod rewrite >/dev/null; exec apache2-foreground' >/dev/null; docker exec $P-php chown 33:33 /var/www/html
wp() { docker exec -u 33 -e HOME=/tmp $P-php php -d memory_limit=1G /i/wp.phar --path=/var/www/html "$@"; }
wp core download --version=7.2 --force >/dev/null; wp config create --dbname=wp --dbuser=wp --dbpass=banc --dbhost=$P-db --skip-check >/dev/null
i=0; until docker exec $P-php php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp config set DISABLE_WP_CRON true --raw >/dev/null; for c in WP_HOME WP_SITEURL; do wp config set $c "'https://' . ( \$_SERVER['HTTP_HOST'] ?? 'banc.test' )" --raw >/dev/null; done
docker exec $P-php sh -c 'sed -i "s/^<?php/<?php if ( \"https\" === ( \\\$_SERVER[\"HTTP_X_FORWARDED_PROTO\"] ?? \"\" ) ) { \\\$_SERVER[\"HTTPS\"] = \"on\"; }/" /var/www/html/wp-config.php; php -l /var/www/html/wp-config.php >/dev/null'
wp core install --url=https://banc.test --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
for t in twentytwentyone twentytwentyfive; do wp theme is-installed $t || wp theme install $t >/dev/null; done; wp config set WP_HTTP_BLOCK_EXTERNAL true --raw >/dev/null
wp eval-file /b/contenu.php; wp option update permalink_structure '/%postname%/' >/dev/null
docker exec $P-php sh -c 'printf "RewriteEngine On\nRewriteBase /\nRewriteCond %%{REQUEST_FILENAME} !-f\nRewriteCond %%{REQUEST_FILENAME} !-d\nRewriteRule . /index.php [L]\n" > /var/www/html/.htaccess; mkdir -p /var/www/html/wp-content/mu-plugins; cp /b/mu.php /var/www/html/wp-content/mu-plugins/'; docker restart $P-php >/dev/null
{ echo "WordPress $(wp core version)"; for t in twentytwentyone twentytwentyfive; do echo "$t $(wp theme get $t --field=version)"; done; docker exec $P-php php -r 'echo "PHP ", PHP_VERSION, "\n";'; } | tee brut/versions.txt
: > brut/reglages.txt; rm -f brut/*.jsonl
srv() { docker run -d --name $P-$1 --network $P-net -p 127.0.0.1:$2:8443 -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
srv lent $H "delay 150ms rate 1600kbit"; srv rapide $((H + 1)) "delay 60ms rate 9mbit"; sleep 3
node mesure.mjs lent $H $N "$S" > brut/lent.jsonl 2> .tmp/lent.err & a=$!; node mesure.mjs rapide $((H + 1)) $N "$S" > brut/rapide.jsonl 2> .tmp/rapide.err & b=$!
wait $a || { cat .tmp/lent.err; exit 1; }; wait $b || { cat .tmp/rapide.err; exit 1; }
{ docker exec $P-lent nginx -v; cat .tmp/*.err; } 2>&1 | sort -u | tee -a brut/versions.txt; wc -l brut/*.jsonl
