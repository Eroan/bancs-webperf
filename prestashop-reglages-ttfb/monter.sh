#!/bin/bash
# Monte une boutique PrestaShop jetable avec ses données de démonstration. Usage : monter.sh <préfixe> <étiquette de l'image> <port>
set -euo pipefail
P=$1; TAG=$2; PORT=$3
docker network create "$P-net" >/dev/null 2>&1 || true
docker run -d --name "$P-db" --network "$P-net" -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=prestashop mariadb:11.4 --innodb-buffer-pool-size=512M >/dev/null
docker run -d --name "$P-web" --network "$P-net" -p "127.0.0.1:$PORT:80" \
  -e DB_SERVER="$P-db" -e DB_USER=root -e DB_PASSWD=banc -e DB_NAME=prestashop -e PS_INSTALL_AUTO=1 \
  -e PS_DOMAIN="localhost:$PORT" -e PS_FOLDER_ADMIN=admin-banc -e PS_FOLDER_INSTALL=install-banc \
  -e PS_LANGUAGE=fr -e PS_COUNTRY=FR -e ADMIN_MAIL=banc@example.test -e ADMIN_PASSWD=banc-local-2026 \
  "prestashop/prestashop:$TAG" >/dev/null
for i in $(seq 1 50); do
  sleep 5
  if [ "$(curl -sL -o /dev/null -w '%{http_code}' "http://localhost:$PORT/")" = 200 ]; then echo "prête après $((i*5)) s"; exit 0; fi
done
docker logs --tail 30 "$P-web"; exit 1
