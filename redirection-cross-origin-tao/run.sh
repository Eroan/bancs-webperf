#!/bin/bash
# Série du banc redirection-cross-origin-tao : 10 passages × 9 cas, ordre inversé un passage sur deux, profil neuf par cas.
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
T=$(mktemp -d)
python3 -u serveur.py > "$T/serveur.log" 2>&1 &
sleep 1; read -r PA PB < <(grep -oE 'ports [0-9]+ [0-9]+' "$T/serveur.log" | head -1 | cut -d' ' -f2-)
for p in "$PA" "$PB"; do [ "$(curl -s "http://127.0.0.1:$p/__banc")" = "redirection-cross-origin-tao" ] || { echo "BANC ABSENT ($p)"; exit 1; }; done
python3 cas.py "$PA" "$PB" > "$T/cas.tsv"
garde_repos | tee "$T/garde.txt"
H=$(date -u +%Y-%m-%dT%H-%M); J="brut/serie-$H.jsonl"; : > "$J"
echo "{\"navigateur\": \"$("$C" --version | tr -d '\n')\", \"date\": \"$(date -u +%FT%TZ)\", \"garde\": \"$(tr -d '\n' < "$T/garde.txt")\", \"passages\": 10}" > "brut/serie-$H.machine.json"
for n in 01 02 03 04 05 06 07 08 09 10; do
  if [ $((10#$n % 2)) -eq 1 ]; then ordre=$(cat "$T/cas.tsv"); else ordre=$(tail -r "$T/cas.tsv"); fi
  while IFS=$'\t' read -r nom url; do
    U=$(mktemp -d)
    corps=$("$C" --headless --user-data-dir="$U" --virtual-time-budget=5000 --dump-dom "$url" 2>/dev/null | grep -o '{.*}' || true)
    rm -rf "$U"
    printf '{"passage": %d, "cas": "%s", "corps": %s}\n' "$((10#$n))" "$nom" "${corps:-null}" >> "$J"
  done <<< "$ordre"
done
lsof -tiTCP:"$PA" -sTCP:LISTEN | xargs kill
rm -rf "$T"
python3 synthese.py "$J"
