#!/bin/bash
# Rejoue le banc : WordPress jetable servi par « wp server » dans l'image wordpress:cli-php8.6, base mariadb:11.4 en
# mémoire, une extension de snippets à la fois sur un site neuf. Prérequis : Docker, Python 3. PFX change le préfixe des conteneurs.
set -euo pipefail
B="$(cd "$(dirname "$0")" && pwd)"; PFX=${PFX:-banc-snippets}; MDP=$(openssl rand -hex 12)
menage() { docker rm -f $PFX-cli $PFX-db >/dev/null 2>&1 || true; docker network rm $PFX-net >/dev/null 2>&1 || true; }
menage; trap menage EXIT
docker network create $PFX-net >/dev/null
docker run -d --name $PFX-db --network $PFX-net --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD="$MDP" mariadb:11.4 >/dev/null
mkdir -p "$B/brut"
docker run --rm --name $PFX-cli --network $PFX-net -e HOME=/tmp -e DBH=$PFX-db -e DBP="$MDP" -v "$B/b":/b:ro -v "$B/brut":/brut --entrypoint sh --user 0:0 wordpress:cli-php8.6 /b/scenario.sh 2>&1 | tee "$B/brut/journal.txt"
python3 -I "$B/synthese.py"
