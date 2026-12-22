#!/bin/bash
# Prérequis : npm ci && npx playwright install firefox webkit ; Chrome installé. Aucune durée mesurée : pas de garde de repos.
set -euo pipefail
cd "$(dirname "$0")"
serie="brut/serie-$(date +%Y-%m-%dT%H-%M).json"
OUVRIERS="${OUVRIERS:-7}" node banc.mjs "$serie"
python3 synthese.py "$serie"
