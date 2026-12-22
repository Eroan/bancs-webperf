#!/bin/bash
# Essai du mu-plugin conditionnel : ressources de Contact Form 7, reCAPTCHA et Turnstile (clés factices) dans le HTML servi
cd "$(dirname "$0")/.."; P=edl-formulaires-multilingue-constructeurs${N:-}; O=http://127.0.0.1:${PORT:-8391}; w() { bash run.sh wp "$@" 2>/dev/null; }
w plugin install contact-form-7 --activate | tail -1; curl -s -o /dev/null $O/
w eval 'WPCF7::update_option("recaptcha",["cle-factice"=>"secret-factice"]);'
ID=$(w post list --post_type=wpcf7_contact_form --field=ID | head -1); C=$(w post list --post_type=page --name=contact --field=ID)
exec > >(tee brut/conditionnel.txt); releve() { for u in /contact/ /temoin/; do echo "$1 $u : $(curl -s $O$u | grep -oE 'contact-form-7/includes/[a-z/]*(index\.js|styles\.css)|recaptcha/api\.js|recaptcha/index\.js|turnstile/v0/api\.js' | sort | uniq -c | tr -s ' \n' ' ')"; done; }
w post update $C --post_content="[contact-form-7 id=\"$ID\"]" >/dev/null; releve "sans mu-plugin, reCAPTCHA"
docker cp conditionnel/exemple-cf7.php $P-web:/var/www/html/wp-content/mu-plugins/ ; releve "avec mu-plugin, code court"
w post update $C --post_content="<!-- wp:contact-form-7/contact-form-selector {\"id\":$ID} --><div class=\"wp-block-contact-form-7-contact-form-selector\">[contact-form-7 id=\"$ID\"]</div><!-- /wp:contact-form-7/contact-form-selector -->" >/dev/null; releve "avec mu-plugin, bloc"
w eval 'WPCF7::update_option("recaptcha",null); WPCF7::update_option("turnstile",["cle-factice"=>"secret-factice"]);'; releve "avec mu-plugin, Turnstile"
docker exec $P-web rm wp-content/mu-plugins/exemple-cf7.php; releve "sans mu-plugin, Turnstile"
echo "racine REST de l'extension, visiteur : $(curl -s -o /dev/null -w '%{http_code}' $O/wp-json/contact-form-7/v1)"
w plugin deactivate contact-form-7 >/dev/null; w plugin delete contact-form-7 >/dev/null; w option delete wpcf7 >/dev/null
