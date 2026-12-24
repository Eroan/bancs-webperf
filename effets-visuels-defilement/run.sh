#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. IMAGE : chemin d'une photo locale. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; : ${IMAGE:?chemin d un fichier local}; export IMAGE
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
trap 'rmdir .verrou' EXIT; mkdir -p brut; node banc.mjs "${1:-5}"; wc -l brut/mesures.jsonl
