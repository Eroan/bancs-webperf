#!/bin/bash
# Règles de route de Nuxt sous le serveur Node (node-server) : en-têtes, fraîcheur, HTML et JavaScript servis.
set -uo pipefail
cd "$(dirname "$0")/app-nuxt"; mkdir -p ../brut; PORT=${PORT:-4519}; export NUXT_TELEMETRY_DISABLED=1
npx nuxt build > ../brut/build.txt 2>&1; tail -4 ../brut/build.txt
PORT=$PORT HOST=127.0.0.1 node .output/server/index.mjs > ../brut/serveur.txt 2>&1 & S=$!; trap 'kill $S' EXIT; U=http://127.0.0.1:$PORT
for i in $(seq 40); do curl -s -o /dev/null $U/ssr && break; sleep 0.5; done
h(){ curl -s "$U/$1" | grep -oE 'id="h">[^<]*' | sed 's/id="h">//'; }
{
echo "nuxt $(node -p "require('./node_modules/nuxt/package.json').version") vue $(node -p "require('./node_modules/vue/package.json').version") node $(node -v)"
for r in ssr prerendu swr isr client sans-script entetes; do
  echo "## /$r"; curl -s -o ../brut/$r.html -D - $U/$r | tr -d '\r' | grep -i -E '^(HTTP|cache-control|etag|last-modified|x-|vary)'
  a=$(h $r); sleep 1; b=$(h $r); echo "heure rendue : 1re lecture ${a:-absente du HTML} ; 1 s après $([ "$a" = "$b" ] && echo identique || echo différente)"
  sleep 5; c=$(h $r); sleep 1; d=$(h $r); echo "6 s après : $([ "$a" = "$c" ] && echo identique || echo différente) ; lecture suivante : $([ "$c" = "$d" ] && echo identique || echo différente)"
  n=0; o=0; g=0; grep -oE '(src|href)="/_nuxt/[^"]+\.js"' ../brut/$r.html | sed -E 's/^(src|href)="//;s/"$//' | sort -u > ../brut/js.txt
  while read -r j; do n=$((n+1)); curl -s $U$j > ../brut/j.bin; o=$((o+$(wc -c < ../brut/j.bin))); g=$((g+$(gzip -6 -c ../brut/j.bin | wc -c))); done < ../brut/js.txt
  echo "HTML $(wc -c < ../brut/$r.html | tr -d ' ') octets ; JavaScript référencé : $n fichier(s), $o octets, $g en gzip -6 ; h1 dans le HTML : $(grep -c '<h1>' ../brut/$r.html)"
done
echo "## fichier /_nuxt/"; J=$(grep -ohE '/_nuxt/[^"]+\.js' ../brut/ssr.html | head -1); curl -s -o /dev/null -D - -H 'Accept-Encoding: br, gzip' $U$J | tr -d '\r' | grep -i -E '^(HTTP|cache-control|etag|content-encoding)'
echo "## /_payload.json"; for r in prerendu swr isr ssr; do echo "$r : HTTP $(curl -s -o /dev/null -w '%{http_code}' $U/$r/_payload.json)"; done
} | tee ../brut/serie.txt
rm -f ../brut/js.txt ../brut/j.bin
