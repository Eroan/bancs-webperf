#!/bin/bash
# Série du banc d2-preconnect (verdicts, aucune durée publiée). Garde de repos avant chaque série (skill wiki-contributor, code-et-outils § e).
set -uo pipefail
cd "$(dirname "$0")"
garde_repos() {
  local essai=0 rc
  while :; do
    top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {if (NR < 4) {print "GARDE : moins de 4 relevés"; exit 2}; m = (v[2]+v[3])/2; printf "inactivité médiane %.1f %%\n", m; exit (m < 85)}'
    rc=$?; [ "$rc" -ne 1 ] && return "$rc"
    essai=$((essai+1)); [ "$essai" -lt 10 ] || { echo "GARDE : machine chargée après $essai relevés, série refusée"; return 1; }
    sleep 30
  done
}
autres() { pgrep -fl 'chrome-headless-shell|Chrome for Testing|playwright' | grep -v -- '--type=' | grep -v d2-preconnect | wc -l | tr -d ' '; }
echo "autres navigateurs de banc au départ : $(autres)"; uptime
export CHARGE="$(garde_repos)" || { echo "$CHARGE"; exit 1; }; echo "A : $CHARGE"
fA=$(NOM=A-lancement-immediat N=10 NX=3 NT=2 NAVS=hs159,cft156,chrome159 ORIGINES=locale,distante ATTENTE=0 node banc.mjs 2>journal-A.log) || { echo "SERIE A EN ECHEC"; exit 1; }
echo "$fA"; echo "autres navigateurs de banc : $(autres)"
export CHARGE="$(garde_repos)" || { echo "$CHARGE"; exit 1; }; echo "B : $CHARGE"
fB=$(NOM=B-attente-3s N=10 NX=0 NT=1 NAVS=chrome159 ORIGINES=locale,distante ATTENTE=3000 node banc.mjs 2>journal-B.log) || { echo "SERIE B EN ECHEC"; exit 1; }
echo "$fB"; echo "autres navigateurs de banc à la fin : $(autres)"; uptime
echo "FIN SERIES"
