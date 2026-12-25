#!/bin/bash
# Rejoue le banc. Prérequis : Node 26, Chrome stable installé, npm i, Firefox et WebKit de Playwright.
# Aucune durée publiée : pas de garde de repos.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
PASSAGES="${PASSAGES:-5}" node banc.mjs
python3 synthese.py
