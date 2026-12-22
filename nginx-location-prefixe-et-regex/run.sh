#!/bin/bash
cd "$(dirname "$0")"
set -u
N=banc-nginx; IMG=${1:-nginx:stable}
docker run --rm $IMG df -h / | tail -1
docker rm -f $N >/dev/null 2>&1
docker create --name $N $IMG >/dev/null
docker cp nginx.conf $N:/etc/nginx/nginx.conf; docker cp commun.inc $N:/srv/commun.inc; docker cp scenario.sh $N:/srv/scenario.sh; docker cp cas.txt $N:/srv/cas.txt
docker start $N >/dev/null; sleep 1
docker exec $N nginx -v; docker exec $N nginx -t; docker exec $N bash /srv/scenario.sh
docker rm -f $N >/dev/null; docker ps -a --filter "name=^banc-" --format '{{.Names}}'
