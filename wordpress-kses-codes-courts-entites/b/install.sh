#!/bin/sh
# Lancé dans le conteneur wordpress:cli : attend la base par une requête réelle, installe WordPress, imprime un témoin.
set -eu
i=0; until mariadb -h"$WORDPRESS_DB_HOST" -uroot -p"$WORDPRESS_DB_PASSWORD" --skip-ssl -e 'select 1' >/dev/null 2>&1; do
  i=$((i+1)); [ "$i" -lt 60 ] || { echo "ÉCHEC : base injoignable après 60 s"; exit 1; }; sleep 1; done
cd /var/www/html
wp core is-installed 2>/dev/null || wp core install --url=http://banc.test --title=banc --admin_user=banc --admin_password="$WORDPRESS_DB_PASSWORD" --admin_email=banc@exemple.com --skip-email >/dev/null
echo "TÉMOIN : WordPress $(wp core version) installé"
wp eval-file /b/kses.php
