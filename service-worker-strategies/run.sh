#!/bin/bash
# run.sh [passages] [passages dans les trois moteurs] : voir PROTOCOLE.md. SEUL=moteurs : ne rejoue que la partie à trois moteurs. IMAGE=<photo locale>. Playwright par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=swstr; ICI=$PWD; N=${1:-9}; M=${2:-7}; export IMAGE; : ${IMAGE:?chemin d un fichier local}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/www; [ "${SEUL:-}" = moteurs ] || rm -f brut/*; python3 genere.py .tmp/www; echo ok > .tmp/www/vide.html
find .tmp/www -name '*.html' -o -name '*.css' -o -name '*.js' | xargs gzip -k6
openssl ecparam -name prime256v1 -genkey -noout -out .tmp/k.pem; chmod 644 .tmp/k.pem; openssl req -x509 -new -key .tmp/k.pem -out .tmp/c.pem -days 10 -subj "/CN=www.a.banc.test" -addext "subjectAltName=DNS:www.a.banc.test" >/dev/null 2>&1
S=$(openssl pkey -in .tmp/k.pem -pubout -outform der | openssl dgst -sha256 -binary | base64); : > brut/reglages.txt
srv() { mkdir .tmp/log-$1; chmod 777 .tmp/log-$1; docker run -d --name $P-$1 -p 127.0.0.1:$2:8443 -p 127.0.0.1:$(($2 + 1)):8080 -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/www":/www:ro -v "$ICI/.tmp/log-$1":/log -v "$ICI/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
srv lent 18840 "delay 150ms rate 1600kbit"; srv rapide 18850 "delay 60ms rate 9mbit"; sleep 2
if [ "${SEUL:-}" != moteurs ]; then node mesure.mjs lent 18840 $N "$S" > brut/lent.jsonl 2> brut/lent.err & a=$!; node mesure.mjs rapide 18850 $N "$S" > brut/rapide.jsonl 2> brut/rapide.err & b=$!
wait $a || { cat brut/lent.err; exit 1; }; wait $b || { cat brut/rapide.err; exit 1; }
for r in lent rapide; do cp .tmp/log-$r/nginx.log brut/$r-nginx.log; done; fi
node moteurs.mjs lent 18841 $M > brut/moteurs-lent.jsonl 2> brut/moteurs-lent.err & a=$!; node moteurs.mjs rapide 18851 $M > brut/moteurs-rapide.jsonl 2> brut/moteurs-rapide.err & b=$!
wait $a || { cat brut/moteurs-lent.err; exit 1; }; wait $b || { cat brut/moteurs-rapide.err; exit 1; }
for r in lent rapide; do n=0; [ "${SEUL:-}" = moteurs ] || n=$(wc -l < brut/$r-nginx.log); tail -n +$((n + 1)) .tmp/log-$r/nginx.log > brut/moteurs-$r-nginx.log; done
{ docker exec $P-lent nginx -v; cat brut/*.err; } 2>&1 | sort -u > .tmp/v.txt; mv .tmp/v.txt brut/versions.txt; rm -f brut/*.err; wc -l brut/*.jsonl
