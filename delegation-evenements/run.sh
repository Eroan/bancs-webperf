#!/bin/bash
# Rejoue le banc. Prérequis : Node 26, Chrome stable installé, npm i, npx playwright install firefox webkit.
# Aucun chronométrage : pas de garde « machine au repos » (voir PROTOCOLE.md, révisions après le pilote).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
PASSAGES="${PASSAGES:-10}" node banc.mjs
python3 synthese.py
