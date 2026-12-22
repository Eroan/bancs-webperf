#!/bin/bash
# Joué dans le conteneur wordpress:cli
cd /var/www/html
wp() { php -d memory_limit=512M -d error_reporting=8191 /usr/local/bin/wp "$@"; }
i=0; until mariadb -h"$WORDPRESS_DB_HOST" -uroot -pbanc --skip-ssl -e 'select 1' >/dev/null 2>&1 && [ -f wp-config.php ]; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC base"; exit 1; }; sleep 1; done
q() { mariadb -h"$WORDPRESS_DB_HOST" -uroot -pbanc --skip-ssl -N wp -e "$1"; }
wp core multisite-install --url=http://banc.test --title=Reseau --admin_user=super --admin_password=banc --admin_email=a@exemple.test --skip-email >/dev/null
echo "version_wp=$(wp core version)"; echo "version_cli=$(wp cli version)"
echo "tables_1_site=$(q 'show tables' | wc -l | tr -d ' ')"
wp eval 'for($i=2;$i<=120;$i++){ $r=wpmu_create_blog("banc.test","/s$i/","Site $i",1); if(is_wp_error($r)) echo $r->get_error_message(); }'
echo "sites_en_base=$(q 'select count(*) from wp_blogs')"
echo "tables_120_sites=$(q 'show tables' | wc -l | tr -d ' ')"
echo "tables_du_site_2=$(q "show tables like 'wp\\_2\\_%'" | tr '\n' ' ')"
echo "tables_users=$(q "show tables like '%users'" | tr '\n' ' ')"
echo "get_sites_defaut=$(wp eval 'echo count(get_sites());')"
echo "get_sites_number_0=$(wp eval 'echo count(get_sites(["number"=>0]));')"
echo "wp_site_list=$(wp site list --field=url | wc -l | tr -d ' ')"
# cron ; règles d'adresses d'un réseau en sous-dossiers (écran « Configuration du réseau »)
printf '%s\n' 'RewriteEngine On' 'RewriteBase /' 'RewriteRule ^index\.php$ - [L]' 'RewriteRule ^([_0-9a-zA-Z-]+/)?wp-admin$ $1wp-admin/ [R=301,L]' 'RewriteCond %{REQUEST_FILENAME} -f [OR]' 'RewriteCond %{REQUEST_FILENAME} -d' 'RewriteRule ^ - [L]' 'RewriteRule ^([_0-9a-zA-Z-]+/)?(wp-(content|admin|includes).*) $2 [L]' 'RewriteRule ^([_0-9a-zA-Z-]+/)?(.*\.php)$ $2 [L]' 'RewriteRule . index.php [L]' > .htaccess
wp config set DISABLE_WP_CRON true --raw >/dev/null; mkdir -p wp-content/mu-plugins
echo '<?php add_action("banc_evt", function(){ update_option("banc_lance", get_current_blog_id()); });' > wp-content/mu-plugins/banc.php
plan() { wp eval 'delete_option("banc_lance"); wp_clear_scheduled_hook("banc_evt"); wp_schedule_single_event(time()-60,"banc_evt");' --url=http://banc.test/s2/; }
lu() { wp option get banc_lance --url=http://banc.test/s2/ 2>/dev/null || echo non; }
plan; echo "cron_temoin_echu=$(wp cron event list --url=http://banc.test/s2/ --field=hook | grep -c banc_evt)"
wp cron event run --due-now >/dev/null 2>&1; echo "cron_wpcli_sans_url=$(lu)"
curl -s -o /dev/null -w 'cron_racine_http=%{http_code}\n' http://banc.test/wp-cron.php?doing_wp_cron; sleep 2; echo "cron_racine_lance=$(lu)"
curl -s -o /dev/null -w 'cron_site2_http=%{http_code}\n' http://banc.test/s2/wp-cron.php?doing_wp_cron; sleep 2; echo "cron_url_du_site_lance=$(lu)"
plan; wp site list --field=url --site__in=1,2,3 | while read -r u; do wp cron event run --due-now --url="$u" </dev/null >/dev/null 2>&1; done; echo "cron_boucle_lance=$(lu)"
# search-replace
wp option update banc_txt 'ancien.test' >/dev/null; wp option update banc_txt 'ancien.test' --url=http://banc.test/s2/ >/dev/null; q "update wp_blogs set domain='ancien.test' where blog_id=3"
echo "sr_defaut=$(wp search-replace ancien.test neuf.test --dry-run --format=count)"
echo "sr_network=$(wp search-replace ancien.test neuf.test --dry-run --network --format=count)"
tab() { wp search-replace ancien.test neuf.test --dry-run --report-changed-only "$@" 2>/dev/null | grep '^wp_' | awk '{print $1"."$2}' | tr '\n' ' '; }
echo "sr_defaut_tables=$(tab)"; echo "sr_site2_tables=$(tab --url=http://banc.test/s2/)"; echo "sr_network_tables=$(tab --network)"
echo "sr_site2_prefixe_seul=$(tab --url=http://banc.test/s2/ 'wp_2_*')"
q "update wp_blogs set domain='banc.test' where blog_id=3"
# droits
wp user create chef chef@exemple.test --role=administrator --url=http://banc.test/s2/ --user_pass=banc >/dev/null
ESS='<p>A</p><iframe src="https://exemple.test/"></iframe><script>1</script>'
for u in chef super; do id=$(ESS="$ESS" wp eval 'kses_init(); echo wp_insert_post(["post_title"=>"t","post_status"=>"publish","post_content"=>getenv("ESS")]);' --url=http://banc.test/s2/ --user=$u); echo "contenu_$u=$(wp post get $id --field=post_content --url=http://banc.test/s2/)"
echo "droits_$u=$(wp eval 'foreach(["unfiltered_html","install_plugins","activate_plugins","edit_theme_options","manage_options","update_core"] as $c) echo $c,":",current_user_can($c)?"oui":"non"," ";' --url=http://banc.test/s2/ --user=$u)"; done
# switch_to_blog
mkdir -p wp-content/plugins/banc-ext; echo '<?php /* Plugin Name: Banc ext */ add_action("init",function(){ register_post_type("fiche_banc",["public"=>true]); }); function banc_ext(){}' > wp-content/plugins/banc-ext/banc-ext.php
wp plugin activate banc-ext --url=http://banc.test/s2/ >/dev/null
echo "ext_sur_site2=$(wp eval 'echo function_exists("banc_ext")?"chargée":"absente", post_type_exists("fiche_banc")?" type connu":" type inconnu";' --url=http://banc.test/s2/)"
echo "ext_apres_switch=$(wp eval 'switch_to_blog(2); echo function_exists("banc_ext")?"chargée":"absente", post_type_exists("fiche_banc")?" type connu":" type inconnu"," active_plugins=",count(get_option("active_plugins"));')"
echo "requetes_100_switch=$(wp eval 'global $wpdb; $a=$wpdb->num_queries; foreach(get_sites(["number"=>100,"fields"=>"ids"]) as $i){ switch_to_blog($i); get_option("blogname"); restore_current_blog(); } echo $wpdb->num_queries-$a;')"
echo "requetes_100_get_blog_option=$(wp eval 'global $wpdb; $a=$wpdb->num_queries; foreach(get_sites(["number"=>100,"fields"=>"ids"]) as $i){ get_blog_option($i,"blogname"); } echo $wpdb->num_queries-$a;')"
# export
echo "export_defaut_tables=$(wp db export - 2>/dev/null | grep -c '^CREATE TABLE')"
echo "tables_wpcli_site2=$(wp db tables --url=http://banc.test/s2/ | tr '\n' ' ')"
echo "tables_wpcli_site2_prefixe=$(wp db tables --url=http://banc.test/s2/ --all-tables-with-prefix | wc -l | tr -d ' ')"
echo "export_site2=$(wp db export - --tables="$(wp db tables --url=http://banc.test/s2/ --all-tables-with-prefix --format=csv)" 2>/dev/null | grep -c '^CREATE TABLE')"
echo "dossier_medias_site2=$(wp eval 'echo str_replace(ABSPATH,"",wp_upload_dir()["basedir"]);' --url=http://banc.test/s2/)"
echo "limite_memoire=$(wp eval 'echo WP_MEMORY_LIMIT;')"
echo "maj_base_seul=$(wp core update-db 2>&1 | tail -1)"
echo "maj_base_reseau=$(wp core update-db --network 2>&1 | tail -1)"
echo FIN=1
