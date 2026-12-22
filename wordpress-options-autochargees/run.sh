#!/bin/bash
# Banc complet : bash run.sh ; résultats dans brut/, synthèse par python3 synthese.py
set -eu
cd "$(dirname "$0")"; P=edl-cache-perf-wordpress-; ICI=$PWD
menage(){ docker rm -f ${P}web ${P}db >/dev/null 2>&1 || true; docker volume rm ${P}wp >/dev/null 2>&1 || true; docker network rm ${P}net >/dev/null 2>&1 || true; }
menage; trap menage EXIT
docker network create ${P}net >/dev/null; docker volume create ${P}wp >/dev/null
docker run -d --name ${P}db --network ${P}net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 --max-allowed-packet=64M >/dev/null
docker run -d --name ${P}web --network ${P}net -v ${P}wp:/var/www/html -e WORDPRESS_DB_HOST=${P}db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc wordpress:7.2-php8.4-apache >/dev/null
wp(){ docker run --rm -i --user 33:33 --network ${P}net -v ${P}wp:/var/www/html -v "$ICI":/b:ro -e WORDPRESS_DB_HOST=${P}db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc wordpress:cli-php8.4 wp "$@"; }
for i in $(seq 1 60); do docker exec ${P}db mariadb -uwp -pbanc wp -e 'SELECT 1' >/dev/null 2>&1 && docker exec ${P}web test -f /var/www/html/wp-config.php && break; sleep 1; done
wp core install --url=http://localhost --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email
docker exec ${P}web mkdir -p /var/www/html/wp-content/mu-plugins; docker cp mesure.php ${P}web:/var/www/html/wp-content/mu-plugins/mesure.php; docker cp mesure.sh ${P}web:/mesure.sh
{ wp core version; wp cli version; docker exec ${P}web php -r 'echo "PHP ", PHP_VERSION, "\n";'; docker exec ${P}db mariadb --version; } | tee brut/versions.txt
wp eval-file /b/valeurs.php | tee brut/valeurs.txt
: > brut/mesures.csv
etat(){ wp eval-file /b/charge.php "$2"; if [ "$3" = off ]; then wp eval 'global $wpdb; wp_set_options_autoload( $wpdb->get_col( "SELECT option_name FROM $wpdb->options WHERE option_name LIKE \"banc\\_%\"" ), false );'; fi; docker exec ${P}web bash /mesure.sh "$1" 40 >> brut/mesures.csv; }
for t in A B; do
  L="0-on 10-on 50-on 200-on 200-off"; [ $t = B ] && L="200-off 200-on 50-on 10-on 0-on"
  for e in $L; do etat "$t;$e" "${e%-*}" "${e#*-}"; done
done
# Commandes publiées, telles qu'imprimées (3 options de 100 Ko, une de 900 Ko)
wp eval-file /b/charge.php 3
wp eval 'add_option( "banc_grosse", str_repeat( "a", 900000 ), "", true );'
{
  echo '$ wp option list --autoload=on --format=total_bytes'; wp option list --autoload=on --format=total_bytes
  echo '$ wp option list --autoload=on --fields=option_name,size_bytes,autoload --format=csv | sort -t, -k2 -rn | head'; wp option list --autoload=on --fields=option_name,size_bytes,autoload --format=csv | sort -t, -k2 -rn | head
  echo '$ SQL par préfixe'; docker exec ${P}db mariadb -uwp -pbanc wp -e "SELECT SUBSTRING_INDEX(option_name, '_', 1) AS prefixe, COUNT(*) AS n, ROUND(SUM(LENGTH(option_value)) / 1024) AS ko FROM wp_options WHERE autoload IN ('yes', 'on', 'auto', 'auto-on') GROUP BY prefixe ORDER BY ko DESC LIMIT 5"
  echo '$ santé du site'; wp eval 'require_once ABSPATH . "wp-admin/includes/class-wp-site-health.php"; $r = ( new WP_Site_Health() )->get_test_autoloaded_options(); echo $r["status"], " : ", wp_strip_all_tags( $r["description"] ), "\n";'
  echo '$ wp option get-autoload banc_grosse'; wp option get-autoload banc_grosse
  echo '$ wp option set-autoload banc_grosse off'; wp option set-autoload banc_grosse off
  echo '$ wp option get-autoload banc_grosse'; wp option get-autoload banc_grosse
  echo '$ wp option list --autoload=on --format=total_bytes'; wp option list --autoload=on --format=total_bytes
  echo '$ wp option set-autoload banc_grosse on'; wp option set-autoload banc_grosse on
} 2>&1 | tee brut/commandes.txt
