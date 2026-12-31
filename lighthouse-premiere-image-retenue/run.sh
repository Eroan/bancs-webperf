#!/bin/bash
# Usage : bash run.sh. Chrome for Testing attendus dans ~/.cache/bancs-chrome :
#   npx @puppeteer/browsers install chrome@157.0.8103.78 --path ~/.cache/bancs-chrome   (puis 158.0.8127.107 et 159.0.8154.112)
set -euo pipefail
cd "$(dirname "$0")"
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours, ou arrêté de force : vérifier, puis rmdir $PWD/.verrou"; exit 1; }
trap 'rmdir .verrou' EXIT
garde_repos() {
  local essai=0 rc
  while :; do
    rc=0; top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {if (NR < 4) {print "GARDE : moins de 4 relevés"; exit 2}; m = (v[2]+v[3])/2; printf "inactivité médiane %.1f %%\n", m; exit (m < 85)}' || rc=$?
    [ "$rc" -ne 1 ] && return "$rc"
    essai=$((essai+1)); [ "$essai" -lt 10 ] || { echo "GARDE : machine chargée après $essai relevés, série refusée"; return 1; }
    sleep 30
  done
}
OUT="brut/serie-$(date +%Y-%m-%dT%H-%M)"; mkdir -p "$OUT"; export SORTIE="$OUT"
garde_repos > "$OUT/machine.txt" || { cat "$OUT/machine.txt"; exit 1; }
{ sw_vers; sysctl -n machdep.cpu.brand_string; node -v; echo "départ $(date '+%F %T')"; uptime | sed 's/.*load/load/'; } >> "$OUT/machine.txt"
node banc.mjs
echo "fin $(date '+%F %T')" >> "$OUT/machine.txt"
python3 synthese.py "$OUT" > RESULTATS.md
tail -8 RESULTATS.md
