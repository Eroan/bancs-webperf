#!/usr/bin/env bash
# Relance UNE série dans un dossier de série existant, avec la garde de repos de run.sh, puis la synthèse.
# Usage : bash relancer-serie.sh <dossier de série> <prod|profiling> <passages>
# Le fichier précédent de la série est gardé sous <build>-<horodatage de son remplacement>.json, jamais écrasé.
set -euo pipefail
cd "$(dirname "$0")"
OUT=$1; BUILD=$2; PASSAGES=$3
[ -d "$OUT" ] || { echo "DOSSIER ABSENT : $OUT"; exit 2; }
T=$(awk '/^TAUX 460 /{print $3}' "$OUT/calibrage.txt")
[ -n "$T" ] || { echo "TAUX ABSENT de $OUT/calibrage.txt"; exit 2; }
garde_repos() {
  local essai=0 rc
  while :; do
    top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk -v s="${IDLE_MIN:-85}" '{v[NR]=$1} END {if (NR < 4) {print "GARDE : moins de 4 relevés"; exit 2}; m = (v[2]+v[3])/2; printf "inactivité médiane %.1f %%\n", m; exit (m < s)}'
    rc=$?; [ "$rc" -ne 1 ] && return "$rc"
    essai=$((essai+1)); [ "$essai" -lt 10 ] || { echo "GARDE : machine chargée après $essai relevés, série refusée"; return 1; }
    sleep 30
  done
}
if pgrep -f -- 'Contents/MacOS/Google Chrome.*--headless' > /dev/null; then echo "UN NAVIGATEUR SANS FENÊTRE TOURNE DÉJÀ : série refusée."; exit 2; fi
echo "# relance série $BUILD ×$T : $(date '+%F %T')" >> "$OUT/machine.txt"
if ! garde_repos >> "$OUT/machine.txt" 2>&1; then tail -1 "$OUT/machine.txt"; echo "MACHINE CHARGÉE : relancer à froid."; exit 2; fi
tail -1 "$OUT/machine.txt"
[ -f "$OUT/$BUILD.json" ] && mv "$OUT/$BUILD.json" "$OUT/$BUILD-remplace-$(date +%Y-%m-%dT%H-%M).json"
[ -f "$OUT/serie-$BUILD.txt" ] && mv "$OUT/serie-$BUILD.txt" "$OUT/serie-$BUILD-remplace-$(date +%Y-%m-%dT%H-%M).txt"
node banc.mjs serie "$BUILD" "$T" "$PASSAGES" "$OUT/$BUILD.json" > "$OUT/serie-$BUILD.txt"
echo "# fin de la relance : $(date '+%F %T')" >> "$OUT/machine.txt"
set +e
python3 synthese.py "$OUT" > "$OUT/RESULTATS.md"
rc=$?
echo "Résultats : $OUT/RESULTATS.md (synthèse : sortie $rc)"
exit $rc
