#!/bin/sh
# Lancé dans le conteneur wordpress:cli. Deux passages sur un jeu identique : wp post revision prune, puis le SQL.
set -eu
i=0; until mariadb -h"$WORDPRESS_DB_HOST" -uroot -p"$WORDPRESS_DB_PASSWORD" --skip-ssl -e 'select 1' >/dev/null 2>&1; do
  i=$((i+1)); [ "$i" -lt 60 ] || { echo "ÉCHEC : base injoignable après 60 s"; exit 1; }; sleep 1; done
cd /var/www/html
mkdir -p wp-content/mu-plugins && cp /b/compteur-mu.php wp-content/mu-plugins/compteur-mu.php
installer() {
  wp db reset --yes >/dev/null
  wp core install --url=http://banc.test --title=banc --admin_user=banc --admin_password="$WORDPRESS_DB_PASSWORD" --admin_email=banc@exemple.com --skip-email >/dev/null
  wp eval-file /b/generer.php
}
echo "### 1. versions"
echo "TÉMOIN : WP-CLI $(wp cli version | sed 's/^WP-CLI //')"
installer
echo "TÉMOIN : WordPress $(wp core version) installé, préfixe $(wp db prefix)"
echo "### 2. passage WP-CLI"
wp eval-file /b/compter.php cli-avant
# Sans --yes et sans terminal : la commande pose sa question et s'arrête, rien n'est supprimé.
{ wp post revision prune --latest=5 < /dev/null 2>&1 || true; echo; } | sed 's/^/SANSYES /'
wp eval-file /b/compter.php cli-sans-yes
{ wp post revision prune --latest=5 --yes 2>&1; echo; } | sed 's/^/PRUNE /'
wp eval-file /b/compter.php cli-apres
echo "### 3. passage SQL"
installer
wp eval-file /b/compter.php sql-avant
wp db query < /b/suppression-revisions.sql
wp eval-file /b/compter.php sql-apres-revisions
wp db query < /b/suppression-metas.sql
wp eval-file /b/compter.php sql-apres-metas
echo "### 4. fin"
