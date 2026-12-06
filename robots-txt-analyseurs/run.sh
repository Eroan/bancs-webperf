#!/bin/bash
# Série du banc robots-txt-analyseurs (verdicts, aucune durée). Prérequis : Python 3, Node 22+, Docker.
set -euo pipefail
cd "$(dirname "$0")"
[ -d vendor/cpython ] || vendor/recuperer.sh
(cd vendor && shasum -a 256 -c SHA256SUMS > /dev/null)
[ -x vendor/venv/bin/python ] || { python3 -m venv vendor/venv && vendor/venv/bin/pip install -q protego==0.7.0; }
[ -d node_modules/robots-parser ] || npm ci --silent 2>/dev/null || npm install --silent
H=$(date -u +%Y-%m-%dT%H-%M); J="brut/serie-$H.jsonl"
{ vendor/venv/bin/python python-analyseurs.py; node node-analyseurs.mjs; ./google-analyseur.sh; } > "$J"
python3 synthese.py "$J"
