N=edl-coord-nginx; docker rm -f $N >/dev/null 2>&1;
docker create --name $N nginx:stable >/dev/null; docker cp nginx.conf $N:/etc/nginx/nginx.conf; for f in commun.inc regex.inc scenario.sh; do docker cp $f $N:/srv/$f; done
docker start $N >/dev/null; sleep 1; docker exec $N nginx -v; docker exec $N nginx -t; docker exec $N bash /srv/scenario.sh; docker rm -f $N >/dev/null; docker ps -a --filter name=^edl-coord- --format '{{.Names}}'
