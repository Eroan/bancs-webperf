#!/bin/bash
# Essais fonctionnels, sans mesure de temps : activation, sitemap, site déconseillé aux moteurs
. "$(dirname "$0")/base.sh"
set -o pipefail
c(){ docker exec ${P}web curl -s "$@"; }

# 0. Extension activée par WP-CLI, compte ni connecté ni ignoré ; puis constante RANK_MATH_REGISTRATION_SKIP
etat(){ echo "mentions de Rank Math dans le HTML : $(c http://localhost/hello-world/ | grep -ci 'rank-math\|rank math' || true)"
  c -o /dev/null -w '%{http_code} /sitemap_index.xml\n' http://localhost/sitemap_index.xml; c -o /dev/null -w '%{http_code} /wp-sitemap.xml\n' http://localhost/wp-sitemap.xml; }
{ echo '-- extension activée seulement'; etat
  wp config set RANK_MATH_REGISTRATION_SKIP true --raw >/dev/null
  wp eval '\RankMath\Installer::create_tables( get_option( "rank_math_modules" ) );'
  sleep 4  # opcache relit wp-config.php au bout de 2 s
  echo '-- constante posée, règles de réécriture non rafraîchies'; etat
  wp rewrite flush >/dev/null 2>&1
  echo '-- constante posée, puis wp rewrite flush'; etat; } | tee brut/activation.txt

# 3. Sitemap : cache, commande WP-CLI, ce qui le vide ou non ; site déconseillé aux moteurs
liste(){ s=$(c http://localhost/post-sitemap.xml); for a in "$@"; do printf '%s %s ; ' "$a" "$(echo "$s" | grep -c "/$a/" || true)"; done; echo; }
{
  c -o /dev/null -w '%{http_code} -> %{redirect_url} /sitemap.xml\n' http://localhost/sitemap.xml
  c -o /dev/null -w '%{http_code} -> %{redirect_url} /wp-sitemap.xml\n' http://localhost/wp-sitemap.xml
  echo '$ wp rankmath sitemap generate'; wp rankmath sitemap generate
  echo "fichiers en cache : $(docker exec ${P}web ls /var/www/html/wp-content/uploads/rank-math | wc -l | tr -d ' ')"
  echo "-- présence dans post-sitemap.xml (1 = présent) ; témoin : $(liste hello-world)"
  sql "INSERT INTO wp_posts (post_author,post_date,post_date_gmt,post_content,post_title,post_excerpt,post_status,post_name,to_ping,pinged,post_modified,post_modified_gmt,post_content_filtered,post_type) VALUES (1,NOW(),NOW(),'x','En SQL','','publish','par-sql','','',NOW(),NOW(),'','post')"
  echo "après écriture SQL : $(liste par-sql)"
  wp post create --post_title='CLI' --post_name=par-cli --post_status=publish --porcelain >/dev/null
  echo "après wp post create : $(liste par-sql par-cli)"
  wp config set WP_ENVIRONMENT_TYPE local >/dev/null; sleep 4
  M=$(wp user application-password create banc banc --porcelain)
  echo "création par l'API REST : HTTP $(c -o /dev/null -w '%{http_code}' -u "banc:$M" -H 'Content-Type: application/json' -d '{"title":"REST","slug":"par-rest","status":"publish","content":"x"}' http://localhost/wp-json/wp/v2/posts)"
  echo "après l'API REST : $(liste par-sql par-cli par-rest)"
  wp --exec='define( "WP_ADMIN", true );' post create --post_title='Admin' --post_name=par-cli-admin --post_status=publish --porcelain >/dev/null
  echo "après wp post create avec WP_ADMIN (is_admin() vrai) : $(liste par-sql par-cli par-rest par-cli-admin)"
  wp post create --post_title='CLI 2' --post_name=par-cli-2 --post_status=publish --porcelain >/dev/null
  echo "après un second wp post create : $(liste par-cli-admin par-cli-2)"
  wp rankmath sitemap generate >/dev/null
  echo "après wp rankmath sitemap generate : $(liste par-cli-admin par-cli-2)"
  echo '-- blog_public = 0'; wp option update blog_public 0 >/dev/null
  c http://localhost/ | grep -io '<meta name="robots"[^>]*>' || true
  c http://localhost/robots.txt; c -o /dev/null -w '%{http_code} /sitemap_index.xml\n' http://localhost/sitemap_index.xml
} 2>&1 | tee brut/sitemap.txt
grep -q 'sitemap generate : par-cli-admin 1 ; par-cli-2 1' brut/sitemap.txt || { echo 'témoin en échec : sitemap régénéré sans les articles'; exit 1; }
python3 synthese.py
