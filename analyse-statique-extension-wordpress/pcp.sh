wp() { php -d memory_limit=768M -d error_reporting=0 /usr/local/bin/wp --allow-root "$@"; }
i=0; until mariadb -h"$DBH" -uroot -p"$DBP" --skip-ssl -e 'select 1' >/dev/null 2>&1; do i=$((i+1)); [ "$i" -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
mkdir -p /w && cd /w && wp core download --version=7.2 --quiet
wp config create --dbname=wp --dbuser=root --dbpass="$DBP" --dbhost="$DBH" --skip-check --quiet
wp core install --url=http://banc.test --title=Banc --admin_user=banc --admin_password="$DBP" --admin_email=banc@example.org --skip-email --quiet
wp plugin install plugin-check --version=2.2.0 --activate --quiet
mkdir wp-content/plugins/exemple-banc && cp /exemple/exemple-banc.php wp-content/plugins/exemple-banc/
echo "Plugin Check $(wp plugin get plugin-check --field=version), WordPress $(wp core version)"
wp plugin check exemple-banc --format=csv --fields=line,type,code
