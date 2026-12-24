#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=redir; ICI=$PWD; N=${1:-9}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
export IMAGE POLICE; : ${IMAGE:?chemin d un fichier local}; : ${POLICE:=}; trap menage EXIT; mkdir -p brut .tmp/www .tmp/c; python3 genere.py .tmp/www; echo ok > .tmp/www/vide.html
[ -f .tmp/www/tailles.json ] && cp .tmp/www/tailles.json brut/
openssl ecparam -name prime256v1 -genkey -noout -out .tmp/k.pem; chmod 644 .tmp/k.pem
cert() { openssl req -x509 -new -key .tmp/k.pem -out ".tmp/c/$1.pem" -days 10 -subj "/CN=$1" -addext "subjectAltName=$2" >/dev/null 2>&1; }
cert www.a DNS:www.a.banc.test; cert a DNS:a.banc.test; cert commun DNS:c.banc.test,DNS:www.c.banc.test
S=$(openssl pkey -in .tmp/k.pem -pubout -outform der | openssl dgst -sha256 -binary | base64)
rm -f brut/*.jsonl brut/*.log; : > brut/reglages.txt
srv() { # nom port netem
  mkdir .tmp/log-$1; chmod 777 .tmp/log-$1; cp -R .tmp/www .tmp/www-$1; sed "s/HTTPS_PORT/$2/g; s/HTTP_PORT/$(($2 + 50))/g" nginx.conf > .tmp/nginx-$1.conf
  find .tmp/www-$1 -name '*.html' | while IFS= read -r f; do sed -i '' "s/HTTPS_PORT/$2/g; s/HTTP_PORT/$(($2 + 50))/g" "$f"; done
  find .tmp/www-$1 -name "*.html" -o -name "*.css" -o -name "*.js" | xargs gzip -k6
  docker run -d --name $P-$1 -p 127.0.0.1:$2:8443 -p 127.0.0.1:$(($2 + 50)):8080 -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/www-$1":/www:ro -v "$ICI/.tmp/log-$1":/log -v "$ICI/.tmp/nginx-$1.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
srv lent 18800 "delay 150ms rate 1600kbit"; srv rapide 18801 "delay 60ms rate 9mbit"; sleep 3
node mesure.mjs lent 18800 $N "$S" > brut/lent.jsonl 2> brut/lent.err & a=$!; node mesure.mjs rapide 18801 $N "$S" > brut/rapide.jsonl 2> brut/rapide.err & b=$!
wait $a || { cat brut/lent.err; exit 1; }; wait $b || { cat brut/rapide.err; exit 1; }
for r in lent rapide; do cp .tmp/log-$r/nginx.log brut/$r-nginx.log; done
{ docker exec $P-lent nginx -v; cat brut/*.err; } 2>&1 | sort -u | tee brut/versions.txt; rm -f brut/*.err; wc -l brut/*.jsonl
