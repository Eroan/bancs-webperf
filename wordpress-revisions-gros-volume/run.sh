#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md (environ trois minutes)
set -eu
cd "$(dirname "$0")"; P=revvol; ICI=$PWD; N=${1:-20}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db $P-web >/dev/null 2>&1 || true; docker volume rm $P-wp >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
# Buffer pool de 128 Mo : la valeur par défaut, plus petite que la table gonflée. Données sur le disque de la machine virtuelle.
docker run -d --name $P-db --network $P-net -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_ROOT_PASSWORD=banc mariadb:11.4 --innodb-buffer-pool-size=128M >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name $P-web --network $P-net -v $P-wp:/var/www/html -v "$ICI/b":/b:ro $E wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html -v "$ICI/b":/b:ro $E -e HOME=/tmp wordpress:cli-php8.4 php -d memory_limit=1G /usr/local/bin/wp "$@"; }
sql() { docker exec -i $P-db mariadb -uroot -pbanc -N wp "$@"; }
i=0; until docker exec $P-web php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-web test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
docker exec $P-web sh -c 'mkdir -p wp-content/mu-plugins; echo "<?php add_filter(\"pre_http_request\", fn() => new WP_Error(\"banc\")); define(\"DISABLE_WP_CRON\", true);" > wp-content/mu-plugins/b.php'
{ echo "WordPress $(wp core version)"; docker exec $P-web php -r 'echo "PHP ", PHP_VERSION, "\n";'; docker exec $P-db mariadb --version; wp --version; } | tee brut/versions.txt
: > brut/tailles.tsv; : > brut/durees.tsv; : > brut/pages.tsv
duree() { local e=$1 a b; shift; a=$(python3 -c 'import time;print(time.time())'); "$@"; b=$(python3 -c 'import time;print(time.time())'); printf '%s\t%s\n' "$e" "$(python3 -c "print(round($b-$a,1))")" | tee -a brut/durees.tsv; }
taille() { sql -e 'ANALYZE TABLE wp_posts' >/dev/null; printf '%s\t' "$1" >> brut/tailles.tsv; sql -e "SELECT (SELECT COUNT(*) FROM wp_posts), (SELECT COUNT(*) FROM wp_posts WHERE post_type='revision'), ROUND(SUM(data_length+index_length)/1e6), ROUND(SUM(data_free)/1e6) FROM information_schema.tables WHERE table_schema='wp' AND table_name='wp_posts'" >> brut/tailles.tsv; printf '%s\t%s\n' "fichier $1" "$(docker exec $P-db du -m /var/lib/mysql/wp/wp_posts.ibd | cut -f1)" >> brut/tailles.tsv; tail -2 brut/tailles.tsv; }
remplit() { sql < b/remplit.sql; }
duree remplissage remplit
docker exec $P-web sh -c "echo $(sql -e "SELECT ID FROM wp_posts WHERE post_name='article-1000'") > /tmp/id"
K=$(wp eval '$u=1; $e=time()+86400; echo AUTH_COOKIE, "=", wp_generate_auth_cookie($u,$e,"auth"), "; ", LOGGED_IN_COOKIE, "=", wp_generate_auth_cookie($u,$e,"logged_in");')
pages() { docker exec $P-web php /b/pages.php "$1" $N "$K" >> brut/pages.tsv; }
taille avant; pages avant
duree 'WP-CLI, 1 000 révisions par wp_delete_post_revision()' wp eval '$i=$GLOBALS["wpdb"]->get_col("SELECT ID FROM wp_posts WHERE post_type=\"revision\" ORDER BY ID LIMIT 1000"); foreach ($i as $x) wp_delete_post_revision($x);'
duree 'SQL, révisions au-delà des 5 dernières' sql -e "$(cat b/suppression-revisions.sql)"
duree 'SQL, métas orphelines' sql -e "$(cat b/suppression-metas.sql)"
taille 'après suppression'; pages 'juste après suppression'; sleep 45; pages 'une minute après suppression'
duree 'OPTIMIZE TABLE' sql -e 'OPTIMIZE TABLE wp_posts' | tail -1
taille 'après OPTIMIZE'; pages 'après OPTIMIZE'
