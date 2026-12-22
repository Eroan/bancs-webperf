#!/bin/bash
# Dans le conteneur web : sauvegarde complète par les appels AJAX de l'interface (compte jetable banc/banc).
set -u
H=http://archwp-web; J=/tmp/cookies
curl -s -c $J -o /dev/null "$H/wp-login.php"
curl -s -b $J -c $J -o /dev/null -d 'log=banc&pwd=banc&testcookie=1&wp-submit=1' "$H/wp-login.php"
P=$(curl -s -b $J "$H/wp-admin/admin.php?page=wpstg_backup")
T=$(printf '%s' "$P" | grep -oE '"?accessToken"?:"[^"]+"' | head -1 | sed 's/.*:"//; s/"$//'); N=$(printf '%s' "$P" | grep -oE '"?nonce"?:"[^"]+"' | head -1 | sed 's/.*:"//; s/"$//')
echo "connexion : page $(printf '%s' "$P" | wc -c) octets, accès ${#T}, nonce ${#N}"
D=(); for k in Plugins MuPlugins Themes Uploads OtherWpContentFiles OtherWpRootFiles Database; do D+=(-d "wpstgBackupData[isExporting$k]=true"); done
curl -s -b $J -d action=wpstg--backups--prepare-backup --data-urlencode "accessToken=$T" --data-urlencode "nonce=$N" "${D[@]}" -d 'wpstgBackupData[name]=banc' -d 'wpstgBackupData[storages][]=localStorage' "$H/wp-admin/admin-ajax.php" | cut -c1-200; echo
for i in $(seq 1 80); do
  R=$(curl -s -b $J -d action=wpstg--backups--create --data-urlencode "accessToken=$T" --data-urlencode "nonce=$N" -d reset=false "$H/wp-admin/admin-ajax.php")
  L=$(printf '%s' "$R" | php -r '$d=json_decode(stream_get_contents(STDIN),true); echo is_array($d)?json_encode(array_intersect_key($d,array_flip(["isRunning","status","percentage","statusTitle","success","data"])),JSON_UNESCAPED_UNICODE):"ILLISIBLE";')
  [ "$L" = "${P0:-}" ] || echo "$i $L" | cut -c1-240; P0=$L
  case "$L" in *'"isRunning":true'*) ;; *) break;; esac
done
ls -l /var/www/html/wp-content/uploads/wp-staging/backups/*.wpstg && echo FIN
