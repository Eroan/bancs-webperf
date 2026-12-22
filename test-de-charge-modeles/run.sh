#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"; B="$PWD"; X=banccharge; mkdir -p brut; rm -f brut/*
menage() { docker rm -f -v $X-srv $X-db $X-wp $X-front >/dev/null 2>&1 || true; docker network rm $X >/dev/null 2>&1 || true; }
menage; trap menage EXIT
garde_repos() { local i; for i in 1 2 3 4 5 6; do top -l 4 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -3 | sort -n | awk 'NR==2 {printf "inactivité %s %%\n",$1; exit ($1<80)}' && return 0; sleep 10; done; echo "GARDE : machine chargée"; return 1; }
docker network create $X >/dev/null
k6() { docker run --rm --network $X -v "$B":/s:ro -v "$B/brut":/o -u "$(id -u)" "$@"; }
docker run -d --name $X-srv --network $X -p 127.0.0.1:38461:3000 -v "$B/serveur.mjs":/s.mjs:ro node:24-alpine node /s.mjs >/dev/null
docker run -d --name $X-db --network $X --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.8 >/dev/null
V="-e WORDPRESS_DB_HOST=$X-db -e WORDPRESS_DB_USER=root -e WORDPRESS_DB_PASSWORD=banc -e WORDPRESS_DB_NAME=wp"
docker run -d --name $X-wp --cpus 2 --network $X $V wordpress:7.2-php8.4-apache >/dev/null
docker run -d --name $X-front --network $X -v "$B/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:stable >/dev/null
docker run --rm --network $X --volumes-from $X-wp --user 33:33 -e HOME=/tmp $V wordpress:cli-php8.4 bash -c 'i=0; until mariadb -hbanccharge-db -uroot -pbanc --skip-ssl -e "select 1" >/dev/null 2>&1 && [ -f wp-config.php ]; do i=$((i+1)); [ $i -lt 60 ] || exit 1; sleep 1; done; php -d memory_limit=512M /usr/local/bin/wp core install --url=http://banccharge-front --title=B --admin_user=a --admin_password=banc --admin_email=a@exemple.test --skip-email --quiet; php -d memory_limit=512M /usr/local/bin/wp post generate --count=2000 --quiet; php -d memory_limit=512M /usr/local/bin/wp core version' > brut/version-wp.txt
k6 grafana/k6:latest version > brut/version-k6.txt; ab -V | awk 'NR==1' > brut/version-ab.txt
garde_repos | tee brut/repos-A.txt
curl -s http://127.0.0.1:38461/go >/dev/null; ab -q -l -c 10 -t 20 -n 1000000 http://127.0.0.1:38461/ > brut/ab.txt 2>&1
curl -s http://127.0.0.1:38461/go >/dev/null; k6 grafana/k6:latest run -q --summary-export /o/ferme.json /s/ferme.js > brut/ferme.txt 2>&1
curl -s http://127.0.0.1:38461/go >/dev/null; k6 grafana/k6:latest run -q --summary-export /o/ouvert.json /s/ouvert.js > brut/ouvert.txt 2>&1
docker run --rm --network $X curlimages/curl:latest -s -o /dev/null http://$X-front/
docker run --rm --network $X curlimages/curl:latest -sI "http://$X-front/" | tr -d '\r' | grep -i '^x-cache' > brut/temoin-cache.txt
docker run --rm --network $X curlimages/curl:latest -sI "http://$X-front/?v=1" | tr -d '\r' | grep -i '^x-cache' >> brut/temoin-cache.txt
garde_repos | tee brut/repos-B.txt
for c in cache parametre recherche; do for d in 5 20 50 100 200; do
  k6 -e CIBLE=$c -e DEBIT=$d grafana/k6:latest run -q --summary-export /o/p-$c-$d.json /s/paliers.js > /dev/null 2>&1 & p=$!
  sleep 5; docker stats --no-stream --format '{{.CPUPerc}}' $X-wp > brut/cpu-$c-$d.txt; wait $p || echo "seuil dépassé : $c $d" >> brut/seuils.txt
  if grep -q "$c $d" brut/seuils.txt 2>/dev/null; then break; fi; sleep 2
done; docker restart -t 1 $X-wp >/dev/null; sleep 3; done
python3 synthese.py | tee RESULTATS.md
