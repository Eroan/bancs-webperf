#!/bin/bash
# Rejoue le banc : Node 26, Chrome stable, npm i, npx playwright install firefox webkit.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
node banc.mjs
python3 synthese.py
