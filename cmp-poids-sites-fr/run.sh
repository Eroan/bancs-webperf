#!/bin/bash
# Usage : PUPPETEER=<node_modules> [TIERS=marketing] run.sh <top-1m.csv> <relevé .jsonl> <sites par outil>
c=$(cd "$(dirname "$1")" && pwd)/$(basename "$1"); r=$(cd "$(dirname "$2")" && pwd)/$(basename "$2")
cd "$(dirname "$0")" && mkdir -p brut && node releve.mjs "$c" "$r" "${3:-8}" && python3 synthese.py ${TIERS:+marketing}
