#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; PFX=ckbanc; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$PFX-" | xargs docker rm -f >/dev/null 2>&1 || true; docker network rm $PFX-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/www; echo ok > .tmp/www/i.txt; docker network create $PFX-net >/dev/null
openssl req -x509 -newkey rsa:2048 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 2 -subj /CN=banc >/dev/null 2>&1; chmod 644 .tmp/k.pem
ngx() { printf 'log_format p "$request_uri|$server_protocol|$request_length|$status";\naccess_log /tmp/p.log p;\n%s\nserver { listen 80; listen 443 ssl; http2 on; ssl_certificate /b/c.pem; ssl_certificate_key /b/k.pem; root /b/www; }\n' "$1" > ".tmp/$2.conf"; docker run -d --name "$PFX-$2" -p 127.0.0.1::80 -p 127.0.0.1::443 --network $PFX-net -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/$2.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null; }
ngx '' nginx; ngx 'large_client_header_buffers 4 32k;' nginx32
docker run -d --name $PFX-apache --network $PFX-net -v "$ICI/.tmp/www":/usr/local/apache2/htdocs:ro httpd:2.4.71 >/dev/null
docker run -d --name $PFX-apache32 --network $PFX-net -v "$ICI/.tmp/www":/usr/local/apache2/htdocs:ro httpd:2.4.71 sh -c 'echo "LimitRequestFieldSize 32768" >> conf/httpd.conf; httpd-foreground' >/dev/null
docker run -d --name $PFX-ols --network $PFX-net litespeedtech/openlitespeed:1.9.6-lsphp84 >/dev/null
docker run -d --name $PFX-caddy --network $PFX-net -v "$ICI/.tmp/www":/srv:ro caddy:2.11.7 caddy file-server --root /srv --listen :80 >/dev/null
docker run -d --name $PFX-node --network $PFX-net node:24-slim node -e 'require("http").createServer((q,r)=>r.end("ok")).listen(80)' >/dev/null
docker run -d --name $PFX-client --network $PFX-net --cap-add NET_ADMIN phpbanc-fpm sleep 3600 >/dev/null; sleep 5
docker cp .tmp/www/i.txt $PFX-ols:/var/www/vhosts/localhost/html/i.txt >/dev/null
docker cp poids.sh $PFX-client:/p.sh >/dev/null
k=0; s() { k=$((k+1)); local n=$k; docker run --rm --network $PFX-net -v "$ICI/sonde.sh":/s.sh:ro phpbanc-fpm bash /s.sh "$@" > ".tmp/l$n" & }
{ s 'nginx 1.30.9, HTTP/1.1' http://$PFX-nginx/i.txt; s 'nginx 1.30.9, HTTP/2' https://$PFX-nginx/i.txt -k --http2; s 'nginx, `large_client_header_buffers 4 32k`, HTTP/1.1' http://$PFX-nginx32/i.txt; s 'nginx, `large_client_header_buffers 4 32k`, HTTP/2' https://$PFX-nginx32/i.txt -k --http2
  s 'Apache 2.4.71' http://$PFX-apache/i.txt; s 'Apache, `LimitRequestFieldSize 32768`' http://$PFX-apache32/i.txt; s 'OpenLiteSpeed 1.9.6' http://$PFX-ols/i.txt; s 'Caddy 2.11.7' http://$PFX-caddy/i.txt; s 'Node 24' http://$PFX-node/; wait; }; for i in 1 2 3 4 5 6 7 8 9; do cat .tmp/l$i; done | tee brut/limites.tsv
port() { docker port $PFX-nginx $1 | head -1 | sed 's/.*://'; }
node navigateur.mjs $(port 80) $(port 443) | tee brut/navigateur.tsv; docker exec $PFX-nginx cat /tmp/p.log | grep 'm=' > brut/navigateur-journal.txt
docker cp morceaux.mjs $PFX-node:/m.mjs >/dev/null; docker exec $PFX-node node /m.mjs $PFX-nginx32 | tee brut/morceaux.tsv
docker exec $PFX-client bash /p.sh $PFX-nginx32 | tee brut/poids.tsv
