#!/bin/bash
# Rejoue le banc, seul sur le poste. Prérequis : Node 26, Chrome stable installé, npm i, npx playwright install firefox webkit.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
PASSAGES="${PASSAGES:-3}" node banc.mjs
python3 synthese.py
