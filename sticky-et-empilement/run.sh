#!/bin/bash
# Rejoue le banc. Prérequis : Node 26, Python 3, Chrome stable installé, npm i, npx playwright install firefox webkit.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
node banc.mjs
python3 synthese.py
