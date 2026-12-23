#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; PFX=phpsess; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $PFX-web $PFX-redis >/dev/null 2>&1 || true; docker network rm $PFX-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT
docker image inspect phpbanc-fpm >/dev/null 2>&1 || docker build -q -t phpbanc-fpm . >/dev/null
docker network create $PFX-net >/dev/null; docker run -d --name $PFX-redis --network $PFX-net redis:8.10.2 >/dev/null
docker run -d --name $PFX-web --network $PFX-net phpbanc-fpm sleep 3600 >/dev/null
docker cp www $PFX-web:/www >/dev/null; docker cp client.php $PFX-web:/client.php >/dev/null; docker cp conf.sh $PFX-web:/conf.sh >/dev/null
docker exec $PFX-web bash /conf.sh $PFX-redis; sleep 1; mkdir -p brut
{ docker exec $PFX-web php -v | head -1; echo "phpredis $(docker exec $PFX-web php -r 'echo phpversion("redis");')"; docker exec $PFX-web nginx -v 2>&1; docker exec $PFX-redis redis-server --version; } | tee brut/versions.txt
docker exec $PFX-web php /client.php "${1:-10}" > brut/serie.json
{ for u in 's.php?m=aucune&ms=0' 's.php?m=verrou&ms=0' 's.php?m=rc&ms=0' 's.php?m=sanscache&ms=0'; do echo "### $u"; docker exec $PFX-web curl -sD - -o /dev/null "http://127.0.0.1:8081/$u" | tr -d '\r' | grep -iE '^(HTTP|set-cookie|expires|cache-control|pragma)' | sed -E 's/(PHPSESSID=)[^;]+/\1<id>/' || true; done; } | tee brut/en-tetes.txt
docker exec $PFX-web cat /tmp/fpm.log 2>/dev/null | grep -i 'session' | sort | uniq -c | head -5 > brut/journal-fpm.txt || true
python3 synthese.py
