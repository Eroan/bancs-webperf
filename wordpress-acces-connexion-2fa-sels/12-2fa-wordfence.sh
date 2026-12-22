#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
# 2FA de Wordfence : formulaire, XML-RPC, mots de passe d'application
P=edl-securite; W="docker exec -u www-data -e HOME=/tmp $P-wp wp"; U=http://localhost:8971; J=$(mktemp)
. ./fonctions-adm2.sh
$W plugin deactivate two-factor wp-2fa limit-login-attempts-reloaded >/dev/null 2>&1; $W plugin is-installed wordfence || $W plugin install wordfence --version=9.2.1 | tail -1; $W plugin activate wordfence | tail -1
$W user application-password delete adm2 --all >/dev/null 2>&1; $W eval 'wfConfig::set("loginSec_disableApplicationPasswords",0);'; AP=$($W user application-password create adm2 banc --porcelain)
echo "-- compte sans 2FA, réglage par défaut des mots de passe d'application"; $W eval 'wfConfig::set("loginSec_disableApplicationPasswords",1);'; tour
echo "-- mots de passe d'application autorisés"; $W eval 'wfConfig::set("loginSec_disableApplicationPasswords",0);'; tour
echo "-- installation neuve : 2FA globale $($W eval 'echo json_encode(WordfenceLS\Controller_Settings::shared()->is_2fa_enabled());')"; $W eval 'WordfenceLS\Controller_Settings::shared()->set("enable-2fa",true);'
echo "-- 2FA active sur le compte, mots de passe d'application autorisés"
$W eval '$u=get_user_by("login","adm2"); WordfenceLS\Controller_TOTP::shared()->activate_2fa($u,bin2hex(random_bytes(20)),[bin2hex(random_bytes(8))]); echo "active: ",json_encode(WordfenceLS\Controller_Users::shared()->has_2fa_active($u)),"\n";'
tour; r=$(curl -s -d "log=adm2&pwd=$MDP" $U/wp-login.php | sed 's/<[^>]*>/ /g' | grep -iE "2FA|code" | head -2 | cut -c1-200); echo "  message : $r"
echo "-- réglage remis par défaut"; $W eval 'wfConfig::set("loginSec_disableApplicationPasswords",1);'; rest adm2 "$AP" "mot de passe d'application"
echo "-- déblocage"; $W eval '$u=get_user_by("login","adm2"); WordfenceLS\Controller_Users::shared()->deactivate_2fa($u); echo "active: ",json_encode(WordfenceLS\Controller_Users::shared()->has_2fa_active($u)),"\n";'; form adm2 $MDP
$W plugin deactivate wordfence | tail -1
