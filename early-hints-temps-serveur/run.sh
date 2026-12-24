#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=ehint; ICI=$PWD; N=${1:-7}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/www; IMAGE=${IMAGE:?photo jpg} POLICE=${POLICE:?police woff2} python3 genere.py .tmp/www; cp serveur.mjs .tmp/; gzip -k6 .tmp/www/*.css
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj /CN=localhost -addext subjectAltName=DNS:localhost >/dev/null 2>&1; chmod 644 .tmp/k.pem
S=$(openssl x509 -in .tmp/c.pem -pubkey -noout | openssl pkey -pubin -outform der | openssl dgst -sha256 -binary | base64)
cp nginx.conf .tmp/nginx.conf; : > brut/reglages.txt; rm -f brut/*.jsonl
srv() { # nom port réseau
  docker run -d --name $P-$1 -p 127.0.0.1:$2:8443 -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run -d --name $P-$1-app --network container:$P-$1 -v "$ICI/.tmp":/b:ro node:24-alpine node /b/serveur.mjs >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
srv lent 18560 "delay 150ms rate 1600kbit"; srv rapide 18561 "delay 60ms rate 9mbit"; srv lentb 18562 "delay 150ms rate 1600kbit"; srv rapideb 18563 "delay 60ms rate 9mbit"; sleep 1
node mesure.mjs lent 18560 18562 $N "$S" > brut/lent.jsonl 2> brut/lent.err & node mesure.mjs rapide 18561 18563 $N "$S" > brut/rapide.jsonl 2> brut/rapide.err & wait
{ docker exec $P-lent nginx -v; cat brut/*.err; } 2>&1 | sort -u | tee brut/versions.txt; rm -f brut/*.err; wc -l brut/*.jsonl
