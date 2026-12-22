#!/bin/bash
set -e; cd "$(dirname "$0")"; N=${NOM:-banc-nginx-base}; I=${IMAGE:-nginx:1.30.6}
docker rm -f "$N" >/dev/null 2>&1 || true
docker run -d --name "$N" --entrypoint sleep "$I" 300 >/dev/null; docker exec "$N" mkdir -p /b; docker cp . "$N":/b/ >/dev/null
docker exec "$N" bash /b/scenario.sh > brut/sortie.txt 2>&1 || true; docker rm -f "$N" >/dev/null; cat brut/sortie.txt
