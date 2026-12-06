#!/bin/bash
# Séries du banc loaf-attribution-crossorigin-iframe (verdicts : charge relevée, pas gardée). Prérequis : Node 22+.
# Série principale avec --site-per-process (ISOLATION=1), série complémentaire sans (ISOLATION=0).
set -euo pipefail
cd "$(dirname "$0")"
[ -x vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell ] || vendor/recuperer-chrome.sh
export CHARGE="$(top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {printf "inactivité médiane %.1f %%", (v[2]+v[3])/2}')"
f1=$(ISOLATION=1 node banc.mjs)
sleep 61   # nom de série à la minute : deux séries ne partagent pas un nom
f0=$(ISOLATION=0 node banc.mjs)
python3 synthese.py "$f1" "$f0"
