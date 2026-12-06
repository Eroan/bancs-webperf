#!/bin/bash
# Relevé des plages IP publiées par les opérateurs de robots (réseau requis ; aucune durée mesurée).
set -euo pipefail
cd "$(dirname "$0")"
H=$(date -u +%Y-%m-%dT%H-%M); J="brut/releve-$H.jsonl"
python3 releve.py > "$J"
python3 synthese.py "$J"
