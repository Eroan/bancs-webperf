#!/bin/bash
# Les quatre constructeurs dans Chromium, puis la synthèse. S'arrête en erreur au premier témoin en échec.
set -euo pipefail
cd "$(dirname "$0")"; rm -f brut/serie-*.json
for F in wix squarespace webflow framer; do F=$F node banc.mjs; done
python3 synthese.py
