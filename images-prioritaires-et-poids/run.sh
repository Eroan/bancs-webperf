#!/bin/bash
# [SEULES=v1,v2 SUFFIXE=-complement] run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=imgprio; ICI=$PWD; N=${1:-7}; IMAGE=${IMAGE:?chemin d une image jpg}; CPU=1
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-lent $P-rapide >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/www; ${PYTHON:-python3} genere.py .tmp/www "$IMAGE"; gzip -k6 .tmp/www/*.js .tmp/www/*.html .tmp/www/*.css; cp .tmp/www/variantes.json brut/
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj /CN=localhost -addext subjectAltName=DNS:localhost >/dev/null 2>&1; chmod 644 .tmp/k.pem
srv() { docker run -d --name $P-$1 -p 127.0.0.1:$2:8443 -v "$ICI/.tmp":/b:ro -v "$ICI/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
: > brut/reglages.txt; srv lent 18473 'delay 150ms rate 1600kbit'; srv rapide 18474 'delay 60ms rate 9mbit'; docker exec $P-lent nginx -v 2> brut/versions.txt
for r in "lent 18473" "rapide 18474"; do set -- $r; node mesure.mjs $1 $2 $N $CPU > brut/$1${SUFFIXE:-}.jsonl 2> brut/$1.err & done; wait; cat brut/*.err | sort -u | tee -a brut/versions.txt; rm -f brut/*.err; wc -l brut/*.jsonl
