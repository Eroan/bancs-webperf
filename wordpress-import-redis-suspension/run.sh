#!/bin/bash
# run.sh [passages] [articles] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=impredis; N=${1:-5}; A=${2:-300}; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
docker run -d --name $P-redis --network $P-net redis:8.10.2 redis-server --save '' >/dev/null
docker run -d --name $P-php --network $P-net -v "$ICI":/b:ro -e HOME=/tmp banc-wp-redis:7.1 sleep infinity >/dev/null 2>&1 || true
x() { docker exec -u 33 -e HOME=/tmp $P-php "$@"; }
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > brut/.wp.phar; docker cp brut/.wp.phar $P-php:/wp.phar >/dev/null; rm -f brut/.wp.phar
docker exec $P-php sh -c 'rm -rf /site; mkdir -p /site; chown 33:33 /site; chmod 644 /wp.phar; php -m | grep -i redis' 
wp() { x php -d memory_limit=1G /wp.phar --path=/site "$@"; }
wp core download --version=7.2 >/dev/null; wp config create --dbname=wp --dbuser=wp --dbpass=banc --dbhost=$P-db --skip-check >/dev/null
i=0; until x php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
wp config set WP_REDIS_HOST $P-redis >/dev/null; wp plugin install redis-cache --activate >/dev/null; wp redis enable >/dev/null; wp term create category Import --slug=import >/dev/null
{ echo "WordPress $(wp core version)"; echo "Redis Object Cache $(wp plugin get redis-cache --field=version)"; x php -r 'echo "PHP ", PHP_VERSION, " ; phpredis ", phpversion("redis") ?: "absent (Predis)", "\n";'; echo "Redis 8.10.2"; } | tee brut/versions.txt
commandes() { docker exec $P-redis redis-cli info stats | tr -d '\r' | awk -F: '/total_commands_processed/ {print $2}'; }
: > brut/mesures.tsv
for reseau in local distant; do
  [ $reseau = local ] || docker run --rm --cap-add NET_ADMIN --network container:$P-redis phpbanc-fpm bash -c 'ip link set dev eth0 mtu 1500; tc qdisc add dev eth0 root netem delay 500us limit 20000; tc qdisc show dev eth0 | head -1' | tee brut/reglages.txt
  for k in $(seq 0 $N); do for mode in $(printf '%s\n' rien ajouts comptes ajouts+comptes tout sans-redis | if [ $((k%2)) = 0 ]; then cat; else sed -n '1!G;h;$p'; fi); do
    wp eval '$GLOBALS["wpdb"]->query("DELETE p, m FROM wp_posts p LEFT JOIN wp_postmeta m ON m.post_id = p.ID WHERE p.post_title LIKE \"Import%\""); $GLOBALS["wpdb"]->query("DELETE FROM wp_term_relationships WHERE object_id NOT IN (SELECT ID FROM wp_posts)"); wp_cache_flush(); wp_update_term_count_now(array(get_term_by("slug","import","category")->term_id),"category");'
    avant=$(wp eval-file /b/lit.php); a=$(commandes)
    if [ $mode = sans-redis ]; then r=$(wp --exec='define("WP_REDIS_DISABLED", true);' eval-file /b/import.php $mode $A); c=$(( $(commandes) - a - 1 )); perime=$(wp eval-file /b/lit.php); wp cache flush >/dev/null; else r=$(wp eval-file /b/import.php $mode $A); c=$(( $(commandes) - a - 1 )); perime=-; fi
    apres=$(wp eval-file /b/lit.php); [ $k = 0 ] || printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' $reseau $mode "$r" "$c" "$avant" "$apres" "$perime" >> brut/mesures.tsv; done; done; done
wc -l brut/mesures.tsv
