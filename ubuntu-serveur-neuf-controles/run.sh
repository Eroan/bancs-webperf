#!/bin/bash
set -e; cd "$(dirname "$0")"; N=${NOM:-banc-ubuntu-neuf}; : > brut/sortie.txt
for I in ubuntu:24.04 debian:trixie; do docker rm -f "$N" >/dev/null 2>&1 || true
docker run -d --name "$N" "$I" sleep 300 >/dev/null; docker cp scenario.sh "$N":/root/; docker exec "$N" bash /root/scenario.sh >> brut/sortie.txt 2>&1 || true; docker rm -f "$N" >/dev/null; done; cat brut/sortie.txt
