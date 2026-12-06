#!/bin/bash
# Série du banc fonttools-table-name-defaut (tailles de fichiers, aucune durée). Prérequis : Python 3.
set -euo pipefail
cd "$(dirname "$0")"
[ -d vendor/polices ] || vendor/recuperer.sh
(cd vendor && shasum -a 256 -c SHA256SUMS > /dev/null)
[ -x vendor/venv/bin/python ] || { python3 -m venv vendor/venv && vendor/venv/bin/pip install -q fonttools==4.69.1 brotli; }
H=$(date -u +%Y-%m-%dT%H-%M); J="brut/serie-$H.jsonl"
vendor/venv/bin/python banc.py > "$J"
python3 synthese.py "$J"
