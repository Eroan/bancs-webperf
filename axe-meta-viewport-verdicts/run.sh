#!/bin/bash
# Rejoue le banc. Prérequis : Node, Python 3, curl.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut vendor
bash recuperer.sh
node banc.cjs
python3 synthese.py
