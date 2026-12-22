#!/bin/bash
set -e; cd "$(dirname "$0")"; N=${NOM:-banc-apache-ouvriers}; I=${IMAGE:-banc-debian-nginx-apache-fpm}
docker image inspect "$I" >/dev/null 2>&1 || docker build -q -t "$I" ../erreurs-502-503-504-php-fpm
docker rm -f "$N" >/dev/null 2>&1 || true
docker run -d --name "$N" "$I" sleep 300 >/dev/null; docker exec "$N" mkdir -p /b; docker cp . "$N":/b/ >/dev/null
docker exec "$N" bash /b/scenario.sh > brut/sortie.txt 2>&1 || true; docker rm -f "$N" >/dev/null; cat brut/sortie.txt
