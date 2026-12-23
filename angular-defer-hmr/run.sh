#!/bin/bash
# run.sh <version de @angular/cli> : crée l'application dans dl/, sert avec puis sans rechargement à chaud, mesure. Voir PROTOCOLE.md.
set -u
cd "$(dirname "$0")"; B="$PWD"; V="$1"; export NG_CLI_ANALYTICS=false
[ -d node_modules ] || npm i --no-audit --no-fund >/dev/null
[ -d dl/app ] || { mkdir -p dl && ( cd dl && npx -y "@angular/cli@$V" new app --defaults --skip-git --ssr=false --style=css >creation.txt 2>&1 ) || { tail -5 dl/creation.txt; exit 1; }; }
cp app/*.ts dl/app/src/app/; ( cd dl/app && npx ng version 2>/dev/null | grep -E '^@?angular|Angular' ; node -p "'core ' + require('@angular/core/package.json').version" ) > brut/versions.txt 2>&1
for e in "hmr 4310 --hmr" "sans-hmr 4311 --no-hmr" "defaut 4312"; do set -- $e
  ( cd dl/app && exec npx ng serve --port "$2" ${3:-} > "$B/dl/$1.txt" 2>&1 ) & pid=$!
  i=0; until curl -s "http://localhost:$2/" | grep -q app-root; do i=$((i+1)); [ $i -lt 90 ] || { echo "ÉCHEC $1"; tail -5 "dl/$1.txt"; kill $pid; exit 1; }; sleep 1; done
  node banc.mjs "$2" "$1" 5; pkill -f "ng serve --port $2"; wait $pid 2>/dev/null; done; python3 synthese.py; cat brut/versions.txt
