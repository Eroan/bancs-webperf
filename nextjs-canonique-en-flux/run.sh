#!/bin/bash
# Rejoue le banc : six constructions, puis la série. Prérequis : Node 26, Chrome installé ; npm i ici et dans app-next/.
# Publie des places de balises, aucune durée : pas de garde de repos de la machine.
set -euo pipefail
cd "$(dirname "$0")"
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours, ou arrêté de force : vérifier, puis rmdir $PWD/.verrou"; exit 1; }
trap 'rm -rf app-next/app/cache; rmdir .verrou' EXIT
mkdir -p brut; rm -rf app-next/.next-* app-next/tsconfig.json
for cc in 1 0; do
  if [ "$cc" = 1 ]; then mkdir -p app-next/app/cache; cp page-cache.tsx app-next/app/cache/page.tsx; else rm -rf app-next/app/cache; fi
  for b in defaut remplace complete; do ( cd app-next && CC=$cc BOTS=$b npx next build > "../brut/build-$cc-$b.log" 2>&1 ) || { tail -30 "brut/build-$cc-$b.log"; exit 1; }; done
done
node banc.mjs
python3 synthese.py
