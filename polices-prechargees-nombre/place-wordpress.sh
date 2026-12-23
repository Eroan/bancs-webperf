# Où sort le préchargement sous WordPress : filtre du cœur, puis wp_head en priorité 9 ; thème de blocs et thème classique
set -eu; cd "$(dirname "$0")"; P=awp-pre; D=$(mktemp -d); trap 'docker rm -f $P-db $P-web >/dev/null 2>&1; docker volume rm $P-wp >/dev/null 2>&1; docker network rm $P-net >/dev/null 2>&1; rm -rf "$D"' EXIT
docker network create $P-net >/dev/null; docker volume create $P-wp >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name $P-web --network $P-net -v $P-wp:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm --user 33:33 --network $P-net -v $P-wp:/var/www/html $E -e HOME=/tmp wordpress:cli-php8.4 php -d memory_limit=1G /usr/local/bin/wp "$@"; }
i=0; until docker exec $P-web php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1 && docker exec $P-web test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || exit 1; sleep 1; done
wp core install --url=http://banc --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null
cat > "$D/p.php" <<'F'
<?php
add_filter( 'wp_preload_resources', function ( $r ) { $r[] = array( 'href' => '/FILTRE.woff2', 'as' => 'font', 'type' => 'font/woff2', 'crossorigin' => 'anonymous' ); return $r; } );
add_action( 'wp_head', function () {
	printf( '<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' . "\n", esc_url( '/PRIORITE9.woff2' ) );
}, 9 );
F
docker exec $P-web mkdir -p wp-content/mu-plugins; docker cp "$D/p.php" $P-web:/var/www/html/wp-content/mu-plugins/p.php >/dev/null
wp theme install generatepress twentytwentyone >/dev/null 2>&1
for t in twentytwentyfive twentytwentyone generatepress; do wp theme activate $t >/dev/null; docker exec $P-web curl -s -H 'Host: banc' 'http://localhost/?p=1' | awk -v t="$t $(wp theme get $t --field=version)" 'BEGIN {IGNORECASE=1} /<\/head>/ {exit} /FILTRE.woff2/ {f=NR} /PRIORITE9.woff2/ {p=NR} /rel=.stylesheet/ {if (!a) a=NR; z=NR; n++} END {print t "\t" f "\t" p "\t" a "\t" z "\t" n}'; done | tee brut/place-wordpress.tsv
