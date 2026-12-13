#!/bin/bash
# Rejoue le banc : WordPress jetable (images wordpress:php8.6-apache et wordpress:cli-php8.6, mariadb:11.4), deux
# passages sur un jeu identique de révisions, puis retrait des seules ressources du banc (préfixe banc-rev-).
# Prérequis : Docker, Python 3.
set -euo pipefail
B="$(cd "$(dirname "$0")" && pwd)"; PFX=banc-rev; MDP=$(openssl rand -hex 12)
menage() { docker rm -f $PFX-wp $PFX-db >/dev/null 2>&1 || true; docker volume rm $PFX-site >/dev/null 2>&1 || true; docker network rm $PFX-net >/dev/null 2>&1 || true; }
menage; trap menage EXIT
docker network create $PFX-net >/dev/null
docker run -d --name $PFX-db --network $PFX-net --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD="$MDP" -e MARIADB_DATABASE=wp mariadb:11.4 >/dev/null
docker run -d --name $PFX-wp --network $PFX-net -v $PFX-site:/var/www/html -e WORDPRESS_DB_HOST=$PFX-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD="$MDP" -e WORDPRESS_DB_NAME=wp wordpress:php8.6-apache >/dev/null
i=0; until docker exec $PFX-wp test -f /var/www/html/wp-config.php; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : wp-config.php absent"; exit 1; }; sleep 1; done
mkdir -p "$B/brut"
docker run --rm --network $PFX-net --user 33:33 -e HOME=/tmp -v $PFX-site:/var/www/html -v "$B/b":/b:ro -e WORDPRESS_DB_HOST=$PFX-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD="$MDP" -e WORDPRESS_DB_NAME=wp wordpress:cli-php8.6 sh /b/scenario.sh > "$B/brut/sortie.txt" 2>"$B/brut/erreurs.txt" || { echo "ÉCHEC du scénario"; tail -5 "$B/brut/erreurs.txt"; exit 1; }
grep -E '^(TÉMOIN|###)' "$B/brut/sortie.txt"
python3 "$B/synthese.py"
