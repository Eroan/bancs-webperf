#!/bin/bash
# Série du banc xpath-interception-console (non chronométrée : charge relevée, pas gardée). Prérequis : Node 22+.
set -euo pipefail
cd "$(dirname "$0")"
[ -x vendor/chrome/chrome-headless-shell-mac-arm64/chrome-headless-shell ] || vendor/recuperer-chrome.sh
# Banc fonctionnel (verdicts, aucune durée publiée) : la charge est relevée et écrite dans le brut, pas gardée.
export CHARGE="$(top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {printf "inactivité médiane %.1f %%", (v[2]+v[3])/2}')"
f=$(node banc.mjs)
python3 synthese.py "$f"
