#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
# 2FA : ce que chaque extension fait du formulaire, de XML-RPC et de l'API REST ; imposer ; débloquer
W="docker exec -u www-data -e HOME=/tmp edl-securite-wp wp"; U=http://localhost:8971; J=$(mktemp)
for u in edit1 edit2; do $W user create $u $u@example.test --role=editor --user_pass=$MDP >/dev/null 2>&1; done
$W user create adm2 adm2@example.test --role=administrator --user_pass=$MDP >/dev/null 2>&1
$W user update adm2 --user_pass=$MDP --skip-email >/dev/null 2>&1
$W user application-password delete edit1 --all >/dev/null 2>&1; AP=$($W user application-password create edit1 banc --porcelain)
form(){ rm -f $J; curl -s -o /dev/null -c $J $U/wp-login.php; r=$(curl -s -b $J -c $J -d "log=$1&pwd=$2&wp-submit=1&testcookie=1" $U/wp-login.php -w '\nHTTP%{http_code}'); c=$(grep -c wordpress_logged_in $J); f=$(echo "$r" | grep -oiE 'name="(authcode|two-factor-email-code|wp-2fa-email-authcode|wfls-token|provider|two-factor-provider)"' | sort -u | tr '\n' ' '); e=$(echo "$r" | sed -n 's/.*id="login_error"[^>]*>//p' | sed 's/<[^>]*>//g' | head -1 | cut -c1-150); echo "  formulaire $1 : $(echo "$r" | tail -1) cookie_session=$c champ=[$f] erreur=[$e]"; }
xml(){ b="<?xml version='1.0'?><methodCall><methodName>wp.getUsersBlogs</methodName><params><param><value><string>$1</string></value></param><param><value><string>$2</string></value></param></params></methodCall>"; echo "  XML-RPC $1 ($3) : $(curl -s -H 'Content-Type: text/xml' --data "$b" $U/xmlrpc.php | grep -oE '<name>(blogid|faultString)</name>' | head -1)"; }
rest(){ echo "  REST $1 ($3) : $(curl -s -o /dev/null -w '%{http_code}' -u "$1:$2" "$U/?rest_route=/wp/v2/users/me")"; }
tour(){ form edit1 $MDP; xml edit1 $MDP "mot de passe"; xml edit1 "$AP" "mot de passe d'application"; rest edit1 "$AP" "mot de passe d'application"; }
echo "== témoin sans 2FA"; tour
echo "== Two Factor 0.17.0"; $W plugin activate two-factor | tail -1; $W two-factor list-providers
$W two-factor enable edit1 Two_Factor_Email; $W two-factor enable edit1 Two_Factor_Totp 2>&1 | head -3; $W two-factor status edit1; tour
$W two-factor backup-codes generate edit1 --count=2 2>&1 | sed -E 's/[0-9]{8}/########/g'
echo "-- imposer aux rôles par filtre"
docker exec -i edl-securite-wp sh -c 'mkdir -p wp-content/mu-plugins; cat > wp-content/mu-plugins/2fa-obligatoire.php' < mu-2fa-obligatoire.php
form adm2 $MDP; form edit2 $MDP; $W two-factor status adm2 | tail -4
docker exec edl-securite-wp rm wp-content/mu-plugins/2fa-obligatoire.php
echo "-- déblocage"; $W two-factor disable edit1 --yes; form edit1 $MDP; $W two-factor unlock edit1; $W plugin deactivate two-factor | tail -1
echo "== WP 2FA 4.4.0"; $W plugin activate wp-2fa | tail -1; echo "  lignes de wp plugin list : $($W plugin list | wc -l), code $? ; après effacement du marqueur : $($W option delete wp_2fa_redirect_on_activate >/dev/null; $W plugin list | wc -l)"
docker exec edl-securite-wp grep -c WP2FA_ENCRYPT_KEY wp-config.php; $W eval '$p=get_option("wp_2fa_policy"); echo json_encode(array_intersect_key((array)$p,array_flip(["enforcement-policy","grace-period","enforced_roles","enable_rest"]))),"\n";'
$W user meta update edit1 wp_2fa_enabled_methods email >/dev/null; $W user meta update edit1 wp_2fa_nominated_email_address edit1@example.test >/dev/null
$W user meta list edit1 --format=csv | grep wp_2fa; tour
echo "-- déblocage"; for k in $($W user meta list edit1 --fields=meta_key --format=csv | grep '^wp_2fa_' | sort -u); do $W user meta delete edit1 $k; done; form edit1 $MDP
echo "-- DISABLE_2FA_LOGIN"; $W user meta update edit1 wp_2fa_enabled_methods email >/dev/null; $W user meta update edit1 wp_2fa_nominated_email_address edit1@example.test >/dev/null; form edit1 $MDP; $W config set DISABLE_2FA_LOGIN true --raw >/dev/null; form edit1 $MDP; xml edit1 $MDP "mot de passe"; $W config delete DISABLE_2FA_LOGIN >/dev/null
$W plugin deactivate wp-2fa | tail -1
