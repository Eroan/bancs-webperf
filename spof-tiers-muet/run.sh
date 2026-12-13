#!/bin/bash
# Rejoue le banc (environ six minutes). Prérequis : Node 26, Chrome stable installé, npm i, npx playwright install firefox webkit.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
PASSAGES="${PASSAGES:-2}" node banc.mjs
python3 synthese.py
