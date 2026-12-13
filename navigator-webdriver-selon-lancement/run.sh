#!/bin/bash
# Rejoue le banc. Prérequis : Node 26, un Chrome installé, npm i.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p brut
node banc.mjs
python3 synthese.py
