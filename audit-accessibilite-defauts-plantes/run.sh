#!/bin/bash
# Prérequis : npm ci (PUPPETEER_SKIP_DOWNLOAD=1) ; Chrome installé, ou CHROME_PATH.
set -euo pipefail
cd "$(dirname "$0")"
serie="serie-$(date +%Y-%m-%dT%H-%M)"
node banc.mjs "$serie"
python3 synthese.py "brut/$serie.json"
