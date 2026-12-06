#!/bin/bash
# Série du banc woocommerce-mini-cart-boucle : une installation WordPress neuve par version de WooCommerce (11.2.1 puis
# 11.3.1), mêmes images, même thème. Conteneurs, volume et réseau préfixés banc-wcmc-, supprimés après chaque version.
set -euo pipefail
cd "$(dirname "$0")"
WPI=wordpress:7.1.5-php8.4-apache; DBI=mariadb:11.8; CLI=wordpress:cli-php8.4
[ -x vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell ] || vendor/recuperer-chrome.sh
vendor/recuperer-woocommerce.sh >/dev/null
export CHARGE="$(top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {printf "inactivité médiane %.1f %%", (v[2]+v[3])/2}')"
SERIE="brut/serie-$(date -u +%Y-%m-%dT%H-%M)"; mkdir -p "$SERIE"
for i in "$WPI" "$DBI" "$CLI"; do docker image inspect "$i" --format "$i {{index .RepoDigests 0}}"; done > "$SERIE/images.txt"
P=banc-wcmc
menage(){ docker rm -f $P-wp $P-db >/dev/null 2>&1 || true; docker volume rm $P-html >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; }
trap menage EXIT
for V in 11.2.1 11.3.1; do
  menage
  MDP=$(openssl rand -hex 16)   # base et administrateur jetables, détruits avec les conteneurs
  docker network create $P-net >/dev/null
  docker run -d --name $P-db --network $P-net -e MARIADB_ROOT_PASSWORD=$MDP -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=$MDP $DBI >/dev/null
  docker run -d --name $P-wp --network $P-net -p 127.0.0.1::80 -v $P-html:/var/www/html \
    -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=$MDP -e WORDPRESS_DB_NAME=wp $WPI >/dev/null
  PORT=$(docker port $P-wp 80/tcp | head -1 | sed 's/.*://'); O="http://127.0.0.1:$PORT"
  for i in $(seq 90); do c=$(curl -s -o /dev/null -w '%{http_code}' "$O/" || true); [ "$c" = 302 ] && break; sleep 2; done
  wp(){ docker run --rm --network $P-net -v $P-html:/var/www/html -v "$PWD/vendor:/zips:ro" -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=$MDP -e WORDPRESS_DB_NAME=wp --user 33:33 $CLI wp "$@"; }
  for i in $(seq 30); do wp db check >/dev/null 2>&1 && break; sleep 2; done
  wp core install --url="$O" --title=banc --admin_user=banc --admin_password="$MDP" --admin_email=banc@exemple.com --skip-email >/dev/null
  wp rewrite structure '/%postname%/' >/dev/null
  docker exec $P-wp sh -c 'printf "%s\n" "# BEGIN WordPress" "RewriteEngine On" "RewriteBase /" "RewriteRule ^index\\.php$ - [L]" "RewriteCond %{REQUEST_FILENAME} !-f" "RewriteCond %{REQUEST_FILENAME} !-d" "RewriteRule . /index.php [L]" "# END WordPress" > /var/www/html/.htaccess'
  wp theme activate twentytwentyfive >/dev/null
  wp plugin install /zips/woocommerce.$V.zip --activate >/dev/null
  wp eval 'WC_Install::install(); echo get_option("woocommerce_version"), " ", get_post_field("post_name", wc_get_page_id("cart")), " ", get_post_field("post_name", wc_get_page_id("checkout")), "\n";' > "$SERIE/installation-$V.txt"
  # Première visite de l'admin, que wp-cli ne fait pas : woocommerce_newly_installed pose woocommerce_hooked_blocks_version
  # (Mini-Cart accroché à la navigation de l'en-tête) et le mode « bientôt disponible » ; la boutique est ensuite lancée.
  wp eval 'WC_Install::newly_installed(); update_option("woocommerce_coming_soon", "no"); echo "hooked_blocks_version=", get_option("woocommerce_hooked_blocks_version"), " coming_soon=", get_option("woocommerce_coming_soon"), "\n";' >> "$SERIE/installation-$V.txt"
  wp post create --post_type=product --post_status=publish --post_title='Produit du banc' >/dev/null
  wp eval 'echo get_bloginfo("version"), " ", wp_get_theme()->get("Version"), "\n";' >> "$SERIE/installation-$V.txt"
  node banc.mjs "$O" "$V" "$SERIE/woocommerce-$V.json" >/dev/null
  menage
done
python3 synthese.py "$SERIE"
