#!/bin/bash
# Série du banc client-hints-preferences : 5 passages, profil neuf à chaque passage. Prérequis : vendor/recuperer-chrome.sh.
set -euo pipefail
cd "$(dirname "$0")"
C=vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell
[ -x "$C" ] || vendor/recuperer-chrome.sh
garde_repos() {  # 0 au repos, 1 refus après attente, 2 instrument muet
  local essai=0 rc; set +e
  while :; do
    top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {if (NR < 4) {print "GARDE : moins de 4 relevés"; exit 2}; m = (v[2]+v[3])/2; printf "inactivité médiane %.1f %%\n", m; exit (m < 85)}'
    rc=$?; [ "$rc" -ne 1 ] && { set -e; return "$rc"; }
    essai=$((essai+1)); [ "$essai" -lt 10 ] || { echo "GARDE : machine chargée après $essai relevés, série refusée"; set -e; return 1; }
    sleep 30
  done
}
garde_repos
H=$(date -u +%Y-%m-%dT%H-%M); J="brut/serie-$H.jsonl"; : > "$J"
T=$(mktemp -d)
python3 -u serveur.py "$J" > "$T/serveur.log" 2>&1 &
sleep 1; P=$(grep -oE 'port [0-9]+' "$T/serveur.log" | head -1 | cut -d' ' -f2)
[ "$(curl -s "http://127.0.0.1:$P/__banc")" = "client-hints-preferences" ] || { echo "BANC ABSENT"; exit 1; }
{ echo "{\"navigateur\": \"$("$C" --version | tr -d '\n')\", \"date\": \"$(date -u +%FT%TZ)\"}"; } > "brut/serie-$H.machine.json"
for n in 1 2 3 4 5; do
  echo "{\"passage\": $n}" >> "$J"
  U=$(mktemp -d)
  "$C" --headless --user-data-dir="$U" --dump-dom "http://localhost:$P/passage-$n" > /dev/null 2>&1
  rm -rf "$U"
done
lsof -tiTCP:"$P" -sTCP:LISTEN | xargs kill
rm -rf "$T"
python3 synthese.py "$J"
