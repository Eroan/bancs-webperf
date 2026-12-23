#!/bin/bash
# Un processus par moteur. Voir PROTOCOLE.md.
cd "$(dirname "$0")"; [ -d node_modules ] || npm i --no-audit --no-fund >/dev/null
for m in chrome firefox webkit; do MOTEUR=$m node banc.mjs & done; wait; python3 synthese.py
