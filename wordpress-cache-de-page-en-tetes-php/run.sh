#!/bin/bash
# Rejoue le banc. Prérequis : Docker, Python 3.
set -euo pipefail
cd "$(dirname "$0")"
P=edl-obs-cp-; export PORT=8473; mkdir -p brut; rm -f brut/*
echo '.banc-temoin-feuille { color: rebeccapurple; margin: 0 auto; }' > feuille.css
menage(){ docker rm -f ${P}web ${P}db >/dev/null 2>&1 || true; docker volume rm ${P}wp >/dev/null 2>&1 || true; docker network rm ${P}net >/dev/null 2>&1 || true; }
menage; trap menage EXIT
docker network create ${P}net >/dev/null; docker volume create ${P}wp >/dev/null
E_="-e WORDPRESS_DB_HOST=${P}db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc"
docker run -d --name ${P}db --network ${P}net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
docker run -d --name ${P}web --network ${P}net --add-host banc.test:127.0.0.1 -p 127.0.0.1:$PORT:80 -v ${P}wp:/var/www/html $E_ wordpress:7.2-php8.4-apache >/dev/null
wp(){ docker run --rm -i --user 33:33 --network ${P}net -v ${P}wp:/var/www/html $E_ wordpress:cli-php8.4 wp "$@"; }
for i in $(seq 1 90); do docker exec ${P}db mariadb -uwp -pbanc wp -e 'SELECT 1' >/dev/null 2>&1 && docker exec ${P}web test -f /var/www/html/wp-config.php && break; sleep 1; done
wp core install --url=http://banc.test --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email
wp rewrite structure '/%postname%/' >/dev/null
for t in un deux; do wp post create --post_type=post --post_status=publish --post_title=$t --post_name=$t --post_content="Article $t" --porcelain; done > brut/articles.txt
wp post create --post_type=page --post_status=publish --post_title=redirige --post_name=redirige --porcelain >/dev/null
docker cp htaccess ${P}web:/var/www/html/.htaccess
docker exec ${P}web mkdir -p /var/www/html/wp-content/mu-plugins
docker cp mu.php ${P}web:/var/www/html/wp-content/mu-plugins/mu.php; docker cp feuille.css ${P}web:/var/www/html/wp-content/mu-plugins/feuille.css
docker exec ${P}web chown -R www-data: /var/www/html/wp-content /var/www/html/.htaccess
echo "WordPress $(wp core version)" > brut/versions.txt
lot(){ python3 releve.py "$1" > "brut/$1.json"; }
version(){ echo "$1 $(wp plugin get "$2" --field=version)" >> brut/versions.txt; }
lot temoin; lot feuilles
wp plugin install cache-enabler --activate >/dev/null; version 'Cache Enabler' cache-enabler
lot cache-enabler; wp plugin deactivate cache-enabler >/dev/null; wp plugin delete cache-enabler >/dev/null
wp plugin install surge --activate >/dev/null; version Surge surge
wp config set WP_CACHE true --raw >/dev/null; sleep 3; lot surge
docker exec ${P}web sh -c 'rm -rf /var/www/html/wp-content/cache/surge; touch /var/www/html/wp-content/mu-plugins/max-age-0'; lot surge-max-age-0; docker exec ${P}web rm /var/www/html/wp-content/mu-plugins/max-age-0
wp plugin deactivate surge >/dev/null; wp plugin delete surge >/dev/null
docker exec ${P}web rm -f /var/www/html/wp-content/advanced-cache.php
wp plugin install wp-super-cache --activate >/dev/null; version 'WP Super Cache' wp-super-cache
python3 releve.py formulaire > brut/formulaire.json
sleep 3; lot wpsc-origine
fichiers(){ docker exec ${P}web sh -c 'cd /var/www/html/wp-content/cache && find supercache -type f | sort | xargs -r stat -c "%n %Y"' > "brut/$1"; }
fichiers wpsc-fichiers-avant.txt; sleep 3
wp post update "$(head -1 brut/articles.txt)" --post_content='Article un, modifié' >/dev/null
fichiers wpsc-fichiers-apres.txt
docker exec ${P}web grep -nE 'wpsc_save_headers|wp_cache_not_logged_in|cache_enabled|super_cache_enabled|wp_cache_mod_rewrite|cache_max_time' /var/www/html/wp-content/wp-cache-config.php > brut/wpsc-config.txt || true
wp eval 'wp_cache_setting("wpsc_save_headers", 1); global $cache_path, $file_prefix; wp_cache_clean_cache($file_prefix, true); prune_super_cache($cache_path . "supercache/", true);'
sleep 3; lot wpsc-en-tetes
docker cp entetes-connus.php ${P}web:/var/www/html/wp-content/mu-plugins/entetes-connus.php
wp eval 'global $cache_path; prune_super_cache($cache_path . "supercache/", true);'; sleep 3; lot wpsc-en-tetes-filtre
python3 synthese.py
