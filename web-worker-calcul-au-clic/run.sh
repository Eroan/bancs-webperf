#!/bin/bash
# Rejoue le banc, seul sur un poste au repos (la charge au lancement est notée dans les résultats).
# Prérequis : Node 26, Chrome stable installé, npm i.
set -euo pipefail
cd "$(dirname "$0")"
node banc.mjs "${PASSAGES:-5}" 1
node banc.mjs "${PASSAGES:-5}" 4
node globaux-worker.mjs
python3 synthese.py
