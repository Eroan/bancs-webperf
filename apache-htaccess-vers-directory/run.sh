#!/bin/bash
cd "$(dirname "$0")"
N=banc-httpd; docker rm -f $N >/dev/null 2>&1; docker run -d --name $N httpd:2.4 sleep 120 >/dev/null; docker cp vhost.inc $N:/tmp/; docker cp scenario.sh $N:/tmp/; docker exec $N bash /tmp/scenario.sh; docker logs $N 2>&1 | tail -3; docker rm -f $N >/dev/null
