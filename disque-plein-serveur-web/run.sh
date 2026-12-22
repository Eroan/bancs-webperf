#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p brut
docker build -q -t bancplein . >/dev/null
trap 'docker rm -f bancplein-1 >/dev/null 2>&1 || true' EXIT
docker run --rm --name bancplein-1 --init --tmpfs /plein:size=20m --tmpfs /inodes:size=20m,nr_inodes=200 -v "$PWD":/b:ro bancplein bash -c 'seq 5000 | sed "s/.*/reglage=1/" > /b.source; bash /b/scenario.sh' > brut/serie.txt 2>brut/erreurs.txt
python3 synthese.py | tee RESULTATS.md
