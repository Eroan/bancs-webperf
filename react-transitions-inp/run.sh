#!/usr/bin/env bash
# Relance complète du banc, À FROID, Chrome sans fenêtre : construction, garde de repos, calibrage, séries, synthèse.
# Usage : bash run.sh [passages production=20] [passages profilage=10] [passages chargement=10]
#   FORCE=1       ignore les gardes (mise au point seulement : chiffres non publiables)
#   IDLE_MIN=85   inactivité médiane du processeur (%, quatre relevés de top, premier jeté) sous laquelle on refuse
#   TEMOIN_MAX    borne haute du traitement d'une frappe du témoin (ms), défaut de synthese.py : 150
set -euo pipefail
cd "$(dirname "$0")"
PROD=${1:-20}; PROF=${2:-10}; CHARG=${3:-10}
OUT="brut/serie-$(date +%Y-%m-%dT%H-%M)"
mkdir -p "$OUT"

garde_repos() {  # avant CHAQUE série, après toute étape lourde ; 0 au repos, 1 refus après attente, 2 instrument muet
  local essai=0 rc
  while :; do
    top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk -v s="${IDLE_MIN:-85}" '{v[NR]=$1} END {if (NR < 4) {print "GARDE : moins de 4 relevés"; exit 2}; m = (v[2]+v[3])/2; printf "inactivité médiane %.1f %%\n", m; exit (m < s)}'
    rc=$?; [ "$rc" -ne 1 ] && return "$rc"
    essai=$((essai+1)); [ "$essai" -lt 10 ] || { echo "GARDE : machine chargée après $essai relevés, série refusée"; return 1; }
    sleep 30
  done
}
etape() {  # $1 libellé : garde de repos consignée dans machine.txt, refus sauf FORCE=1
  echo "# $1 : $(date '+%F %T')" >> "$OUT/machine.txt"
  if ! garde_repos >> "$OUT/machine.txt" 2>&1; then
    tail -1 "$OUT/machine.txt"
    [ "${FORCE:-0}" = 1 ] || { echo "MACHINE CHARGÉE avant « $1 » : relancer à froid."; exit 2; }
  fi
  tail -1 "$OUT/machine.txt"
}

{ sw_vers; sysctl -n machdep.cpu.brand_string hw.ncpu hw.memsize; "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --version; node -v; node -p "'react ' + require('./node_modules/react/package.json').version + ', react-dom ' + require('./node_modules/react-dom/package.json').version + ', scheduler ' + require('./node_modules/scheduler/package.json').version + ', vite ' + require('./node_modules/vite/package.json').version"; } > "$OUT/versions.txt" 2>&1
if pgrep -f -- 'Contents/MacOS/Google Chrome.*--headless' > /dev/null && [ "${FORCE:-0}" != 1 ]; then echo "UN NAVIGATEUR SANS FENÊTRE TOURNE DÉJÀ (autre banc ?) : série refusée."; exit 2; fi

node construire.mjs | tee "$OUT/construction.txt"
(cd dist && shasum -a 256 */app.js) > "$OUT/SHA256SUMS-dist"

etape "calibrage"
SORTIE="$OUT" CIBLES="460" node calibrage.mjs > "$OUT/calibrage.txt"
T=$(awk '/^TAUX 460 /{print $3}' "$OUT/calibrage.txt")
[ -n "$T" ] || { echo "CALIBRAGE MUET"; exit 2; }
echo "taux retenu : ×$T" | tee -a "$OUT/calibrage.txt"

etape "série production ×$T"
node banc.mjs serie prod "$T" "$PROD" "$OUT/prod.json" > "$OUT/serie-prod.txt"
etape "série profilage ×$T"
node banc.mjs serie profiling "$T" "$PROF" "$OUT/profiling.json" > "$OUT/serie-profiling.txt"
etape "traces ×$T"
node banc.mjs traces "$T" 3 "$OUT/traces" > "$OUT/traces.txt"
etape "chargement ×$T"
node banc.mjs chargement "$T" "$CHARG" "$OUT/chargement.json" > "$OUT/chargement.txt"
etape "chargement tracé ×$T"
TRACE_CHARGEMENT=3 node banc.mjs chargement "$T" 3 "$OUT/chargement-traces.json" > "$OUT/chargement-traces.txt"
echo "# fin : $(date '+%F %T')" >> "$OUT/machine.txt"

set +e
python3 synthese.py "$OUT" > "$OUT/RESULTATS.md"
rc=$?
echo "Résultats : $OUT/RESULTATS.md (synthèse : sortie $rc)"
exit $rc
