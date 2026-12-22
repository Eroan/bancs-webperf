#!/bin/bash
cd "$(dirname "$0")"; P=edl-images-video-ico; U=http://localhost:8793
fin(){ docker rm -f $P-wp $P-db >/dev/null 2>&1; docker network rm $P-net >/dev/null 2>&1; }; fin; trap fin EXIT
docker network create $P-net >/dev/null
docker run -d --name $P-db --network $P-net -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.4 >/dev/null
docker run -d --name $P-wp --network $P-net -p 8793:80 -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp wordpress:7.2-php8.4-apache >/dev/null
until docker exec $P-db mariadb -uroot -pbanc wp -e 'select 1' >/dev/null 2>&1; do sleep 1; done
until docker exec $P-wp test -f /var/www/html/wp-config.php; do sleep 1; done
python3 -c "from PIL import Image,ImageDraw as D; i=Image.new('RGB',(512,512),(10,80,60)); D.Draw(i).ellipse((90,90,420,420),fill=(255,200,0)); i.save('/tmp/$P.png')"
docker cp /tmp/$P.png $P-wp:/tmp/icone.png >/dev/null
docker exec -i -u 33 $P-wp php > /dev/null <<'PHP'
<?php $_SERVER['HTTP_HOST']='localhost:8793'; define('WP_INSTALLING',true); require '/var/www/html/wp-load.php'; require_once ABSPATH.'wp-admin/includes/upgrade.php'; wp_install('Banc','admin','a@example.com',true,'','banc'); update_option('siteurl','http://localhost:8793'); update_option('home','http://localhost:8793'); update_option('permalink_structure','/%postname%/');
PHP
docker exec -i -u 33 $P-wp php <<'PHP'
<?php $_SERVER['HTTP_HOST']='localhost:8793'; require '/var/www/html/wp-load.php'; foreach(['file','image','media','class-wp-site-icon'] as $f) require_once ABSPATH."wp-admin/includes/$f.php";
$icone = new WP_Site_Icon; add_filter('intermediate_image_sizes_advanced',[$icone,'additional_sizes']); copy('/tmp/icone.png','/tmp/i2.png');
$id=media_handle_sideload(['name'=>'icone.png','tmp_name'=>'/tmp/i2.png'],0); update_option('site_icon',$id); flush_rewrite_rules(true); echo 'tailles : '.implode(' ',array_keys(wp_get_attachment_metadata($id)['sizes'])),"\n";
file_put_contents(ABSPATH.'.htaccess',"<IfModule mod_rewrite.c>\nRewriteEngine On\nRewriteBase /\nRewriteCond %{REQUEST_FILENAME} !-f\nRewriteCond %{REQUEST_FILENAME} !-d\nRewriteRule . /index.php [L]\n</IfModule>\n");
PHP
echo "== cœur seul"; curl -s $U/ | grep -iE 'rel="(icon|apple-touch-icon)"|TileImage'
echo "-- /favicon.ico"; for m in GET HEAD; do echo "$m"; curl -s -X $m $([ $m = HEAD ] && echo -I) -o /dev/null -D - $U/favicon.ico | grep -iE "^HTTP|^location|^content-type|cache-control"; done; node chrome.mjs $U/
docker exec $P-wp mkdir -p /var/www/html/wp-content/mu-plugins; docker cp mu.php $P-wp:/var/www/html/wp-content/mu-plugins/icone-svg.php >/dev/null
echo '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><circle cx="5" cy="5" r="4"/></svg>' > /tmp/$P.svg; docker cp /tmp/$P.svg $P-wp:/var/www/html/icon.svg >/dev/null
echo "== avec le filtre"; curl -s $U/ | grep -iE 'rel="(icon|apple-touch-icon)"|TileImage'; node chrome.mjs $U/
docker logs $P-wp 2>/dev/null | grep -E "HeadlessChrome|Chrome/" | grep -E "ico|icon" | awk '{print "journal Apache :",$7,$9}' | sort | uniq -c
