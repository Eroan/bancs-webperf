#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=cachev; ICI=$PWD; N=${1:-9}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
export IMAGE; : ${IMAGE:?chemin d un fichier local}; trap menage EXIT; mkdir -p brut .tmp/g .tmp/www; python3 genere.py .tmp/g
for c in un-an immutable revalide sans-validateur no-store sans-en-tete-ancien; do cp -R .tmp/g .tmp/www/$c; done; echo ok > .tmp/www/vide.html
find .tmp/www -name '*.html' -o -name '*.css' -o -name '*.js' | xargs gzip -k6
# sans Cache-Control, la durée se déduit de l'âge du fichier : 200 jours
find .tmp/www -type f | xargs touch -t "$(date -v-200d +%Y%m%d%H%M)";
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj "/CN=www.banc.test" -addext "subjectAltName=DNS:www.banc.test" >/dev/null 2>&1; chmod 644 .tmp/k.pem
S=$(openssl pkey -in .tmp/k.pem -pubout -outform der | openssl dgst -sha256 -binary | base64); : > brut/reglages.txt
srv() { mkdir .tmp/log-$1; chmod 777 .tmp/log-$1
  docker run -d --name $P-$1 -p 127.0.0.1:$2:8443 -p 127.0.0.1:$(($2 + 50)):8080 -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/www":/www:ro -v "$ICI/.tmp/log-$1":/log -v "$ICI/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null; [ -z "$3" ] || docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
srv rapide 18821 ""; sleep 2; node moteurs.mjs 18871 > brut/moteurs.jsonl 2> brut/moteurs.err || { cat brut/moteurs.err; exit 1; }; docker rm -f $P-rapide >/dev/null; rm -rf .tmp/log-rapide
srv lent 18820 "delay 150ms rate 1600kbit"; srv rapide 18821 "delay 60ms rate 9mbit"; sleep 3
node mesure.mjs lent 18820 $N "$S" > brut/lent.jsonl 2> brut/lent.err & a=$!; node mesure.mjs rapide 18821 $N "$S" > brut/rapide.jsonl 2> brut/rapide.err & b=$!
wait $a || { cat brut/lent.err; exit 1; }; wait $b || { cat brut/rapide.err; exit 1; }
{ docker exec $P-lent nginx -v; cat brut/*.err; } 2>&1 | sort -u | tee brut/versions.txt; rm -f brut/*.err; wc -l brut/*.jsonl
