#!/bin/bash
# serveur.sh <version de WordPress> : installe, puis relève quatre états sur une page en blocs et une page Elementor.
set -u
cd "$(dirname "$0")"; B="$PWD"; V="$1"; N="elblocs-$(echo "$V" | tr . -)"; X() { docker exec -u www-data "$N-web" "$@"; }
W() { docker exec -u 33:33 -e HOME=/tmp "$N-web" php -d memory_limit=512M /tmp/wp.phar --path=/var/www/html "$@"; }
docker rm -f "$N-web" "$N-db" >/dev/null 2>&1; docker network rm "$N" >/dev/null 2>&1; docker network create "$N" >/dev/null
docker run -d --name "$N-db" --network "$N" --network-alias db --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.4 >/dev/null
docker run -d --name "$N-web" --network "$N" -e WORDPRESS_DB_HOST=db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp -v "$B":/b:ro "wordpress:$V" >/dev/null
docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp > "dl/wp-$V.phar"; docker cp -q "dl/wp-$V.phar" "$N-web":/tmp/wp.phar; docker exec "$N-web" chmod 644 /tmp/wp.phar
i=0; until W db query 'select 1' >/dev/null 2>&1 || docker exec "$N-web" php -r 'exit(@mysqli_connect("db","root","banc","wp")?0:1);' 2>/dev/null; do i=$((i+1)); [ $i -lt 90 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
W core install --url=http://localhost --title=banc --admin_user=admin --admin_password=banc --admin_email=a@example.com --skip-email >/dev/null
W theme install /b/dl/gp.zip --activate >/dev/null; W option update permalink_structure '' >/dev/null
P=$(W post create --post_type=page --post_status=publish --post_title=blocs --post_content='<!-- wp:paragraph --><p>Un paragraphe en blocs.</p><!-- /wp:paragraph -->' --porcelain)
cp mu/correctif.php.txt "dl/correctif-$V.php"
etat() { # $1 nom de l'état
  docker exec "$N-web" apache2ctl -k graceful >/dev/null 2>&1; sleep 3
  for couple in "blocs:$P" ${E:+"elementor:$E"}; do local page="${couple%%:*}" id="${couple##*:}"
    docker exec "$N-web" curl -s -o /tmp/p.html -w '%{http_code}' "http://localhost/?page_id=$id" > "dl/$V.code"
    docker exec "$N-web" cat /tmp/p.html > "brut/$V-$1-$page.html"
    echo "$1|$page|$(cat "dl/$V.code")|$(W eval 'echo json_encode([wp_should_output_buffer_template_for_enhancement(), wp_should_load_block_assets_on_demand()]);')"
    grep -oE "<link[^>]+rel=['\"]stylesheet['\"][^>]*>" "brut/$V-$1-$page.html" | grep -oE "href=['\"][^'\"]+" | cut -c7- | sed 's/&#038;/\&/g' | while IFS= read -r u; do
      echo "  $(docker exec "$N-web" sh -c "curl -s '$u' | gzip -6 -c | wc -c; curl -s '$u' | wc -c" | tr '\n' ' ')$(echo "$u" | sed -E 's#https?://localhost/##; s/\?.*//')"; done
  done; }
{ echo "# WordPress $(W core version) ; PHP $(docker exec "$N-web" php -r 'echo PHP_VERSION;') ; GeneratePress $(W theme get generatepress --field=version) ; adresse témoin $(docker exec "$N-web" curl -s "http://localhost/?page_id=$P" | grep -c 'Un paragraphe en blocs')"
  E=""; etat sans-elementor
  W plugin install /b/dl/el.zip --activate >/dev/null; docker exec "$N-web" curl -s -o /dev/null 'http://localhost/wp-admin/admin-ajax.php?action=x'
  S=$(W eval-file /b/page-elementor.php); echo "# Elementor $(W plugin get elementor --field=version) ; $S"; E=$(echo "$S" | awk '/OK/ {print $3}')
  etat elementor
  docker exec "$N-web" sh -c "mkdir -p wp-content/mu-plugins && cp /b/dl/correctif-$V.php wp-content/mu-plugins/styles-de-blocs-a-la-demande.php"
  etat elementor-correctif; } > "brut/$V.txt" 2>&1
docker rm -f "$N-web" "$N-db" >/dev/null; docker network rm "$N" >/dev/null; echo "fini $V"
