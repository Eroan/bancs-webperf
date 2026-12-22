#!/bin/bash
# Exécute les exemples publiés dans la fiche du wiki : routeRules, NuxtImg, Nuxt Fonts, nuxt analyze.
set -uo pipefail
cd "$(dirname "$0")/app-exemples"; mkdir -p ../brut; PORT=${PORT:-4523}; export NUXT_TELEMETRY_DISABLED=1; U=http://127.0.0.1:$PORT
{
npm install --no-audit --no-fund 2>&1 | tail -2
node -e "require('sharp')({create:{width:2400,height:1200,channels:3,background:'#58a'}}).jpeg().toFile('public/une.jpg').then(()=>console.log('image créée'))"
npx nuxt build > ../brut/build-exemples.txt 2>&1; echo "nuxt build : code $?"
PORT=$PORT HOST=127.0.0.1 node .output/server/index.mjs > /dev/null 2>&1 & S=$!
for i in $(seq 40); do curl -s -o /dev/null $U/compte && break; sleep 0.5; done
for r in / /blog/a /produits/a /compte; do echo "## $r"; curl -s -o ../brut/x.html -D - $U$r | tr -d '\r' | grep -i -E '^(HTTP|cache-control)'; echo "h1 dans le HTML : $(grep -c '<h1' ../brut/x.html)"; done
echo "## image du haut"; curl -s $U/ > ../brut/x.html; grep -oE '<img [^>]+>' ../brut/x.html; grep -oE '<link [^>]*as="?image[^>]*>' ../brut/x.html
echo "variantes :"; grep -oE '<img [^>]+>' ../brut/x.html | head -1 | grep -oE '/_ipx/[^ ",]+' | sort -u | while read -r i; do curl -s -o /dev/null -w "$i HTTP %{http_code} %{content_type} %{size_download} octets\n" "$U${i//&amp;/&}"; done
echo "## écritures de sizes : sm:100vw md:1200px, la même avec preload, puis 100vw sm:50vw md:400px (exemple de la documentation)"; curl -s $U/tailles | grep -oE "<img [^>]+>|<link [^>]*as=.?image[^>]*>" | sed "s/onerror=\"[^\"]*\" //"
echo "## polices"; grep -rhoE '@font-face\{[^}]+\}' .output/public/_nuxt/*.css ../brut/x.html | sort -u | cut -c1-260 | head -6; grep -c 'fonts.googleapis.com' ../brut/x.html
echo "fichiers de police : $(find .output/public -name '*.woff2' | wc -l | tr -d ' '), dossiers : $(find .output/public -name '*.woff2' -exec dirname {} \; | sort -u | tr '\n' ' ')"
F=$(find .output/public -name '*.woff2' | head -1); curl -s -o /dev/null -D - "$U${F#.output/public}" | tr -d '\r' | grep -i -E '^(HTTP|cache-control|content-type)'
echo "## hook build:manifest"; echo "indices prefetch sans le hook : $(curl -s $U/produits/a | grep -oE '<link rel="prefetch"' | wc -l | tr -d ' ')"
kill $S; wait $S 2>/dev/null; rm -f ../brut/x.html
BANC_MANIFEST=1 npx nuxt build > ../brut/build-manifest.txt 2>&1; echo "nuxt build avec le hook : code $?"
PORT=$PORT HOST=127.0.0.1 node .output/server/index.mjs > /dev/null 2>&1 & S=$!
for i in $(seq 40); do curl -s -o /dev/null $U/compte && break; sleep 0.5; done
echo "indices prefetch avec le hook : $(curl -s $U/produits/a | grep -oE '<link rel="prefetch"' | wc -l | tr -d ' ')"; kill $S
npx nuxt analyze --no-serve > ../brut/analyze.txt 2>&1 < /dev/null; echo "nuxt analyze --no-serve : code $?"; tail -4 ../brut/analyze.txt
} 2>&1 | tee ../brut/exemples.txt
