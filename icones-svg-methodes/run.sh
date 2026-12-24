#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=icosvg; ICI=$PWD; N=${1:-7}; ICONES=${ICONES:?chemin de la police Phosphor regular woff2}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-lent $P-rapide >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/www; ${PYTHON:-python3} genere.py .tmp/www "$ICONES"; gzip -k6 .tmp/www/*.html .tmp/www/*.svg .tmp/www/i/*.svg; cp .tmp/www/variantes.json brut/
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj /CN=localhost -addext subjectAltName=DNS:localhost >/dev/null 2>&1; chmod 644 .tmp/k.pem
echo 'server { listen 8443 ssl; http2 on; ssl_certificate /b/c.pem; ssl_certificate_key /b/k.pem; root /b/www; gzip_static on; types { text/html html; image/svg+xml svg; font/woff2 woff2; } location ~ \.(svg|woff2)$ { add_header Cache-Control "public, max-age=31536000, immutable"; } location / { add_header Cache-Control no-cache; } access_log off; }' > .tmp/nginx.conf; : > brut/reglages.txt
srv() { docker run -d --name $P-$1 -p 127.0.0.1:$2:8443 -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
srv lent 18551 'delay 150ms rate 1600kbit'; srv rapide 18552 'delay 60ms rate 9mbit'; docker exec $P-lent nginx -v 2> brut/versions.txt
for r in "lent 18551" "rapide 18552"; do set -- $r; node mesure.mjs $1 $2 $N 4 > brut/$1.jsonl 2> brut/$1.err & done; wait; cat brut/*.err | sort -u | tee -a brut/versions.txt; rm -f brut/*.err; wc -l brut/*.jsonl
