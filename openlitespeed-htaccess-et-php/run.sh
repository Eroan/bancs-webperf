#!/bin/bash
set -e; cd "$(dirname "$0")"; N=${NOM:-banc-ols}; I=${IMAGE:-litespeedtech/openlitespeed:1.9.6-lsphp84}
docker rm -f "$N" >/dev/null 2>&1 || true
docker run -d --name "$N" "$I" >/dev/null; docker exec "$N" mkdir -p /b; docker cp . "$N":/b/ >/dev/null; sleep 4
docker exec "$N" bash /b/scenario.sh > brut/sortie.txt 2>&1 || true; docker rm -f "$N" >/dev/null; cat brut/sortie.txt
