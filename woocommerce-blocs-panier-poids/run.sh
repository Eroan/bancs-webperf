#!/bin/bash
# Série du banc woocommerce-blocs-panier-poids : une installation neuve par version de WordPress (7.1.5 puis 7.2.0),
# WooCommerce 11.3.1, Storefront 4.6.2 et Twenty Twenty-Five ; panier et commande en blocs puis en codes courts.
# Conteneurs, volume et réseau préfixés banc-wcbp-, supprimés après chaque version.
set -euo pipefail
cd "$(dirname "$0")"
DBI=mariadb:11.8; CLI=wordpress:cli-php8.4
[ -x vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell ] || vendor/recuperer-chrome.sh
vendor/recuperer-zips.sh >/dev/null
export CHARGE="$(top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {printf "inactivité médiane %.1f %%", (v[2]+v[3])/2}')"
SERIE="brut/serie-$(date -u +%Y-%m-%dT%H-%M)"; mkdir -p "$SERIE"
P=banc-wcbp
menage(){ docker rm -f $P-wp $P-db >/dev/null 2>&1 || true; docker volume rm $P-html >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; }
trap menage EXIT
for WPV in 7.1.5 7.2.0; do
  WPI=wordpress:$WPV-php8.4-apache
  for i in "$WPI" "$DBI" "$CLI"; do docker image inspect "$i" --format "$i {{index .RepoDigests 0}}"; done >> "$SERIE/images.txt"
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
  wp theme install /zips/storefront.4.6.2.zip >/dev/null
  wp plugin install /zips/woocommerce.11.3.1.zip --activate >/dev/null
  I="$SERIE/installation-$WPV.txt"
  wp eval 'WC_Install::install(); WC_Install::newly_installed(); update_option("woocommerce_coming_soon", "no"); echo "WordPress ", get_bloginfo("version"), " WooCommerce ", get_option("woocommerce_version"), " coming_soon=", get_option("woocommerce_coming_soon"), "\n";' > "$I"
  ID=$(wp eval '$p = new WC_Product_Simple(); $p->set_name("Produit du banc"); $p->set_regular_price("10"); $p->set_status("publish"); echo $p->save();')
  CC_P=$(wp post create --post_type=page --post_status=publish --post_title='Panier CC' --post_name=panier-cc --post_content='<!-- wp:shortcode -->[woocommerce_cart]<!-- /wp:shortcode -->' --porcelain)
  CC_C=$(wp post create --post_type=page --post_status=publish --post_title='Commande CC' --post_name=commande-cc --post_content='<!-- wp:shortcode -->[woocommerce_checkout]<!-- /wp:shortcode -->' --porcelain)
  BL_P=$(wp option get woocommerce_cart_page_id); BL_C=$(wp option get woocommerce_checkout_page_id)
  echo "produit=$ID pages_blocs=$BL_P,$BL_C pages_codes_courts=$CC_P,$CC_C" >> "$I"
  curl -s -D - -o /dev/null -H 'Accept-Encoding: gzip' "$O/wp-includes/js/dist/components.min.js" | tr -d '\r' | grep -i -E '^(content-encoding|content-type):' | sed "s/^/components.min.js /" >> "$I"
  for THEME in storefront twentytwentyfive; do
    wp theme activate $THEME >/dev/null
    for MODE in blocs codes-courts; do
      if [ $MODE = blocs ]; then wp option update woocommerce_cart_page_id $BL_P >/dev/null; wp option update woocommerce_checkout_page_id $BL_C >/dev/null
      else wp option update woocommerce_cart_page_id $CC_P >/dev/null; wp option update woocommerce_checkout_page_id $CC_C >/dev/null; fi
      PANIER="/$(wp post get $(wp option get woocommerce_cart_page_id) --field=post_name)/"
      COMMANDE="/$(wp post get $(wp option get woocommerce_checkout_page_id) --field=post_name)/"
      echo "$WPV $THEME $(wp eval 'echo wp_get_theme()->get("Version");') $MODE panier=$PANIER commande=$COMMANDE" >> "$I"
      node banc.mjs "$O" "$ID" "$PANIER" "$COMMANDE" "$WPV $THEME $MODE" "$SERIE/$WPV-$THEME-$MODE.json" >/dev/null
    done
  done
  menage
done
python3 synthese.py "$SERIE"
