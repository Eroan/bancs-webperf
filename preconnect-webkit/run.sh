#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=precwk; ICI=$PWD; N=${1:-7}; H=18830
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
export IMAGE; : ${IMAGE:?chemin d un fichier local}; trap menage EXIT; mkdir -p brut .tmp/www .tmp/c .tmp/log; chmod 777 .tmp/log; python3 genere.py .tmp/www; echo ok > .tmp/www/vide.html; cp nginx.conf tiers.js .tmp/
for f in .tmp/www/*.html; do sed -i '' "s/PORT_CLAIR/$((H + 4))/g; s/PORT_H1/$((H + 2))/g; s/PORT_H2/$((H + 3))/g" "$f"; done; gzip -k6 .tmp/www/*.html .tmp/www/*.css
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c/local.pem -days 10 -subj /CN=127.0.0.1 -addext subjectAltName=IP:127.0.0.1 >/dev/null 2>&1; chmod 644 .tmp/k.pem; rm -f brut/*.jsonl brut/*.log
docker run -d --name $P-w -p 127.0.0.1:$H:8443 -p 127.0.0.1:$((H + 1)):8080 -p 127.0.0.1:$((H + 2)):8444 -p 127.0.0.1:$((H + 3)):8445 -p 127.0.0.1:$((H + 4)):8081 -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/www":/www:ro -v "$ICI/.tmp/log":/log -v "$ICI/.tmp/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
docker run -d --name $P-t --network container:$P-w -v "$ICI/.tmp":/b:ro node:24-alpine node /b/tiers.js >/dev/null
docker run --rm --network container:$P-w --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem delay 150ms rate 1600kbit limit 1000; echo \"mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" > brut/reglages.txt; sleep 3
node mesure.mjs $H $N > brut/mesures.jsonl 2> brut/w.err || { cat brut/w.err; exit 1; }
cp .tmp/log/nginx.log brut/nginx.log; { docker exec $P-w nginx -v; cat brut/w.err; } 2>&1 | sort -u | tee brut/versions.txt; rm -f brut/w.err; wc -l brut/mesures.jsonl
