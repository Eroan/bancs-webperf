#!/bin/bash
# Usage : bash run.sh <dossier des zips>. Conteneurs, réseau et volumes du banc supprimés à la fin.
set -eu
cd "$(dirname "$0")"; P=edl-generatepress-gutenberg; PORT=8795; Z=$(cd "$1" && pwd); U=http://127.0.0.1:$PORT
S=brut/serie-$(date +%Y-%m-%dT%H-%M); mkdir -p "$S"; J="$S/journal.txt"; PASSE=$(openssl rand -hex 12)
fin() { docker rm -f $P-wp $P-db >/dev/null 2>&1 || true; docker volume rm $P-www >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; }
trap fin EXIT; fin
docker network create $P-net >/dev/null; docker volume create $P-www >/dev/null
docker run -d --name $P-db --network $P-net -e MARIADB_DATABASE=wp -e MARIADB_USER=wp -e MARIADB_PASSWORD=wp -e MARIADB_RANDOM_ROOT_PASSWORD=1 mariadb:11.4 >/dev/null
E="-e WORDPRESS_DB_HOST=$P-db -e WORDPRESS_DB_USER=wp -e WORDPRESS_DB_PASSWORD=wp -e WORDPRESS_DB_NAME=wp"
docker run -d --name $P-wp --network $P-net -p 127.0.0.1:$PORT:80 -v $P-www:/var/www/html $E wordpress:7.2-php8.4-apache >/dev/null
docker run -d --name $P-cli --rm --user 33:33 --network $P-net -v $P-www:/var/www/html -v "$Z":/zips:ro -v "$PWD":/banc:ro -e HOME=/tmp $E --entrypoint sleep wordpress:cli-php8.4 3000 >/dev/null
trap 'docker rm -f $P-cli >/dev/null 2>&1 || true; fin' EXIT
wp() { docker exec -i $P-cli php -d memory_limit=512M /usr/local/bin/wp "$@"; }
lit() { curl -sL "$U/?pagename=$1"; }
note() { echo "$@" | tee -a "$J"; }
a() { if grep -q -- "$2" <<<"$1"; then echo oui; else echo non; fi; }
vals() { for v in abcdef 123456 31px 11px 33px 21px 0a0b0c 0d0e0f fafbfc; do grep -q "$v" "$1" && printf '%s ' $v; done; echo; }
until docker exec $P-db healthcheck.sh --connect --innodb_initialized >/dev/null 2>&1; do sleep 1; done
until docker exec $P-wp test -f /var/www/html/wp-config.php; do sleep 1; done; sleep 2
wp core install --url=$U --title=Banc --admin_user=banc --admin_password="$PASSE" --admin_email=banc@example.com --skip-email >/dev/null
wp plugin delete --all >/dev/null
wp theme install "/zips/$(basename "$Z"/generatepress.*.zip)" >/dev/null
for z in secure-custom-fields generateblocks; do wp plugin install "/zips/$(basename "$Z"/$z.*.zip)" --activate >/dev/null; done
docker exec -i $P-cli cp -r /banc/blocs-banc /var/www/html/wp-content/plugins/; wp plugin activate blocs-banc >/dev/null
(cd "$Z" && shasum -a 256 generatepress.*.zip secure-custom-fields.*.zip generateblocks.*.zip) > vendor/SHA256SUMS-zips
note "WordPress $(wp core version)"; wp plugin list --fields=name,version,status --format=csv | tee -a "$J"
wp eval-file /banc/scenes/contenus.php | tee -a "$J"
for T in generatepress twentytwentyfive; do
  wp theme activate $T >/dev/null
  for p in avec-blocs sans-bloc; do h=$(lit $p); note "BLOCS|$T|$p|rendu dynamique $(a "$h" 'DYNAMIQUE un'), php-seul $(a "$h" 'PHPSEUL deux'), acf $(a "$h" 'CARTE trois')|style $(a "$h" 'rgb(1 2 3)\|dynamique/style.css'), viewStyle $(a "$h" 'rgb(3 2 1)\|dynamique/view.css'), viewScript $(a "$h" 'dynamique/view.js'), style acf $(a "$h" 'rgb(4 5 6)\|carte/carte.css')"; done
