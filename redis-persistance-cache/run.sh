#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=persbanc; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-r >/dev/null 2>&1 || true; docker volume rm $P-v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; : > brut/mesures.jsonl; docker network create $P-net >/dev/null
d() { docker run --rm --network $P-net -v "$ICI":/b:ro phpbanc-fpm php "$@"; }
docker run --rm redis:8 sh -c 'redis-server --port 6399 --daemonize yes >/dev/null; sleep .5; redis-cli -p 6399 config get save; redis-cli -p 6399 config get appendonly; redis-cli -p 6399 config get appendfsync; redis-cli -p 6399 config get stop-writes-on-bgsave-error' > brut/defauts.txt
cas() { # nom, clés, options redis
  n=$1; k=$2; shift 2; docker volume create $P-v >/dev/null; docker run -d --name $P-r --network $P-net -v $P-v:/data redis:8 redis-server "$@" >/dev/null; sleep .5; d /b/remplit.php $P-r $k >/dev/null
  i=0; while [ "$(docker exec $P-r redis-cli info persistence | tr -d '\r' | grep -cE '^(rdb_bgsave_in_progress|aof_rewrite_in_progress):1')" != 0 ]; do sleep .5; i=$((i+1)); [ $i -lt 40 ]; done
  d /b/charge.php $P-r $n | sed "s/^{/{\"taille\":$k,/" >> brut/mesures.jsonl
  a=$(date +%s); docker rm -f $P-r >/dev/null; docker volume rm $P-v >/dev/null; }
for k in 25000 250000; do cas aucune $k --save ''; cas bgsave $k --save ''; cas aof-everysec $k --save '' --appendonly yes; cas aof-always $k --save '' --appendonly yes --appendfsync always; done; cat brut/mesures.jsonl
