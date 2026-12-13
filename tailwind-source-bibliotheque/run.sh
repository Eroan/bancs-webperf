#!/bin/bash
# Rejoue le banc. Prérequis : Node 26, Python 3, npm i.
set -euo pipefail
cd "$(dirname "$0")"
python3 banc.py
python3 synthese.py