done
note "EDITEUR|gb_use_v1_blocks absente|$(node editeur.mjs $U "$PASSE")"
wp theme activate generatepress >/dev/null
note "V1|option gb_use_v1_blocks : $(wp option get gb_use_v1_blocks 2>/dev/null || echo absente)"
h=$(lit blocs-v1); note "V1|rendu $(a "$h" TITREV1), conteneur $(a "$h" 'gb-container-aaaa1111'), CSS du conteneur $(a "$h" 'abcdef'), CSS du titre $(a "$h" '123456')"
wp option update gb_use_v1_blocks 1 >/dev/null; note "EDITEUR|gb_use_v1_blocks = 1|$(node editeur.mjs $U "$PASSE")"
wp transient delete --all >/dev/null
compte() { docker exec -i $P-cli sh -s <<'Q'
wp() { php -d memory_limit=512M /usr/local/bin/wp "$@"; }
wp db query "SELECT post_type, post_status, COUNT(*) FROM $(wp db prefix)posts WHERE post_type <> 'revision' AND post_content REGEXP 'wp:generateblocks/(container|grid|headline|button|button-container|image|query-loop) ' GROUP BY 1, 2" --skip-column-names --skip-ssl 2>&1 | tr '\t\n' ' ;'
Q
}
note "CONVERSION|contenus portant un bloc 1.x avant : $(compte)"
for c in blocs-v1 blocs-v1-grille; do V=$(wp post list --post_type=page --name=$c --field=ID); lit $c > "$S/$c-avant.html"; note "CONVERSION|$c|$(node conversion.mjs $U "$PASSE" "$V")"
wp post get "$V" --field=post_content > "$S/$c-converti.txt"; lit $c > "$S/$c-apres.html"
note "CONVERSION|$c|valeurs présentes avant : $(vals "$S/$c-avant.html") ; après : $(vals "$S/$c-apres.html")"; done
note "CONVERSION|géométrie à 1280, 900 et 375 px, avant puis après : $(node largeurs.mjs "$PWD/$S/blocs-v1-grille-avant.html" "$PWD/$S/blocs-v1-grille-apres.html")"
note "CONVERSION|contenus portant un bloc 1.x après : $(compte)"
wp plugin deactivate secure-custom-fields >/dev/null; h=$(lit avec-blocs); note "DESACTIVATION|Secure Custom Fields|dynamique $(a "$h" 'DYNAMIQUE un'), acf $(a "$h" 'CARTE'), donnée visible $(a "$h" trois), témoin $(a "$h" Témoin)"
wp plugin deactivate blocs-banc >/dev/null; h=$(lit avec-blocs); note "DESACTIVATION|blocs-banc|dynamique $(a "$h" 'DYNAMIQUE'), php-seul $(a "$h" PHPSEUL), témoin $(a "$h" Témoin)"
wp plugin deactivate generateblocks >/dev/null; h=$(lit blocs-v1); note "DESACTIVATION|GenerateBlocks|titre v1 $(a "$h" TITREV1), conteneur v1 $(a "$h" 'gb-container-aaaa1111')"
wp theme activate twentytwentyfive >/dev/null
e() { note "GABARIT|$1|$(wp eval-file /banc/scenes/etat.php)|GABARITBASE $(a "$(lit sans-bloc)" GABARITBASE), GABARITFICHIER $(a "$(lit sans-bloc)" GABARITFICHIER)"; }
F=/var/www/html/wp-content/themes/twentytwentyfive/templates/page.html
e "installation neuve"; note "GABARIT|$(wp eval-file /banc/scenes/gabarit-modifie.php)"; e "modifié par l'API"
docker exec -i $P-cli sh -c "printf '\n<!-- wp:paragraph --><p>GABARITFICHIER</p><!-- /wp:paragraph -->' >> $F"; e "fichier du thème modifié ensuite"
wp theme activate generatepress >/dev/null; e "thème GeneratePress actif"; wp theme activate twentytwentyfive >/dev/null; e "retour à Twenty Twenty-Five"
note "GABARIT|$(wp eval-file /banc/scenes/gabarit-rendu.php | tr '\n' ' ')"; e "après suppression"
note "GABARIT|$(wp eval-file /banc/scenes/gabarit-sans-terme.php | tr '\n' ' ')"
note "STYLES|avant : fedcba $(a "$(lit sans-bloc)" fedcba)"; note "STYLES|$(wp eval-file /banc/scenes/styles.php)"; note "STYLES|après : fedcba $(a "$(lit sans-bloc)" fedcba)"
ID=$(wp post list --post_type=wp_global_styles --name=wp-global-styles-twentytwentyfive --field=ID); note "STYLES|wp post list : $(wp post list --post_type=wp_global_styles --fields=post_name,post_status --format=csv | tr '\n' ' ')"
wp post delete "$ID" --force >/dev/null; note "STYLES|publication supprimée : fedcba $(a "$(lit sans-bloc)" fedcba)"
wp eval-file /banc/scenes/gabarit-modifie.php >/dev/null
{ echo '$ wp_is_block_theme'; wp eval 'var_dump( wp_is_block_theme() );'
echo '$ liste'; wp post list --post_type=wp_template,wp_template_part,wp_global_styles --fields=ID,post_type,post_name
echo '$ gabarits'; wp eval 'foreach ( get_block_templates() as $t ) { echo $t->source, " ", $t->id, " ", $t->has_theme_file ? "fichier" : "base seule", PHP_EOL; }'
echo '$ export'; wp eval '$f = wp_generate_block_templates_export_file(); is_wp_error( $f ) ? print $f->get_error_message() : copy( $f, "/tmp/theme-export.zip" );'; docker exec $P-cli ls -l /tmp/theme-export.zip | awk '{print ($5>0)?"archive créée":"vide"}'
echo '$ décompte'; wp eval '$n = array(); foreach ( get_posts( array( "post_type" => "any", "post_status" => "any", "numberposts" => -1 ) ) as $p ) { preg_match_all( "/<!-- wp:([a-z0-9-]+\/[a-z0-9-]+)/", $p->post_content, $m ); foreach ( $m[1] as $b ) { $n[ $b ] = ( $n[ $b ] ?? 0 ) + 1; } } arsort( $n ); print_r( $n );'; } > "$S/commandes-publiees.txt" 2>&1
note "EXPORT|$(wp eval '$f = wp_generate_block_templates_export_file(); if (is_wp_error($f)) { echo $f->get_error_message(); } else { $z = new ZipArchive; $z->open($f); echo $z->numFiles, " fichiers, theme.json ", $z->locateName("theme.json") !== false ? "oui" : "non", ", templates/page.html ", $z->locateName("templates/page.html") !== false ? "oui" : "non"; }' 2>&1 | tail -1)"
sed -i '' "s/:$PORT/:<port>/g" "$J"; python3 synthese.py > RESULTATS.md
