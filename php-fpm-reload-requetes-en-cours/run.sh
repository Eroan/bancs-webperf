#!/bin/bash
cd "$(dirname "$0")"
N=banc-fpm; docker rm -f $N >/dev/null 2>&1
docker run -d --name $N debian:trixie sleep 600 >/dev/null; docker cp scenario.sh $N:/root/scenario.sh
docker exec $N bash /root/scenario.sh; docker rm -f $N >/dev/null
