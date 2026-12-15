#!/bin/bash
# Banc yoast-indexables-hors-production : une série par variante, conteneurs au préfixe yoastidx- retirés à la fin.
set -euo pipefail
cd "$(dirname "$0")"
D=$(date -u +%Y-%m-%dT%H-%M)
for V in cible reindex; do
  docker network create yoastidx-net >/dev/null
  docker run -d --name yoastidx-db --network yoastidx-net --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc mariadb:11.4 >/dev/null
  docker run --rm --name yoastidx-cli --network yoastidx-net --user 33:33 -e HOME=/tmp --tmpfs /var/www/html:uid=33,gid=33 \
    -v "$PWD":/b:ro wordpress:cli-php8.4 sh /b/conteneur.sh "$V" > "brut/serie-$D-$V.txt" 2>&1 || echo "ÉCHEC variante $V (voir brut)"
  docker rm -f yoastidx-db >/dev/null; docker network rm yoastidx-net >/dev/null
  grep -q "^FIN : variante $V" "brut/serie-$D-$V.txt" || { echo "ÉCHEC : ligne de fin absente ($V)"; mv "brut/serie-$D-$V.txt" "brut/echec-$D-$V.txt"; exit 1; }
done
python3 synthese.py "$D"
