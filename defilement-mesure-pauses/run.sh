#!/bin/bash
# Rejoue le banc. Prérequis : npm i, Chrome installé.
set -euo pipefail
cd "$(dirname "$0")"
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours, ou arrêté de force : vérifier, puis rmdir $PWD/.verrou"; exit 1; }
trap 'rmdir .verrou' EXIT
garde_repos() {  # avant CHAQUE série, après toute étape préparatoire lourde ; 0 au repos, 1 refus après attente, 2 instrument muet
  local essai=0 rc
  while :; do
    top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {if (NR < 4) {print "GARDE : moins de 4 relevés"; exit 2}; m = (v[2]+v[3])/2; printf "inactivité médiane %.1f %%\n", m; exit (m < 70)}'
    rc=$?; [ "$rc" -ne 1 ] && return "$rc"
    essai=$((essai+1)); [ "$essai" -lt 10 ] || { echo "GARDE : machine chargée après $essai relevés, série refusée"; return 1; }
    sleep 30
  done
}

mkdir -p brut
garde_repos || exit 1
node banc.mjs
python3 synthese.py
