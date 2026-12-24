#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=prioserv; ICI=$PWD; N=${1:-7}; IMAGE=${IMAGE:?chemin d une image jpg}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/www; python3 genere.py .tmp/www "$IMAGE"; gzip -k6 .tmp/www/*.js .tmp/www/*.html .tmp/www/*.css
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj /CN=localhost -addext subjectAltName=DNS:localhost >/dev/null 2>&1; chmod 644 .tmp/k.pem
S=$(openssl x509 -in .tmp/c.pem -pubkey -noout | openssl pkey -pubin -outform der | openssl dgst -sha256 -binary | base64)
echo 'server { listen 8443 ssl; http2 on; ssl_certificate /b/c.pem; ssl_certificate_key /b/k.pem; root /b/www; gzip_static on; types { text/html html; text/css css; text/javascript js; image/jpeg jpg; } access_log off; }' > .tmp/nginx.conf
for v in "h1 h2" "h1 h2 h3"; do printf '{\n admin off\n auto_https disable_redirects\n servers {\n  protocols %s\n }\n}\nhttps://localhost:8443 {\n tls /b/c.pem /b/k.pem\n root * /b/www\n file_server {\n  precompressed gzip\n }\n}\n' "$v" > ".tmp/caddy-$(echo $v | awk '{print $NF}')"; done
: > brut/reglages.txt; rm -f brut/*.jsonl
srv() { # nom port image conf cible réseau
  docker run -d --name $P-$1 -p 127.0.0.1:$2:8443/tcp -p 127.0.0.1:$2:8443/udp -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/$4":$5:ro $3 >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $6 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
p=18530; NG=/etc/nginx/conf.d/default.conf; CD=/etc/caddy/Caddyfile
for x in "lent delay 150ms rate 1600kbit" "rapide delay 60ms rate 9mbit"; do r=${x%% *}; q=${x#* }
  srv $r-n130 $((p + 1)) nginx:1.30.9 nginx.conf $NG "$q"; srv $r-n131 $((p + 2)) nginx:1.31.11 nginx.conf $NG "$q"; srv $r-c2 $((p + 3)) caddy:2.11.7 caddy-h2 $CD "$q"; srv $r-c3 $((p + 4)) caddy:2.11.7 caddy-h3 $CD "$q"
  sleep 1; node mesure.mjs $r $N "$S" nginx-1.30.9:$((p + 1)):h2 nginx-1.31.11:$((p + 2)):h2 caddy-h2:$((p + 3)):h2 caddy-h3:$((p + 4)):h3 > brut/$r.jsonl 2> brut/$r.err & p=$((p + 10)); done; wait
{ docker exec $P-lent-n130 nginx -v; docker exec $P-lent-n131 nginx -v; docker exec $P-lent-c2 caddy version | sed 's/ .*//;s/^/caddy /'; cat brut/*.err; } 2>&1 | sort -u | tee brut/versions.txt; rm -f brut/*.err; wc -l brut/*.jsonl
