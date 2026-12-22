#!/bin/bash
# Usage : monter.sh <préfixe> <port>. Écrit montage.json (mot de passe jetable, non commité).
set -euo pipefail
cd "$(dirname "$0")"
P=$1; PORT=$2; MDP=$(openssl rand -hex 12); O="http://localhost:$PORT"
X="define('WP_HTTP_BLOCK_EXTERNAL',true);define('DISABLE_WP_CRON',true);"
bash vendor/recuperer-zips.sh >/dev/null
docker network create "$P-net" >/dev/null
docker run -d --name "$P-db" --network "$P-net" -e MARIADB_ROOT_PASSWORD="$MDP" -e MARIADB_DATABASE=wp mariadb:11.8 >/dev/null
docker run -d --name "$P-web" --network "$P-net" -p "127.0.0.1:$PORT:80" -v "$P-html:/var/www/html" \
  -e WORDPRESS_DB_HOST="$P-db" -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD="$MDP" -e WORDPRESS_DB_NAME=wp \
  -e WORDPRESS_CONFIG_EXTRA="$X" wordpress:7.2-php8.4-apache >/dev/null
wp(){ docker run --rm --network "$P-net" -v "$P-html:/var/www/html" -v "$PWD:/banc:ro" \
  -e WORDPRESS_DB_HOST="$P-db" -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD="$MDP" -e WORDPRESS_DB_NAME=wp \
  -e WORDPRESS_CONFIG_EXTRA="$X" --user 33:33 wordpress:cli-php8.4 wp "$@"; }
for i in $(seq 90); do
  c=$(curl -s -o /dev/null -w '%{http_code}' "$O/" || true)
  if [ "$c" = 302 ]; then break; fi
  sleep 2
done
wp core install --url="$O" --title=banc --admin_user=banc --admin_password="$MDP" --admin_email=banc@example.com --skip-email >/dev/null
wp rewrite structure '/%postname%/' >/dev/null
docker cp htaccess.txt "$P-web:/var/www/html/.htaccess" >/dev/null
docker exec "$P-web" mkdir -p /var/www/html/wp-content/mu-plugins
docker cp mu-banc.php "$P-web:/var/www/html/wp-content/mu-plugins/banc.php" >/dev/null
wp theme install /banc/vendor/storefront.4.6.2.zip --activate >/dev/null
wp plugin install /banc/vendor/woocommerce.11.4.1.zip --activate >/dev/null
wp plugin install /banc/vendor/woocommerce-gateway-stripe.11.3.0.zip >/dev/null
wp eval-file /banc/peupler.php
wp rewrite flush >/dev/null
printf '{"prefixe":"%s","origine":"%s","mdp":"%s"}\n' "$P" "$O" "$MDP" > montage.json
curl -s -o /dev/null -w 'fiche produit : %{http_code}\n' "$O/product/produit-du-banc/"
