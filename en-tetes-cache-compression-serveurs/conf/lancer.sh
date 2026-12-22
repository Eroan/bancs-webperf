#!/bin/bash
# Démarre les conteneurs du banc ; ports publiés sur 127.0.0.1 seulement. Usage : bash conf/lancer.sh [arret]
P=edl-http-cache-compression-; H="$(cd "$(dirname "$0")/.." && pwd)"; T="${TMPDIR:-/tmp}/banc-ecs"; 
arret(){ for n in $(docker ps -aq --filter "name=^$P"); do docker rm -f "$n" >/dev/null; done; docker network rm "${P}net" >/dev/null 2>&1; }
arret; [ "$1" = arret ] && exit 0
set -e
mkdir -p "$T"; [ -f "$T/c.pem" ] || openssl req -x509 -newkey rsa:2048 -nodes -days 30 -subj /CN=banc.test -keyout "$T/k.pem" -out "$T/c.pem" 2>/dev/null
rm -rf "$T/www"; cp -R "$H/www" "$T/www"
for c in "$H"/conf/htaccess/*; do n=$(basename "$c"); mkdir -p "$T/www/cas/$n"; cp "$H"/www/*.* "$T/www/cas/$n/"; rm -f "$T/www/cas/$n"/*.cgi; cp "$c" "$T/www/cas/$n/.htaccess"; done
mkdir -p "$T/www/hint-htaccess"; cp "$H/www/lent.cgi" "$T/www/hint-htaccess/"; echo 'H2EarlyHint Link "</app.css>; rel=preload; as=style"' > "$T/www/hint-htaccess/.htaccess"
chmod -R a+rX "$T/www"; chmod a+r "$T"/*.pem
docker network create "${P}net" >/dev/null
r(){ n=$1; shift; docker run -d --name "$P$n" --network "${P}net" --network-alias "$n" "$@" >/dev/null; }
V="-v $T/www:/www:ro -v $H/conf:/conf:ro -v $T/c.pem:/tmp/c.pem:ro -v $T/k.pem:/tmp/k.pem:ro"
r amont $V node:24-slim node /conf/amont.mjs
r apache $V -p 127.0.0.1:18080:80 -p 127.0.0.1:18443:443 -p 127.0.0.1:18444:444 httpd:2.4.71 httpd-foreground -f /conf/httpd.conf
docker build -q -t "${P}nginx-debian" -f "$H/conf/Dockerfile.nginx" "$H/conf" >/dev/null
r nginxbr $V -v "$H/conf/nginx-compression.conf:/etc/nginx/conf.d/banc.conf:ro" -p 127.0.0.1:18181-18187:81-87 "${P}nginx-debian"
for v in 1.30.6 1.31.11; do x=$([ $v = 1.30.6 ] && echo 0 || echo 1)
r "nginx$v" $V -v "$H/conf/nginx-cache.conf:/etc/nginx/conf.d/cache.conf:ro" -v "$H/conf/nginx-cache-herite.conf:/etc/nginx/conf.d/cacheh.conf:ro" -v "$H/conf/nginx-hints.conf:/etc/nginx/conf.d/hints.conf:ro" \
  -p 127.0.0.1:18${x}91-18${x}96:91-96 -p 127.0.0.1:19${x}43-19${x}45:443-445 "nginx:$v"; done
r caddy $V -p 127.0.0.1:19500:443 caddy:2.11.7 caddy run --config /conf/Caddyfile --adapter caddyfile
r frankenphp $V -p 127.0.0.1:19501:443 dunglas/frankenphp:1-php8.5 frankenphp run --config /conf/Caddyfile.frankenphp --adapter caddyfile
r ols -v "$T/www:/var/www/vhosts/localhost/html" -p 127.0.0.1:18090:80 litespeedtech/openlitespeed:1.9.6-lsphp84
sleep 6; docker ps -a --filter "name=^$P" --format '{{.Names}} {{.Status}}'
