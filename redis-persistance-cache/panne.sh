#!/bin/bash
# panne.sh : instantané RDB impossible (disque de 1 Mo), effet sur les commandes puis sur WordPress avec Redis Object Cache
set -eu
cd "$(dirname "$0")"; P=misbanc; ICI=$PWD
menage() { docker rm -f $P-db $P-wp $P-r >/dev/null 2>&1 || true; docker volume rm $P-v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-v >/dev/null
docker run -d --name $P-r --network $P-net --tmpfs /data:size=1m,uid=999,gid=999,mode=755 redis:8 redis-server --save '2 1' >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"; X="define('WP_REDIS_HOST', '$P-r'); define('DISABLE_WP_CRON', true);"
docker run -d --name $P-wp --network $P-net -v $P-v:/var/www/html $E -e WORDPRESS_CONFIG_EXTRA="$X" --entrypoint sh phpbanc-fpm -c 'sleep 600' >/dev/null
docker run --rm --network $P-net -v $P-v:/var/www/html $E -e WORDPRESS_CONFIG_EXTRA="$X" wordpress:7.2-php8.4-apache true >/dev/null 2>&1 || true
docker run --rm -v $P-v:/v wordpress:7.2-php8.4-apache sh -c '[ -f /v/wp-load.php ] || cp -a /usr/src/wordpress/. /v/; cp /usr/src/wordpress/wp-config-docker.php /v/wp-config.php; chown -R 33:33 /v'
c() { docker exec $E -e WORDPRESS_CONFIG_EXTRA="$X" $P-wp php "$@"; }
i=0; until c -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","wp","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ]; sleep 1; done
wp() { docker run --rm --user 33:33 --network $P-net -v $P-v:/var/www/html $E -e WORDPRESS_CONFIG_EXTRA="$X" -e HOME=/tmp wordpress:cli-php8.4 wp "$@"; }
wp core install --url=http://banc --title='Ancien titre' --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email >/dev/null; wp plugin install redis-cache --activate >/dev/null 2>&1; if [ -n "${DROPIN:-}" ]; then docker cp "$DROPIN" $P-wp:/var/www/html/wp-content/object-cache.php >/dev/null; else docker exec $P-wp cp /var/www/html/wp-content/plugins/redis-cache/includes/object-cache.php /var/www/html/wp-content/object-cache.php; fi
L='$_SERVER["HTTP_HOST"]="banc"; require "/var/www/html/wp-load.php"; '
{ echo "versions	WordPress $(wp core version), Redis Object Cache $(wp plugin get redis-cache --field=version), $(docker exec $P-r redis-server --version | cut -d' ' -f3)"
  echo "titre lu avant	$(c -r "$L"'echo get_option("blogname"), " ; Redis branché : ", (int) $GLOBALS["wp_object_cache"]->redis_status();')"
  docker run --rm --network $P-net -v "$ICI":/b:ro phpbanc-fpm php /b/remplit.php $P-r 2000 >/dev/null; i=0; until docker exec $P-r redis-cli info persistence | grep -q 'last_bgsave_status:err'; do i=$((i+1)); [ $i -lt 30 ]; sleep .5; done
  docker run --rm --network $P-net -v "$ICI":/b:ro phpbanc-fpm php /b/panne.php $P-r
  echo "enregistrement	$(c -r "$L"'var_dump(update_option("blogname", "Nouveau titre"));' | python3 filtre.py)"
  echo "titre en base	$(c -r '$m=new mysqli("'$P-db'","wp","banc","wp"); echo $m->query("SELECT option_value FROM wp_options WHERE option_name=\"blogname\"")->fetch_row()[0];')"
  echo "titre lu par la page suivante	$(c -r "$L"'echo get_option("blogname"), " ; Redis branché : ", (int) $GLOBALS["wp_object_cache"]->redis_status(), " ; erreurs : ", json_encode($GLOBALS["wp_object_cache"]->errors);' | python3 filtre.py)"
  docker exec $P-r redis-cli config set save '' >/dev/null
  echo "enregistrement après correctif	$(c -r "$L"'var_dump(update_option("blogname", "Titre final"));' | head -1)"; echo "titre lu ensuite	$(c -r "$L"'echo get_option("blogname");')"; docker logs $P-r 2>&1 | grep -iE 'error|failed' | tail -2 | sed 's/^/journal	/'; } | tee "${SORTIE:-brut/panne.tsv}"
