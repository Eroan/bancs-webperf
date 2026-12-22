# Montage commun, chargé par run.sh et essai.sh
set -eu
cd "$(dirname "$0")"; P=edl-seo-ia-rm-; ICI=$PWD; V=1.0.285
menage(){ docker rm -f ${P}web ${P}db >/dev/null 2>&1 || true; docker volume rm ${P}wp >/dev/null 2>&1 || true; docker network rm ${P}net >/dev/null 2>&1 || true; }
menage; trap menage EXIT
docker network create ${P}net >/dev/null; docker volume create ${P}wp >/dev/null
docker run -d --name ${P}db --network ${P}net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=banc -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
docker run -d --name ${P}web --network ${P}net -v ${P}wp:/var/www/html -e WORDPRESS_DB_HOST=${P}db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_CONFIG_EXTRA="define('SAVEQUERIES', true);" wordpress:7.2-php8.4-apache >/dev/null
wp(){ docker run --rm -i --user 33:33 --network ${P}net -v ${P}wp:/var/www/html -v "$ICI":/b:ro -e WORDPRESS_DB_HOST=${P}db -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=banc wordpress:cli-php8.4 wp "$@"; }
sql(){ docker exec ${P}db mariadb -uwp -pbanc wp -N -e "$1"; }
for i in $(seq 1 60); do docker exec ${P}db mariadb -uwp -pbanc wp -e 'SELECT 1' >/dev/null 2>&1 && docker exec ${P}web test -f /var/www/html/wp-config.php && break; sleep 1; done
wp core install --url=http://localhost --title=Banc --admin_user=banc --admin_password=banc --admin_email=banc@example.test --skip-email
wp rewrite structure '/%postname%/' --hard
wp plugin install https://downloads.wordpress.org/plugin/seo-by-rank-math.$V.zip --activate
wp eval '$m = array_unique( array_merge( get_option( "rank_math_modules" ), array( "redirections", "404-monitor" ) ) ); update_option( "rank_math_modules", $m ); \RankMath\Installer::create_tables( $m );'
wp rewrite flush --hard
docker exec ${P}web mkdir -p /var/www/html/wp-content/mu-plugins; docker cp mesure.php ${P}web:/var/www/html/wp-content/mu-plugins/mesure.php; docker cp mesure.sh ${P}web:/mesure.sh
{ wp core version; echo "Rank Math $(wp plugin get seo-by-rank-math --field=version)"; docker exec ${P}web php -r 'echo "PHP ", PHP_VERSION, "\n";'; docker exec ${P}db mariadb --version; } | tee brut/versions.txt

