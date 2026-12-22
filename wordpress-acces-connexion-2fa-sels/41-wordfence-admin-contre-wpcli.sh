#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
# Désactivation avec suppression : depuis l'administration (pare-feu étendu chargé) contre WP-CLI (non chargé) ; puis fichier wordfence-waf.php retiré alors que le bloc reste
P=edl-securite; W="docker exec -u www-data -e HOME=/tmp $P-wp wp"; U=http://localhost:8971; J=$(mktemp)
page(){ curl -s -o /tmp/edl-b -w '%{http_code}' $U/; echo " $(wc -c < /tmp/edl-b | tr -d ' ') octets, $(grep -c '</html>' /tmp/edl-b) </html>"; }
etat(){ echo "  [$1] accueil $(page) ; wordfence-waf.php $(docker exec $P-wp sh -c 'ls wordfence-waf.php 2>/dev/null || echo absent') ; bloc .htaccess $(docker exec $P-wp grep -c auto_prepend_file .htaccess) ; wflogs $(docker exec $P-wp sh -c 'ls wp-content/wflogs 2>/dev/null | wc -l') fichiers ; tables $($W db query "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='wp' AND table_name REGEXP '^wp_wf'" --skip-column-names | tail -1) ; options $($W db query "SELECT GROUP_CONCAT(option_name) FROM wp_options WHERE option_name REGEXP 'wordfence|^wf|wfls'" --skip-column-names | tail -1) ; crons $($W cron event list --field=hook 2>/dev/null | grep -i wordfence | tr '\n' ' ')"; }
poser(){ docker exec $P-wp sh -c 'rm -rf wp-content/wflogs wordfence-waf.php; sed -i "/# Wordfence WAF/,/# END Wordfence WAF/d" .htaccess'; $W plugin is-installed wordfence || $W plugin install wordfence --version=9.2.1 | tail -1; $W plugin activate wordfence | tail -1; curl -s -o /dev/null $U/
$W eval 'require_once ABSPATH."wp-admin/includes/file.php"; require_once ABSPATH."wp-admin/includes/misc.php"; $h=new wfWAFAutoPrependHelper("apache-mod_php"); WP_Filesystem(); global $wp_filesystem; $h->performInstallation($wp_filesystem);'; curl -s -o /dev/null $U/; $W eval 'wfConfig::set("deleteTablesOnDeact",1); WordfenceLS\Controller_Settings::shared()->set("delete-deactivation",1);'; }
echo "display_errors du serveur : $(docker exec $P-wp sh -c 'grep -h display_errors /usr/local/etc/php/conf.d/*.ini')"; docker exec $P-wp sh -c 'printf "display_errors = Off\n" > /usr/local/etc/php/conf.d/zz-banc.ini; apache2ctl graceful' 2>/dev/null; sleep 1
$W user update adm2 --user_pass=$MDP --skip-email >/dev/null 2>&1
echo "== 1. désactivation depuis l'administration"; poser; etat "avant"
rm -f $J; curl -s -o /dev/null -c $J $U/wp-login.php; curl -s -o /dev/null -b $J -c $J -d "log=adm2&pwd=$MDP&testcookie=1" $U/wp-login.php
L=$(curl -s -b $J "$U/wp-admin/plugins.php" | grep -oE 'plugins\.php\?action=deactivate[^"]*wordfence[^"]*' | head -1 | sed 's/&amp;/\&/g'); echo "  lien trouvé : $([ -n "$L" ] && echo oui || echo non) ; réponse $(curl -s -o /dev/null -b $J -w '%{http_code}' "$U/wp-admin/$L")"; etat "après"
echo "== 2. désactivation en WP-CLI"; poser; etat "avant"; $W plugin deactivate wordfence | tail -1; $W plugin delete wordfence | tail -1; etat "après"
echo "== 3. le fichier retiré, le bloc resté"; docker exec $P-wp rm -f wordfence-waf.php; etat "panne"; docker logs --since 5s $P-wp 2>&1 | grep -oE "PHP Fatal error.*" | cut -c1-200 | tail -1
docker exec $P-wp sh -c 'echo "<?php" > wordfence-waf.php'; etat "fichier vide recréé"
docker exec $P-wp sh -c 'sed -i "/# Wordfence WAF/,/# END Wordfence WAF/d" .htaccess; rm wordfence-waf.php'; etat "bloc puis fichier retirés"
$W option delete wf_plugin_act_error wfls_last_role_change wordfence_installed; $W cron event list --field=hook | grep -i wordfence; docker exec $P-wp rm -rf wp-content/wflogs; etat "restes retirés"
