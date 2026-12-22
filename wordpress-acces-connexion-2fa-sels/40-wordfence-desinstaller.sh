#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
P=edl-securite; W="docker exec -u www-data -e HOME=/tmp $P-wp wp"; U=http://localhost:8971
t(){ $W db query "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='wp' AND table_name REGEXP '^wp_wf'" --skip-column-names | tail -1; }
etat(){ echo "  [$1] accueil $(curl -s -o /dev/null -w '%{http_code}' $U/) ; tables wf* : $(t) ; options : $($W db query "SELECT COUNT(*) FROM wp_options WHERE option_name REGEXP 'wordfence|^wf|wfls'" --skip-column-names | tail -1) ; usermeta : $($W db query "SELECT COUNT(*) FROM wp_usermeta WHERE meta_key REGEXP 'wordfence|^wf|wfls'" --skip-column-names | tail -1) ; crons : $($W cron event list --field=hook 2>/dev/null | grep -ci wordfence) ; wflogs : $(docker exec $P-wp sh -c 'ls wp-content/wflogs 2>/dev/null | wc -l') ; wordfence-waf.php : $(docker exec $P-wp sh -c 'ls wordfence-waf.php 2>/dev/null || echo non') ; prepend : $(docker exec $P-wp sh -c 'cat .htaccess .user.ini 2>/dev/null | grep -c auto_prepend_file')"; }
$W plugin activate wordfence | tail -1; curl -s -o /dev/null $U/; curl -s -o /dev/null $U/wp-login.php; $W cron event run --due-now >/dev/null 2>&1
echo "-- protection étendue posée par l'extension elle-même"
$W eval 'require_once ABSPATH."wp-admin/includes/file.php"; require_once ABSPATH."wp-admin/includes/misc.php"; $h=new wfWAFAutoPrependHelper("apache-mod_php"); $f=wordfence::getWAFBootstrapPath(); WP_Filesystem(); global $wp_filesystem; $h->performInstallation($wp_filesystem); echo "ok\n";' 2>&1 | tail -3
docker exec $P-wp sh -c 'sed -n "/Wordfence WAF/,/END Wordfence WAF/p" .htaccess; cat wordfence-waf.php | head -20'
curl -s -o /dev/null $U/; etat "installé, protection étendue"
docker exec $P-wp sh -c 'rm -rf /tmp/sv; mkdir /tmp/sv; cp -a .htaccess wordfence-waf.php /tmp/sv/; cp -a wp-content/plugins/wordfence /tmp/sv/; cp -a wp-content/wflogs /tmp/sv/ 2>/dev/null'; $W db export /tmp/sv.sql >/dev/null
echo "-- A. dossier de l'extension supprimé à la main"; docker exec $P-wp rm -rf wp-content/plugins/wordfence; etat "dossier supprimé"
echo "-- B. puis wordfence-waf.php supprimé"; docker exec $P-wp rm wordfence-waf.php; etat "waf supprimé"; docker logs --tail 3 $P-wp 2>&1 | grep -i "fatal\|required" | cut -c1-260 | tail -2
echo "-- retour"; docker exec $P-wp sh -c 'cp -a /tmp/sv/wordfence-waf.php .; cp -a /tmp/sv/wordfence wp-content/plugins/; cp -a /tmp/sv/.htaccess .'; $W db import /tmp/sv.sql >/dev/null; etat "restauré"
echo "-- C. désactivation simple"; $W plugin deactivate wordfence | tail -1; etat "désactivé, réglage par défaut"
$W plugin activate wordfence | tail -1
echo "-- D. suppression des données demandée puis désactivation"; $W eval 'wfConfig::set("deleteTablesOnDeact",1); WordfenceLS\Controller_Settings::shared()->set("delete-deactivation",1); echo "réglé\n";'; $W plugin deactivate wordfence 2>&1 | tail -2; etat "désactivé avec suppression"
$W plugin delete wordfence | tail -1; etat "extension supprimée"
$W db query "SELECT option_name FROM wp_options WHERE option_name REGEXP 'wordfence|^wf|wfls'" --skip-column-names; $W db query "SELECT DISTINCT meta_key FROM wp_usermeta WHERE meta_key REGEXP 'wordfence|^wf|wfls'" --skip-column-names; $W db query "SELECT table_name FROM information_schema.tables WHERE table_schema='wp' AND table_name REGEXP '^wp_wf'" --skip-column-names; docker exec $P-wp ls -la wp-content/wflogs 2>&1 | head
