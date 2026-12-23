#!/bin/bash
# bash run.sh : une série par version de nginx, puis la synthèse (environ 30 s).
cd "$(dirname "$0")" || exit 1
for v in 1.30.9 1.31.11; do
  docker run --rm --name awp-banc-courbes-$v -v "$PWD:/banc:ro" nginx:$v bash /banc/scenario.sh > brut/nginx-$v.txt 2> brut/nginx-$v.err &
done; wait
rm -f brut/*.err
python3 synthese.py
