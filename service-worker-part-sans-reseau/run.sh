#!/bin/bash
# Deux moteurs en parallèle, un processus et un serveur chacun. Voir PROTOCOLE.md.
cd "$(dirname "$0")"; [ -d node_modules ] || npm i --no-audit --no-fund >/dev/null
for m in chrome webkit; do MOTEUR=$m node banc.mjs & done; wait; python3 synthese.py
