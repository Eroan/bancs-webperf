# Pour chaque extension : un extrait sain, puis un extrait dont le code plante dans un rappel d'action (front seulement,
# puis partout). Codes HTTP relevés, puis chaque moyen de coupure essayé sur un site planté.
WPV=7.2
wp() { php -d memory_limit=768M /usr/local/bin/wp --allow-root "$@"; }
sql() { mariadb -h"$DBH" -uroot -p"$DBP" --skip-ssl -N "$base" -e "$1"; }
i=0; until mariadb -h"$DBH" -uroot -p"$DBP" --skip-ssl -e 'select 1' >/dev/null 2>&1; do i=$((i+1)); [ "$i" -lt 60 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
mkdir -p /w && cd /w && wp core download --version=$WPV --quiet
page() { # libellé, chemin
  c=$(curl -s -L -o /tmp/p.html -w '%{http_code}' "http://127.0.0.1:8080$2"); m=non; grep -q 'TEMOIN-EXTRAIT' /tmp/p.html && m=oui; f=non; grep -qi '</html>' /tmp/p.html && f=oui; echo "| $ext | $1 | $c | $f | $m |"; }
for couple in insert-headers-and-footers:2.4.3 code-snippets:4.2.0 easy-code-manager:10.60; do
  ext=${couple%%:*}; ver=${couple#*:}; base=w_$(echo $ext | tr - _)
  rm -rf wp-config.php wp-content/plugins/* wp-content/mu-plugins wp-content/uploads wp-content/fluent-snippet-storage wp-content/code-snippets
  mariadb -h"$DBH" -uroot -p"$DBP" --skip-ssl -e "create database $base"
  wp config create --dbname=$base --dbuser=root --dbpass="$DBP" --dbhost="$DBH" --skip-check --quiet
  wp core install --url=http://127.0.0.1:8080 --title=Banc --admin_user=banc --admin_password="$DBP" --admin_email=banc@example.org --skip-email --quiet
  wp plugin install "$ext" --version=$ver --activate --quiet 2>&1 | tail -2
  PHP_CLI_SERVER_WORKERS=4 php -d memory_limit=768M /usr/local/bin/wp --allow-root server --host=127.0.0.1 --port=8080 >/tmp/serveur.log 2>&1 &
  i=0; until curl -s -o /dev/null http://127.0.0.1:8080/; do i=$((i+1)); [ $i -lt 30 ] || break; sleep 1; done
  echo "TÉMOIN $ext $(wp plugin get $ext --field=version) sous WordPress $(wp core version), PHP $(php -r 'echo PHP_VERSION;')"
  page "avant tout extrait" /
  wp --user=1 eval-file /b/extrait.php "$ext" sain 2>&1 | sed 's/^/# /'
  page "extrait sain actif" /
  echo "# relevé par WP-CLI :"; sh /b/releve.sh "$ext" 2>&1 | sed 's/^/#   /'
  wp --user=1 eval-file /b/extrait.php "$ext" front 2>&1 | sed 's/^/# /'
  page "extrait qui plante au rendu, 1re visite" /; page "extrait qui plante au rendu, 2e visite" /; page "extrait qui plante au rendu, 3e visite" /
  page "page de connexion pendant la panne" /wp-login.php
  wp --user=1 eval-file /b/extrait.php "$ext" etat 2>&1 | sed 's/^/# état : /'
  case $ext in
    insert-headers-and-footers) page "paramètre d'adresse, visiteur non connecté" '/?wpcode-safe-mode=1';;
    code-snippets) page "paramètre d'adresse, visiteur non connecté" '/?snippets-safe-mode=1'
      wp config set CODE_SNIPPETS_SAFE_MODE true --raw --quiet; sleep 3; page "constante CODE_SNIPPETS_SAFE_MODE" /; wp config delete CODE_SNIPPETS_SAFE_MODE --quiet; sleep 3; page "constante retirée" /;;
    easy-code-manager) wp config set FLUENT_SNIPPETS_SAFE_MODE true --raw --quiet; sleep 3; page "constante FLUENT_SNIPPETS_SAFE_MODE" /; wp config delete FLUENT_SNIPPETS_SAFE_MODE --quiet; sleep 3; page "constante retirée" /;;
  esac
  wp --skip-plugins --skip-themes plugin deactivate $ext 2>&1 | sed 's/^/# /'; page "extension désactivée" /
  if [ $ext = easy-code-manager ]; then
    wp plugin activate $ext --quiet; wp --user=1 eval-file /b/extrait.php "$ext" autonome 2>&1 | sed 's/^/# /'; ls wp-content/mu-plugins | sed 's/^/# mu-plugin : /'
    wp plugin deactivate $ext --quiet; page "mode autonome, extension désactivée" /; page "mode autonome, extension désactivée, 2e visite" /
  fi
  pkill -f 127.0.0.1:8080; pkill -f 'port=8080'; sleep 1
done
