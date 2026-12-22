#!/bin/bash
# bash run.sh : passe toutes les extensions, écrit brut/<slug>.txt ; conteneurs edl-images-video-*
cd "$(dirname "$0")"; P=edl-images-video; Z=${ZIPS:?dossier des archives}
LISTE=${LISTE:-"temoin:0 imagify:2.3.6 shortpixel-image-optimiser:6.6.3 ewww-image-optimizer:8.9.4 wp-smushit:4.4.1 optimole-wp:4.2.21 webp-converter-for-media:6.7.5 tiny-compress-images:3.9.1 image-optimization:1.7.9 webp-uploads:2.7.1"}
fin(){ docker rm -f $P-wp $P-db $P-ng >/dev/null 2>&1; docker volume rm $P-html >/dev/null 2>&1; docker network rm $P-net >/dev/null 2>&1; }
fin; trap fin EXIT
python3 images.py
docker network create $P-net >/dev/null; docker volume create $P-html >/dev/null
docker run -d --name $P-db --network $P-net -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.4 >/dev/null
docker run -d --name $P-wp --network $P-net -v $P-html:/var/www/html -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp -e WORDPRESS_CONFIG_EXTRA="define('WP_HTTP_BLOCK_EXTERNAL', true); define('WP_ACCESSIBLE_HOSTS', 'localhost,$P-wp'); define('DISABLE_WP_CRON', true);" wordpress:7.2-php8.4-apache >/dev/null
docker run -d --name $P-ng --network $P-net -v $P-html:/var/www/html:ro -v "$PWD/nginx.conf:/etc/nginx/conf.d/default.conf:ro" nginx:1.31.11 >/dev/null 2>&1
wp(){ docker run --rm --network $P-net -v $P-html:/var/www/html -v "$Z:/zips:ro" -v "$PWD/images:/photos:ro" --user 33:33 -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp -e WORDPRESS_CONFIG_EXTRA="define('WP_HTTP_BLOCK_EXTERNAL', true); define('WP_ACCESSIBLE_HOSTS', 'localhost,$P-wp'); define('DISABLE_WP_CRON', true);" wordpress:cli-php8.6 wp --user=admin "$@" 2>&1; }
dans(){ docker exec -u 33 -i $P-wp bash -c "$1"; }
until docker exec $P-db mariadb -uroot -pbanc wp -e 'select 1' >/dev/null 2>&1; do sleep 1; done
until docker exec $P-wp test -f /var/www/html/wp-config.php; do sleep 1; done
docker run --rm --network $P-net -v $P-html:/var/www/html --user 33:33 -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp wordpress:cli-php8.6 wp core install --url=http://$P-wp --title=Banc --admin_user=admin --admin_password=banc --admin_email=a@example.com --skip-email 2>&1 | tail -1
wp rewrite structure '/%postname%/' --hard | tail -1
dans 'printf "# BEGIN WordPress\n<IfModule mod_rewrite.c>\nRewriteEngine On\nRewriteBase /\nRewriteRule ^index\.php$ - [L]\nRewriteCond %%{REQUEST_FILENAME} !-f\nRewriteCond %%{REQUEST_FILENAME} !-d\nRewriteRule . /index.php [L]\n</IfModule>\n# END WordPress\n" > /var/www/html/.htaccess'
A=$(wp media import /photos/avant-1.jpg --porcelain | tail -1); A2=$(wp media import /photos/avant-2.jpg --porcelain | tail -1)
page(){ wp post create --post_status=publish --post_name="$1" --post_title="$1" --post_content="$(wp eval "echo get_image_tag($2,'','','none','large');" | tail -1)" --porcelain | tail -1; }
page avant $A >/dev/null
docker exec $P-db mariadb-dump -uroot -pbanc wp > /tmp/$P.sql; dans 'tar -C /var/www/html -cf /tmp/etat.tar .htaccess wp-content'
C="docker exec $P-ng curl -s"
type_servi(){ for h in $P-wp localhost; do $C -o /dev/null -D - -H "Host: $P-wp" -H "Accept: image/avif,image/webp,*/*" "http://$h$1" | tr -d '\r' | awk -v h=$h 'NR==1{c=$2} tolower($1)=="content-type:"{t=$2} tolower($1)=="vary:"{v=v" "$2" "$3} tolower($1)=="content-length:"{l=$2} END{printf "  %s : %s %s, %s octets, Vary:%s\n",(h=="localhost"?"nginx":"apache"),c,t,l,v}'; done; }
html(){ $C -H "Host: $P-wp" -H "Accept: text/html,image/avif,image/webp" "http://$P-wp/$1/" > /tmp/$P.html; echo "  html /$1/ : picture=$(grep -o '<picture' /tmp/$P.html | wc -l | tr -d ' ') data-src=$(grep -oE 'data-(lazy-)?src(set)?=' /tmp/$P.html | wc -l | tr -d ' ') .webp=$(grep -oE '\.webp' /tmp/$P.html | wc -l | tr -d ' ') .avif=$(grep -oE '\.avif' /tmp/$P.html | wc -l | tr -d ' ')"; grep -oE '<img[^>]*(avant|apres)-[^>]*>' /tmp/$P.html | head -1 | cut -c1-260 | sed 's/^/    /'; }
photo(){ dans "cd /var/www/html/wp-content/uploads && find . -name '$1*-1024x*.jpg' | head -1 | sed 's|^\.|/wp-content/uploads|'"; }
etat(){ docker exec $P-db mariadb -uroot -pbanc wp -Ne "select option_name from wp_options where option_name not like '%transient%' order by 1" > /tmp/$P.o.$1; docker exec $P-db mariadb -uroot -pbanc wp -Ne "show tables" > /tmp/$P.t.$1; docker exec $P-db mariadb -uroot -pbanc wp -Ne "select concat('postmeta ',meta_key) from wp_postmeta group by meta_key union all select concat('usermeta ',meta_key) from wp_usermeta group by meta_key" | sort > /tmp/$P.m.$1; dans "cd /var/www/html && find . -path ./wp-content/plugins -prune -o -type f -print | sort" > /tmp/$P.f.$1; dans 'cat /var/www/html/.htaccess' > /tmp/$P.h.$1; docker exec $P-db mariadb -uroot -pbanc wp -Ne "select option_name from wp_options where option_name='cron' and option_value like '%x%'" >/dev/null; }
delta(){ for k in o t m f h; do n=$(comm -13 <(sort -u /tmp/$P.$k.$1) <(sort -u /tmp/$P.$k.$2)); case $k in o) L=options;; t) L=tables;; m) L=metas;; f) L=fichiers;; h) L=.htaccess;; esac; echo "  $L : $(printf '%s' "$n" | grep -c .)"; printf '%s\n' "$n" | grep . | head -${3:-14} | sed 's/^/     /'; done; }
for sv in $LISTE; do s=${sv%%:*}; v=${sv##*:}; {
  echo "== $s $v"
  docker exec $P-db mariadb -uroot -pbanc -e 'drop database wp; create database wp'; docker exec -i $P-db mariadb -uroot -pbanc wp < /tmp/$P.sql
  dans 'cd /var/www/html && find wp-content -mindepth 1 -delete; rm -f .htaccess; tar -xf /tmp/etat.tar'
  etat 0
  [ $s = temoin ] || wp plugin install /zips/$s.zip --activate | tail -1
  # visite de l'administration
  docker exec $P-ng sh -c "rm -f /tmp/c; curl -s -o /dev/null -c /tmp/c -b 'wordpress_test_cookie=WP+Cookie+check' -d 'log=admin&pwd=banc&testcookie=1' http://$P-wp/wp-login.php; for u in index.php plugins.php upload.php; do curl -s -L -o /dev/null -w '%{http_code} ' -b /tmp/c http://$P-wp/wp-admin/\$u; done"; echo "(visite admin)"
  etat 1; echo "-- après activation"; delta 0 1
  N=$(wp media import /photos/apres-1.jpg --porcelain | tail -1); page apres $N >/dev/null
  echo "-- image importée après activation"; dans 'cd /var/www/html/wp-content && find . -name "apres-1*" | sort | sed "s/^/     /"' | head -40
  case $s in
   ewww-image-optimizer) wp option update ewww_image_optimizer_webp 1 | tail -1; wp ewwwio optimize media --noprompt --force --webp-only | tail -40 ;;
   webp-converter-for-media) wp webp-converter regenerate | tail -3 ;;
   webp-uploads) echo "réglages : $(wp option get perflab_modern_image_format | tail -1)" ;;
  esac
  echo "-- servi avant réglage de livraison"; type_servi "$(photo avant-1)"; html avant; html apres
  case $s in
   ewww-image-optimizer) wp eval 'require_once ABSPATH."wp-admin/includes/admin.php"; $r=ewww_image_optimizer_webp_rewrite_verify(); if($r){ insert_with_markers(ewww_image_optimizer_htaccess_path(),"EWWWIO",$r); echo "règles posées"; }' | tail -1
     echo "-- servi avec les règles du bouton « Insert Rewrite Rules »"; type_servi "$(photo avant-1)"; wp option update ewww_image_optimizer_picture_webp 1 | tail -1; echo "-- option picture"; html avant ;;
  esac
  dans 'cd /var/www/html/wp-content && find . \( -path ./plugins -o -path ./themes \) -prune -o \( -name "*.webp" -o -name "*.avif" \) -print | sort | head -30 | sed "s/^/     /"'
  dans 'echo "--- .htaccess trouvés"; find /var/www/html -name .htaccess -not -path "*/plugins/*" | xargs grep -c . '
  [ $s = temoin ] || { wp plugin deactivate $s | tail -8 | cut -c1-300; echo "-- .htaccess racine après désactivation : $(dans "grep -c Rewrite /var/www/html/.htaccess") lignes Rewrite"; wp plugin uninstall $s | tail -8 | cut -c1-300; }
  etat 2; echo "-- reste après suppression"; if [ $s = temoin ]; then for k in o t m f h; do cp /tmp/$P.$k.2 /tmp/$P.$k.T; done; delta 0 2 40; else delta T 2 90; fi
  echo "-- servi après suppression"; type_servi "$(photo avant-1)"
 } > brut/$s.txt 2>&1; echo "$s ok"; done
