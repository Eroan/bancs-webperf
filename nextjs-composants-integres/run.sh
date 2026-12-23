#!/bin/bash
# Installe, construit les deux modèles, mesure, synthétise. Voir PROTOCOLE.md.
set -e
cd "$(dirname "$0")"
npm i --no-audit --no-fund >/dev/null; ( cd app-next && npm i --no-audit --no-fund >/dev/null )
for m in partiel ancien; do
  cp "app-next/lire.$m.ts" app-next/app/lire.ts
  ( cd app-next && PARTIEL=$([ "$m" = partiel ] && echo 1 || echo 0) npx next build >/dev/null )
done
node banc.mjs && python3 synthese.py
