#!/bin/bash
# Banc : courriels de WooCommerce capturés par Mailpit. Aucun port publié hors de 127.0.0.1.
set -u
P=${PREFIXE:-banc-courriel}; ICI=$(cd "$(dirname "$0")" && pwd)
WP_IMG=${WP_IMG:-wordpress:7.2-php8.4-apache}; CLI_IMG=${CLI_IMG:-wordpress:cli-php8.4}
MP_IMG=${MP_IMG:-axllent/mailpit:v1.35.1}; WC=${WC:-11.4.1}
menage(){ docker rm -f $P-wp $P-db $P-mailpit >/dev/null 2>&1; docker volume rm $P-html >/dev/null 2>&1; docker network rm $P-net >/dev/null 2>&1; }
trap menage EXIT; menage
docker network create $P-net >/dev/null
docker run -d --name $P-mailpit --network $P-net -p 127.0.0.1::8025 $MP_IMG >/dev/null || exit 1
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.8 >/dev/null
docker run -d --name $P-wp --network $P-net -v $P-html:/var/www/html -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp \
  -e WORDPRESS_CONFIG_EXTRA="define('WP_ENVIRONMENT_TYPE','local'); define('MAILPIT_HOTE','$P-mailpit'); define('DISABLE_WP_CRON', true);" $WP_IMG >/dev/null
wp(){ docker run --rm --user 33:33 --network $P-net --volumes-from $P-wp -e HOME=/tmp -e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp \
  -e WORDPRESS_CONFIG_EXTRA="define('WP_ENVIRONMENT_TYPE','local'); define('MAILPIT_HOTE','$P-mailpit'); define('DISABLE_WP_CRON', true);" $CLI_IMG php -d memory_limit=512M /usr/local/bin/wp "$@"; }
API=http://$(docker port $P-mailpit 8025/tcp | head -1)
messages(){ curl -s "$API/api/v1/messages" | python3 -c "
import sys,json
m=json.load(sys.stdin)['messages']
print('   ',len(m),'message(s)')
for x in reversed(m): print('     ->',x['To'][0]['Address'],'|',x['Subject'])"; }
vide(){ curl -s -X DELETE "$API/api/v1/messages" >/dev/null; }
for i in $(seq 60); do wp db query 'SELECT 1' >/dev/null 2>&1 && break; sleep 2; done
wp core install --url=http://exemple.test --title=Banc --admin_user=banc --admin_password=banc --admin_email=boutique@exemple.test --skip-email
docker exec $P-wp mkdir -p /var/www/html/wp-content/mu-plugins
for f in mailpit.php vider.php; do docker cp "$ICI/$f" $P-wp:/var/www/html/wp-content/mu-plugins/ >/dev/null; done
docker cp "$ICI/scenario.php" $P-wp:/var/www/html/scenario.php >/dev/null
wp plugin install woocommerce --version=$WC --activate 2>&1 | tail -1
echo "WordPress $(wp core version), WooCommerce $(wp plugin get woocommerce --field=version), PHP $(docker exec $P-wp php -r 'echo PHP_VERSION;'), Mailpit $(curl -s $API/api/v1/info | python3 -c 'import sys,json;print(json.load(sys.stdin)["Version"])')"
wp option update banc_produit "$(wp eval '$p=new WC_Product_Simple();$p->set_name("Produit");$p->set_regular_price("10");$p->set_status("publish");echo $p->save();')" >/dev/null
echo "== 0. wp_mail() seul"; vide
wp eval 'var_dump( wp_mail( "essai@exemple.test", "Essai Mailpit", "Corps" ) );'; messages
for c in attente attente-vers-cours attente-vers-pause creee-en-cours pause-vers-cours cours-vers-terminee cours-vers-pause; do echo "== 1. $c"; vide; wp eval-file scenario.php $c; messages; done
echo "== 2. type « commande en cours » désactivé"; vide
wp option update woocommerce_customer_processing_order_settings '{"enabled":"no"}' --format=json >/dev/null; wp eval-file scenario.php attente-vers-cours; messages
wp option delete woocommerce_customer_processing_order_settings >/dev/null
echo "== 3. admin_email changé, réglage « Nouvelle commande » jamais enregistré, puis enregistré avec l'ancienne adresse"; vide
wp eval 'add_filter("send_site_admin_email_change_email","__return_false"); update_option("admin_email","nouvelle@exemple.test");'; wp eval-file scenario.php attente-vers-cours; messages; vide
wp option update woocommerce_new_order_settings '{"enabled":"yes","recipient":"boutique@exemple.test"}' --format=json >/dev/null; wp eval-file scenario.php attente-vers-cours; messages
echo "   options WooCommerce restées à l'ancienne adresse :"; wp option get woocommerce_email_from_address; wp option get woocommerce_stock_email_recipient
echo "== 4. envoi différé (fonctionnalité deferred_transactional_emails)"; vide
wp option update woocommerce_feature_deferred_transactional_emails_enabled yes >/dev/null; wp eval-file scenario.php attente-vers-cours; echo "  avant la file :"; messages
wp action-scheduler action list --hook=woocommerce_send_queued_transactional_email --fields=hook,status,group --format=csv 2>/dev/null | sort | uniq -c
wp action-scheduler run --hooks=woocommerce_send_queued_transactional_email 2>&1 | tail -1; echo "  après la file :"; messages
echo "== 5. journal transactional-emails"; docker exec $P-wp sh -c 'cat wp-content/uploads/wc-logs/transactional-emails-*.log' | cut -c1-230 | tail -14
