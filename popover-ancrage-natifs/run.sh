#!/bin/bash
# Rejoue le banc. Prérequis : Node 26, Chrome stable installé, npm i, npx playwright install firefox webkit.
# Aucune durée n'est publiée hors des deux délais d'apparition et de fermeture d'une infobulle, relevés par tranches
# de 100 ms : pas de garde de repos de la machine.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
node banc.mjs
python3 synthese.py
