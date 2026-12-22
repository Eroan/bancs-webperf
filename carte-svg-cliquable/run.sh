#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
[ -d node_modules ] || npm ci --silent
node banc.mjs
python3 synthese.py | tee RESULTATS.md
