#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p brut; X=bancgit
menage() { docker rm -f -v $X-db $X-1 >/dev/null 2>&1 || true; docker network rm $X >/dev/null 2>&1 || true; }
menage; trap menage EXIT
printf 'FROM wordpress:cli-php8.4\nUSER root\nRUN apk add -q --no-cache git rsync curl\n' | docker build -q -t bancgit - >/dev/null
docker network create $X >/dev/null; docker run -d --name $X-db --network $X --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.8 >/dev/null
docker run --rm --name $X-1 --network $X --user 33:33 -v "$PWD":/b:ro bancgit bash /b/scenario.sh > brut/serie.txt 2>brut/erreurs.txt || { tail -5 brut/serie.txt brut/erreurs.txt; exit 1; }
python3 synthese.py | tee RESULTATS.md
