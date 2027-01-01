#!/bin/bash
# Rejoue le banc. Publie des noms de fichiers, aucune durée : pas de garde de repos. Prérequis : Docker.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p brut; : > brut/resultats.txt
for v in 22 24 26; do docker run --rm -v "$PWD:/banc:ro" "node:$v-slim" sh /banc/cas.sh >> brut/resultats.txt; done
python3 synthese.py
