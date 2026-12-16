#!/bin/bash
# Rejoue le banc. Prérequis : Node 26 (zlib avec dictionnaires Brotli et Zstandard), openssl, curl, Chrome installé
# (ou CHROME_PATH). Le corpus (pages de tiers) n'est pas commité : recuperer.mjs le récupère le jour du rejeu, si bien que
# les chiffres ne se retrouvent à l'identique que sur le relevé d'origine (empreintes dans brut/corpus.tsv, contrôle par
# node recuperer.mjs --verifier).
set -euo pipefail
cd "$(dirname "$0")"

garde_repos() {  # 0 au repos, 1 refus après attente, 2 instrument muet (seuil 85 %, consigne du dépôt)
  local essai=0 rc
  while :; do
    top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {if (NR < 4) {print "GARDE : moins de 4 relevés"; exit 2}; m = (v[2]+v[3])/2; printf "inactivité médiane %.1f %%\n", m; exit (m < 85)}' && return 0
    rc=$?; [ "$rc" -ne 1 ] && return "$rc"
    essai=$((essai+1)); [ "$essai" -lt 10 ] || { echo "GARDE : machine chargée après $essai relevés, série refusée"; return 1; }
    sleep 30
  done
}

[ "${1:-}" = "--sans-recuperation" ] || node recuperer.mjs
node recuperer.mjs --verifier
node compresser.mjs tailles
node compresser.mjs qualites
garde_repos
node compresser.mjs durees
node navigateur.mjs > brut/navigateur.log 2>&1
python3 synthese.py
