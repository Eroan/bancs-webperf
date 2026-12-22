# Pour chaque extension : site neuf, clés écrites par WP-CLI, pages relues ; puis filtres actifs, pages relues.
WPV=7.2
wp() { php -d memory_limit=768M /usr/local/bin/wp --allow-root "$@"; }
i=0; until mariadb -h"$DBH" -uroot -p"$DBP" --skip-ssl -e 'select 1' >/dev/null 2>&1; do i=$((i+1)); [ "$i" -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
mkdir -p /w && cd /w && wp core download --version=$WPV --quiet
relever() { curl -s -o "/brut/$ext-$1.html" -w "$ext $1 %{http_code}\n" "http://127.0.0.1:8080$2"; }
cree() { wp post create --post_type=page --post_status=publish --post_title="$1" --post_name="$2" --post_content="Contenu de $1, assez long pour servir de description de repli." --porcelain; }
cles() { # $1 = page A, $2 = page N
  case $ext in
    wordpress-seo) pre=_yoast_wpseo_; t=title; d=metadesc; c=canonical; wp post meta update $2 _yoast_wpseo_meta-robots-noindex 1;;
    seo-by-rank-math) pre=rank_math_; t=title; d=description; c=canonical_url; wp post meta update $2 rank_math_robots '["noindex"]' --format=json;;
    wp-seopress) pre=_seopress_; t=titles_title; d=titles_desc; c=robots_canonical; wp post meta update $2 _seopress_robots_index yes;;
    autodescription) pre=_genesis_; t=title; d=description; c=canonical_uri; wp post meta update $2 _genesis_noindex 1;;
    all-in-one-seo-pack) pre=_aioseo_; t=title; d=description; c=canonical_url;; # copie : ce passage vérifie si l'écrire change la page
  esac
  wp post meta update $1 $pre$t 'Titre par clé'; wp post meta update $1 $pre$d 'Description par clé'; wp post meta update $1 $pre$c 'https://example.org/canonique/'
}
for couple in wordpress-seo:29.1 seo-by-rank-math:1.0.285 all-in-one-seo-pack:5.0.7 wp-seopress:10.5.2 autodescription:5.2.3; do
  ext=${couple%%:*}; ver=${couple#*:}; base=w_$(echo $ext | tr - _)
  rm -rf wp-config.php wp-content/plugins/* wp-content/mu-plugins wp-content/uploads
  mariadb -h"$DBH" -uroot -p"$DBP" --skip-ssl -e "create database $base"
  wp config create --dbname=$base --dbuser=root --dbpass="$DBP" --dbhost="$DBH" --skip-check --quiet
  wp core install --url=http://127.0.0.1:8080 --title=Banc --admin_user=banc --admin_password="$DBP" --admin_email=banc@example.org --skip-email --quiet
  wp option update permalink_structure '/%postname%/' --quiet
  mkdir -p wp-content/mu-plugins; cp /b/filtres.php wp-content/mu-plugins/
  wp plugin install "$ext" --version=$ver --activate --quiet 2>&1 | tail -2
  A=$(cree "Page A" page-a); N=$(cree "Page N" page-n); C=$(cree "Page C" page-c)
  wp option update banc_ids "$A,$N,$C" --quiet
  PHP_CLI_SERVER_WORKERS=4 php -d memory_limit=768M /usr/local/bin/wp --allow-root server --host=127.0.0.1 --port=8080 >/tmp/serveur.log 2>&1 &
  i=0; until curl -s -o /dev/null http://127.0.0.1:8080/; do i=$((i+1)); [ $i -lt 30 ] || break; sleep 1; done
  curl -s -o /dev/null "http://127.0.0.1:8080/wp-admin/admin-ajax.php?action=banc"; wp rewrite flush --quiet
  echo "TÉMOIN $ext $(grep -rhoE "^[ *]*Version: *[0-9.]+" wp-content/plugins/$ext/*.php | head -1 | grep -oE "[0-9.]+") sous WordPress $(wp core version), PHP $(php -r 'echo PHP_VERSION;')"
  if [ $ext = seo-by-rank-math ]; then relever brut-a /page-a/; wp option update rank_math_registration_skip 1; wp rewrite flush --quiet; fi # sans compte ni « passer », l'extension n'écrit rien
  relever temoin-a /page-a/; relever temoin-n /page-n/
  cles "$A" "$N"
  relever cles-a /page-a/; relever cles-n /page-n/
  if [ $ext = all-in-one-seo-pack ]; then wp eval-file /b/aioseo-table.php "$A" "$N"; relever table-a /page-a/; relever table-n /page-n/; fi
  case $ext in wp-seopress) P=/page-sitemap1.xml;; autodescription) P=/sitemap.xml;; *) P=/page-sitemap.xml;; esac
  relever plan $P
  wp option update banc_filtres "$ext" --quiet; wp cache flush --quiet; wp transient delete --all --quiet
  relever filtres-c /page-c/
  if [ $ext = seo-by-rank-math ]; then relever filtres-plan-cache $P; wp eval '\RankMath\Sitemap\Cache::invalidate_storage();'; fi # plan gardé en cache sur disque
  relever filtres-plan $P
  wp option update banc_filtres "$ext:robots" --quiet; wp cache flush --quiet; relever robots-c /page-c/
  wp eval 'echo implode("\n", $GLOBALS["wpdb"]->get_col("show tables")),"\n";' > /brut/$ext-tables.txt
  wp option delete banc_filtres --quiet; wp plugin deactivate $ext --quiet; relever sans-a /page-a/; relever sans-n /page-n/
  pkill -f 127.0.0.1:8080; pkill -f 'port=8080'; sleep 1
done
