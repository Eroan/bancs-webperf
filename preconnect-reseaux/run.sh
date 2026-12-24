#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=preco; ICI=$PWD; N=${1:-7}; IMAGE=${IMAGE:?chemin d une image jpg}; POLICE=${POLICE:?chemin d une police woff2}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-lent $P-rapide >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/lent .tmp/rapide
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj /CN=localhost -addext subjectAltName=DNS:localhost >/dev/null 2>&1; chmod 644 .tmp/k.pem
srv() { ${PYTHON:-python3} genere.py .tmp/$1 "$IMAGE" "$POLICE" $2; local ec='' k; for k in 0 1 2 3 4 5 6 7 8; do ec="$ec listen $(($2 + k)) ssl;"; done
  echo "server { $ec http2 on; ssl_certificate /b/c.pem; ssl_certificate_key /b/k.pem; root /b/$1; gzip on; gzip_types text/css; types { text/html html; text/css css; font/woff2 woff2; image/jpeg jpg; } add_header Timing-Allow-Origin *; add_header Access-Control-Allow-Origin *; access_log off; }" > .tmp/$1.conf
  docker run -d --name $P-$1 -p 127.0.0.1:$2-$(($2 + 8)):$2-$(($2 + 8)) -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/$1.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
: > brut/reglages.txt; srv lent 18500 'delay 150ms rate 1600kbit'; srv rapide 18510 'delay 60ms rate 9mbit'; cp .tmp/lent/variantes.json brut/; wc -c < "$POLICE" | tr -d ' ' > brut/police-octets.txt; docker exec $P-lent nginx -v 2> brut/versions.txt
for r in "lent 18500" "rapide 18510"; do set -- $r; node mesure.mjs $1 $2 $N > brut/$1.jsonl 2> brut/$1.err & done; wait; cat brut/*.err | sort -u | tee -a brut/versions.txt; rm -f brut/*.err; wc -l brut/*.jsonl
