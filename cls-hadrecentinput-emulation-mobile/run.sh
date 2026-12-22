#!/bin/bash
# Rejoue le banc. Prérequis : Node 26, Chrome stable installé, npm i.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
node banc.mjs
python3 synthese.py
