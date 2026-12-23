#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
trap 'rmdir .verrou' EXIT; mkdir -p brut; node banc.mjs "${1:-5}" "${IMAGE:?chemin d une image jpg}"; wc -l brut/mesures.jsonl; cat brut/versions.txt
