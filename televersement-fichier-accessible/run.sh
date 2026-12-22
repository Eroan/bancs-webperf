#!/bin/bash
# Lance le banc puis la synthèse. Prérequis : npm ci && npx playwright install firefox webkit ; Chrome installé.
set -euo pipefail
cd "$(dirname "$0")"
serie="serie-$(date +%Y-%m-%dT%H-%M)"
node banc.mjs "brut/$serie.json"
python3 synthese.py "brut/$serie.json"
