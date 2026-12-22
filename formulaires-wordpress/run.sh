#!/bin/bash
# bash run.sh monter | preparer <extension> | cas <option=valeur…> | demonter
set -u
P=edl-formulaires-multilingue-constructeurs${N:-}; PORT=${PORT:-8391}; D=$(cd "$(dirname "$0")" && pwd)
[ -f "$D/.acces${N:-}" ] || openssl rand -hex 12 > "$D/.acces${N:-}"; X=$(cat "$D/.acces${N:-}")
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_NAME=wp -e WORDPRESS_DB_PASSWORD=$X"
wpc() { docker run --rm -i --network $P --user 33:33 -e HOME=/tmp $E -v $P-html:/var/www/html -v "$D:/b:ro" wordpress:cli-php8.4 php -d memory_limit=768M /usr/local/bin/wp "$@"; }
case $1 in
monter)
  docker network create $P >/dev/null
  docker run -d --name $P-db --network $P --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=$X -e MARIADB_DATABASE=wp mariadb:11.4 >/dev/null
  docker run -d --name $P-web --network $P -p 127.0.0.1:$PORT:80 $E -v $P-html:/var/www/html wordpress:7.2-php8.4-apache >/dev/null
  for i in $(seq 60); do docker run --rm --network $P wordpress:cli-php8.4 mariadb -h$P-db -uroot -p$X --skip-ssl -e 'select 1' >/dev/null 2>&1 && break; sleep 1; done
  # wp-cli dans le conteneur web : dix fois plus rapide qu'un conteneur par commande
  docker run --rm --entrypoint cat wordpress:cli-php8.4 /usr/local/bin/wp | docker exec -i $P-web sh -c 'cat > /usr/local/bin/wp'; docker cp "$D" $P-web:/b >/dev/null 2>&1
  wpc core install --url=http://127.0.0.1:$PORT --title=Banc --admin_user=banc --admin_password=$X --admin_email=banc@example.com --skip-email
  wpc rewrite structure '/%postname%/'; wpc theme install generatepress --activate
  docker exec $P-web mkdir -p /var/www/html/wp-content/mu-plugins; docker cp "$D/mu/banc.php" $P-web:/var/www/html/wp-content/mu-plugins/banc.php
  wpc post create --post_type=page --post_status=publish --post_title=Temoin --post_name=temoin --post_content='<!-- wp:paragraph --><p>Page sans formulaire.</p><!-- /wp:paragraph -->'
  wpc post create --post_type=page --post_status=publish --post_title=Contact --post_name=contact --post_content='vide'
  echo "TÉMOIN : WordPress $(wpc core version), thème $(wpc theme list --status=active --field=name) $(wpc theme get generatepress --field=version)";;
wp) shift; docker exec -i -u 33 -e HOME=/tmp -w /var/www/html $P-web php -d memory_limit=768M /usr/local/bin/wp "$@";;
demonter) docker rm -f $P-web $P-db; docker volume rm $P-html; docker network rm $P; rm -f "$D/.acces${N:-}";;
esac
