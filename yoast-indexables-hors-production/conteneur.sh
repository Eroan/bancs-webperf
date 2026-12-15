#!/bin/sh
# Exécuté dans wordpress:cli (dossier /b monté). $1 = variante (cible | reindex).
set -eu
V="$1"; cd /var/www/html
wp() { php -d memory_limit=512M /usr/local/bin/wp "$@"; }  # 128 Mo par défaut : wp core download échoue
i=0; until mariadb -hyoastidx-db -uroot -pbanc --skip-ssl -e 'select 1' >/dev/null 2>&1; do
  i=$((i+1)); [ "$i" -lt 60 ] || { echo "ÉCHEC : base injoignable après 60 s"; exit 1; }; sleep 1; done
wp core download --quiet
wp config create --dbname=banc --dbuser=root --dbpass=banc --dbhost=yoastidx-db --skip-check --quiet
wp db create --quiet
wp config set WP_ENVIRONMENT_TYPE production --type=constant --quiet
wp core install --url=http://banc.exemple.test --title=Banc --admin_user=banc --admin_email=banc@exemple.test --skip-email --quiet
wp rewrite structure '/%postname%/' --quiet
mkdir -p wp-content/mu-plugins && cp /b/banc-type.php wp-content/mu-plugins/
wp plugin install wordpress-seo --version=29.1 --activate --quiet
echo "TÉMOIN : WordPress $(wp core version), Yoast $(wp plugin get wordpress-seo --field=version), $(wp eval 'echo $GLOBALS["wpdb"]->get_var("select version()");')"
# Phase A (production)
R=$(wp term create category 'Ancienne rubrique' --slug=ancienne-rubrique --porcelain)
P1=$(wp post create --post_title='Article publié' --post_status=publish --post_category="$R" --porcelain)
P2=$(wp post create --post_title='Article programmé' --post_status=future --post_date="$(date -d "@$(( $(date +%s) + 2592000 ))" '+%Y-%m-%d %H:%M:%S')" --post_category="$R" --porcelain)
L=$(wp post create --post_type=banc_logement --post_title='Logement' --post_status=publish --porcelain)
wp rewrite flush --quiet
wp eval "update_option('banc_ids', ['publie'=>$P1,'programme'=>$P2,'rubrique'=>$R,'logement'=>$L]);"
wp yoast index 2>&1 | tail -1
wp eval-file /b/releve.php A
# Phase B (staging)
wp config set WP_ENVIRONMENT_TYPE staging --type=constant --quiet
wp yoast index 2>&1 | tail -1 | sed 's/^/INDEX EN STAGING : /' || true
wp eval "wp_publish_post($P2);"   # publication d'un article programmé, comme le fait WP-Cron à l'échéance
wp term update category "$R" --slug=nouvelle-rubrique --name='Nouvelle rubrique' --quiet
wp option update banc_slug_type nouveau-type --quiet
wp rewrite flush --quiet
wp eval-file /b/releve.php B
# Phase C (production)
wp config set WP_ENVIRONMENT_TYPE production --type=constant --quiet
wp eval-file /b/releve.php C-sans-geste
wp yoast index 2>&1 | tail -1
wp eval-file /b/releve.php C-apres-index
# Phase D
if [ "$V" = cible ]; then wp eval-file /b/repare.php; else wp yoast index --reindex --skip-confirmation 2>&1 | tail -1; fi
wp eval-file /b/releve.php "D-$V"
echo "FIN : variante $V"
