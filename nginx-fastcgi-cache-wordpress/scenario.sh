#!/bin/bash
# Exécuté dans le conteneur Debian 13.
mkdir -p /var/www/b /run/php /var/cache/nginx; cp /b/www/* /var/www/b/; rm -f /etc/nginx/sites-enabled/*; cp /b/conf/cache-zone.conf /etc/nginx/conf.d/cache-wordpress.conf; cp /b/conf/cache-php.conf /etc/nginx/; cp /b/conf/site.conf /etc/nginx/sites-enabled/b
chmod 777 /tmp; php-fpm8.4 -D; nginx -t 2>&1 | tail -1; nginx; nginx -v 2>&1; sleep .5; U=http://127.0.0.1
q() { local e=$1; shift; local o; o=$(curl -s -D /tmp/h "$@"); printf '%-46s %s %-8s attendu %-8s %s\n' "$t" "$(head -1 /tmp/h | cut -d' ' -f2)" "$(grep -i '^x-cache' /tmp/h | tr -d '\r' | cut -d' ' -f2)" "$e" "$o"; }
echo; echo "### 1. ce qui est mis en cache"
t="/page/ 1er passage"; q MISS $U/page/; t="/page/ 2e passage"; q HIT $U/page/
t="/page/?utm_source=a&gclid=b"; q HIT "$U/page/?utm_source=a&gclid=b"; t="/page/?couleur=bleu&utm_source=a"; q BYPASS "$U/page/?couleur=bleu&utm_source=a"
t="/page/ cookie wordpress_logged_in"; q BYPASS -b 'wordpress_logged_in_x=1' $U/page/; t="/page/ cookie panier"; q BYPASS -b 'woocommerce_items_in_cart=1' $U/page/
t="/page/ cookie sans rapport"; q HIT -b '_ga=1' $U/page/; t="POST /page/"; q BYPASS -d a=1 $U/page/; t="/wp-login.php"; q BYPASS $U/wp-login.php; t="/panier/"; q BYPASS $U/panier/
for p in cookie prive perdu; do t="/$p/ 1er"; q MISS $U/$p/; t="/$p/ 2e"; q MISS $U/$p/; done
echo; echo "### 2. HEAD puis GET"; t="HEAD /tete/"; q MISS -I $U/tete/ | head -1; t="GET /tete/ ensuite"; q MISS $U/tete/; t="GET /tete/ 2e"; q HIT $U/tete/
sed -i 's/\$scheme\$request_method\$host/$scheme$host/' /etc/nginx/cache-php.conf; nginx -s reload; sleep .5
echo "-- même essai, clé sans \$request_method"; t="HEAD /tete2/"; q MISS -I $U/tete2/ | head -1; t="GET /tete2/ ensuite"; q HIT $U/tete2/
cp /b/conf/cache-php.conf /etc/nginx/; nginx -s reload; sleep .5
echo; echo "### 3. verrou : 5 requêtes simultanées sur une page de 0,5 s absente du cache"; for i in 1 2 3 4 5; do curl -s $U/lent/ & done | sed 's/exécution/\n&/g' | grep . | sort | uniq -c; wait
echo; echo "### 4. purge d'une adresse par la clé"
c="httpGET127.0.0.1/page/"; m=$(printf %s "$c" | md5sum | cut -d' ' -f1); f=/var/cache/nginx/wordpress/${m: -1}/${m: -3:2}/$m; ls $f; grep -a '^KEY' $f; rm $f; t="/page/ après rm"; q MISS $U/page/
echo "-- purge complète"; find /var/cache/nginx/wordpress -type f | wc -l; find /var/cache/nginx/wordpress -type f -delete; t="/page/ après purge"; q MISS $U/page/
echo; echo "### 5. PHP-FPM arrêté, entrée périmée"; sed -i 's/200 301 10m/200 301 1s/' /etc/nginx/cache-php.conf; nginx -s reload; sleep .5; t="/stale/"; q MISS $U/stale/; t="/panne/"; q MISS $U/panne/; sleep 2; touch /tmp/panne; t="/panne/ PHP répond 500"; q STALE $U/panne/; sleep 1
t="/stale/ périmée, PHP en marche"; q STALE $U/stale/; sleep .5; t="/stale/ juste après"; q HIT $U/stale/; sleep 2; pkill -x php-fpm8.4; sleep .5; t="/stale/ PHP arrêté"; q STALE $U/stale/; t="/jamais-vue/ PHP arrêté"; q MISS $U/jamais-vue/ | head -1
