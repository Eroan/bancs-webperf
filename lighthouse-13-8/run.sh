#!/usr/bin/env bash
# Série complète. Usage : bash run.sh [séries…] (défaut : audits fin lantern duree)
set -euo pipefail
cd "$(dirname "$0")"
export CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OUT="brut/serie-$(date +%Y-%m-%dT%H-%M)"; mkdir -p "$OUT"; export SORTIE="$OUT"
inactif() { top -l 2 -n 0 -s 2 | awk '/CPU usage/ {v=$7} END {print v+0}'; }
I=$(inactif); awk -v i="$I" 'BEGIN { exit !(i >= 85) }' || { echo "REFUS : processeur inactif à $I %, 85 % requis"; exit 3; }
{ sw_vers; sysctl -n machdep.cpu.brand_string; "$CHROME_PATH" --version; node -v; echo "départ $(date '+%F %T') ; processeur inactif : $I %"; } > "$OUT/machine.txt"
SERIES=${*:-audits fin lantern duree}
for S in $SERIES; do
  echo "série $S : début $(date '+%T') ; processeur inactif : $(inactif) %" >> "$OUT/machine.txt"
  if [ "$S" = audits ]; then node audits.mjs; else SERIE=$S node banc.mjs; fi
done
echo "fin $(date '+%F %T') ; processeur inactif : $(inactif) %" >> "$OUT/machine.txt"
echo "données brutes dans $OUT ; synthèse : python3 synthese.py $OUT > RESULTATS.md"
