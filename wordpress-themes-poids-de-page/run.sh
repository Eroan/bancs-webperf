#!/bin/bash
# Usage : bash run.sh <dossier des zips>. Conteneurs, réseau et volumes du banc supprimés à la fin.
set -eu
cd "$(dirname "$0")"; P=edl-generatepress-gutenberg-themes; PORT=8794; Z=$(cd "$1" && pwd)
S=brut/serie-$(date +%Y-%m-%dT%H-%M); mkdir -p "$S"
fin() { docker rm -f $P-wp $P-db >/dev/null 2>&1 || true; docker volume rm $P-www >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; }
trap fin EXIT; fin
docker network create $P-net >/dev/null; docker volume create $P-www >/dev/null
docker run -d --name $P-db --network $P-net -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=wp -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=wp -e WORDPRESS_DB_NAME=wp"
docker run -d --name $P-wp --network $P-net -p 127.0.0.1:$PORT:80 -v $P-www:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
wp() { docker run --rm -i --user 33:33 --network $P-net -v $P-www:/var/www/html -v "$Z":/zips:ro -v "$PWD":/banc:ro -e HOME=/tmp $E wordpress:cli-php8.4 php -d memory_limit=512M /usr/local/bin/wp "$@"; }
until docker exec $P-db healthcheck.sh --connect --innodb_initialized >/dev/null 2>&1; do sleep 1; done
until docker exec $P-wp test -f /var/www/html/wp-config.php; do sleep 1; done
wp core install --url=http://127.0.0.1:$PORT --title="Banc" --admin_user=banc --admin_password="$(openssl rand -hex 12)" --admin_email=banc@example.com --skip-email >/dev/null
wp plugin delete --all >/dev/null; wp rewrite structure '/%postname%/' >/dev/null; docker exec $P-wp a2enmod -q rewrite >/dev/null 2>&1 || true
docker exec -u 33 $P-wp sh -c 'printf "RewriteEngine On\nRewriteBase /\nRewriteRule ^index\\.php$ - [L]\nRewriteCond %%{REQUEST_FILENAME} !-f\nRewriteCond %%{REQUEST_FILENAME} !-d\nRewriteRule . /index.php [L]\n" > /var/www/html/.htaccess'
for z in "$Z"/{generatepress,kadence,astra,blocksy,hello-elementor}.[0-9]*.zip; do wp theme install "/zips/$(basename "$z")" >/dev/null; done
(cd "$Z" && shasum -a 256 generatepress.[0-9]*.zip kadence.[0-9]*.zip astra.*.zip blocksy.*.zip hello-elementor.*.zip) > vendor/SHA256SUMS-zips
wp post create /banc/contenu.html --post_type=page --post_status=publish --post_title="Page du banc" --post_name=page-du-banc >/dev/null
wp post create /banc/contenu.html --post_status=publish --post_title="Article du banc" --post_name=article-du-banc >/dev/null
wp menu create principal >/dev/null
for t in Accueil Services Tarifs Contact; do wp menu item add-custom principal "$t" "http://127.0.0.1:$PORT/#$t" >/dev/null; done
M=$(wp menu item list principal --fields=db_id --format=csv | sed -n 3p); wp menu item add-custom principal "Audit" "http://127.0.0.1:$PORT/#audit" --parent-id="$M" >/dev/null
{ wp core version; date; } > "$S/installation.txt"
for t in generatepress:primary kadence:primary astra:primary blocksy:menu_1 hello-elementor:menu-1 twentytwentyfive:; do
  T=${t%%:*}; L=${t#*:}; wp theme activate "$T" >/dev/null
  [ -n "$L" ] && wp menu location assign principal "$L" >/dev/null
  { wp theme list --status=active --fields=name,version --format=csv | tail -1; wp menu location list --format=csv | tr '\n' ' '; echo; wp plugin list --status=active --format=count; } >> "$S/installation.txt"
  curl -s -o /dev/null "http://127.0.0.1:$PORT/page-du-banc/"; node banc.mjs "http://127.0.0.1:$PORT" "$T" "$S/$T.json"; echo "$T fait"
done
sed -i '' "s/:$PORT/:<port>/g" "$S"/*
python3 synthese.py > RESULTATS.md
