#!/bin/bash
# Rejoue le banc. Prérequis : Node 26, Chrome stable installé, npm i, npx playwright install firefox webkit.
# Aucune durée n'est publiée (élément du LCP, avant ou après la sortie du préchargeur) : pas de garde de repos.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
PASSAGES="${PASSAGES:-3}" node banc.mjs
python3 synthese.py
