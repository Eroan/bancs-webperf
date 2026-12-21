#!/bin/bash
# Rejoue le banc. Prérequis : Node 26, Chrome stable installé (channel chrome), npm i.
set -uo pipefail
cd "$(dirname "$0")"
mkdir -p brut
garde_repos() {  # 0 au repos, 1 refus après attente, 2 instrument muet
  local essai=0 rc
  while :; do
    top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {if (NR < 4) {print "GARDE : moins de 4 relevés"; exit 2}; m = (v[2]+v[3])/2; printf "inactivité médiane %.1f %%\n", m; exit (m < 85)}'
    rc=$?; [ "$rc" -ne 1 ] && return "$rc"
    essai=$((essai+1)); [ "$essai" -lt 10 ] || { echo "GARDE : machine chargée après $essai relevés, série refusée"; return 1; }
    sleep 30
  done
}
garde_repos | tee brut/machine.txt
[ "${PIPESTATUS[0]}" -eq 0 ] || exit 1
garde_repos | tee brut/machine.txt
[ "${PIPESTATUS[0]}" -eq 0 ] || exit 1
uptime >> brut/machine.txt
set -e
PASSAGES="${PASSAGES:-10}" node banc.mjs
uptime >> brut/machine.txt
python3 synthese.py
