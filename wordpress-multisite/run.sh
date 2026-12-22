#!/bin/bash
# Verdicts sur un réseau de 120 sites. Lancer : bash run.sh
set -euo pipefail
cd "$(dirname "$0")"; B="$PWD"; X=bancms
menage() { docker rm -f -v $X-db $X-web >/dev/null 2>&1 || true; docker volume rm $X-www >/dev/null 2>&1 || true; docker network rm $X >/dev/null 2>&1 || true; }
menage; trap menage EXIT
docker network create $X >/dev/null; docker volume create $X-www >/dev/null
V="-e WORDPRESS_DB_HOST=$X-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp"
docker run -d --name $X-db --network $X --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.8 >/dev/null
docker run -d --name $X-web --network $X --network-alias banc.test -v $X-www:/var/www/html -v "$B":/b:ro $V wordpress:7.2-php8.4-apache >/dev/null
docker run --rm --network $X -v $X-www:/var/www/html -v "$B":/b:ro --user 33:33 -e HOME=/tmp $V wordpress:cli-php8.4 bash /b/scenario.sh > brut/serie.txt 2>&1 || { tail -20 brut/serie.txt; exit 1; }
python3 synthese.py | tee RESULTATS.md
