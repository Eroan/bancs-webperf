#!/bin/bash
# Construit l'image si besoin, joue scenario.sh et garde la sortie dans brut/.
set -e
cd "$(dirname "$0")"; N=${NOM:-banc-erreurs-php-fpm}; I=${IMAGE:-banc-debian-nginx-apache-fpm}
docker image inspect "$I" >/dev/null 2>&1 || docker build -q -t "$I" .
docker rm -f "$N" >/dev/null 2>&1 || true
docker run -d --cap-add SYS_PTRACE --name "$N" "$I" sleep 900 >/dev/null
docker exec "$N" mkdir -p /b; docker cp . "$N":/b/ >/dev/null
docker exec "$N" bash /b/scenario.sh > brut/sortie.txt 2>&1 || true
docker rm -f "$N" >/dev/null
cat brut/sortie.txt
