#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"; B="$PWD"; X=banrech
menage() { docker rm -f -v $X-db $X-cli >/dev/null 2>&1 || true; docker network rm $X >/dev/null 2>&1 || true; }
menage; trap menage EXIT
docker network create $X >/dev/null
docker run -d --name $X-db --network $X --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.8 --innodb-buffer-pool-size=1G >/dev/null
docker run --rm --name $X-cli --network $X -v "$B":/b:ro -e HOME=/tmp wordpress:cli-php8.4 bash /b/scenario.sh > brut/serie.txt 2>&1 || { tail -20 brut/serie.txt; exit 1; }
python3 synthese.py | tee RESULTATS.md
