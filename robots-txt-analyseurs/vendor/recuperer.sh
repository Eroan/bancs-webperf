#!/bin/bash
# Récupère Lib/urllib/robotparser.py de CPython à chaque étiquette du banc (module en Python pur, chargé depuis son
# fichier par python-analyseurs.py) et contrôle les empreintes. Fichiers non commités.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p cpython
for v in 3.13.13 3.13.14 3.13.18 3.14.4 3.14.5 3.14.10 3.15.2; do
  curl -sSfL -o "cpython/robotparser-$v.py" "https://raw.githubusercontent.com/python/cpython/v$v/Lib/urllib/robotparser.py"
done
shasum -a 256 -c SHA256SUMS
