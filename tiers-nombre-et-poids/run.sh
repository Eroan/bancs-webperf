#!/bin/bash
# run.sh [passages] [passages dans les trois moteurs] : voir PROTOCOLE.md. SEUL=moteurs : ne rejoue que la partie à trois moteurs. FILE=100 CAS="page page" bash run.sh : série complémentaire, file du réseau plus courte, Chrome seul. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=tiersn; ICI=$PWD; N=${1:-7}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
export IMAGE POLICE; : ${IMAGE:?chemin d un fichier local}; : ${POLICE:=}; trap menage EXIT; mkdir -p brut .tmp/www .tmp/c; python3 genere.py .tmp/www; echo ok > .tmp/www/vide.html
[ -f .tmp/www/tailles.json ] && cp .tmp/www/tailles.json brut/
openssl ecparam -name prime256v1 -genkey -noout -out .tmp/k.pem; chmod 644 .tmp/k.pem
cert() { openssl req -x509 -new -key .tmp/k.pem -out ".tmp/c/$1.pem" -days 10 -subj "/CN=$1" -addext "subjectAltName=$2" >/dev/null 2>&1; }
cert www.a DNS:www.a.banc.test; for i in $(seq 0 29); do cert t$i.banc.test DNS:t$i.banc.test; done
S=$(openssl pkey -in .tmp/k.pem -pubout -outform der | openssl dgst -sha256 -binary | base64)
X=${FILE:+file$FILE-}; if [ -n "$X" ]; then rm -f brut/$X*; elif [ "${SEUL:-}" != moteurs ]; then rm -f brut/*.jsonl brut/*.log; fi; : > brut/${X}reglages.txt
srv() { # nom port netem
  mkdir .tmp/log-$1; chmod 777 .tmp/log-$1; cp -R .tmp/www .tmp/www-$1; sed "s/HTTPS_PORT/$2/g; s/HTTP_PORT/$(($2 + 50))/g" nginx.conf > .tmp/nginx-$1.conf
  find .tmp/www-$1 -name '*.html' | while IFS= read -r f; do sed -i '' "s/HTTPS_PORT/$2/g; s/HTTP_PORT/$(($2 + 50))/g" "$f"; done
  mkdir .tmp/www-$1/p; for f in .tmp/www-$1/*.html; do perl -pe "s#https://t(\\d+)\\.banc\\.test:\\d+/#'https://127.0.0.1:'.($2 * 1 + 100 + \$1).'/'#ge" "$f" > ".tmp/www-$1/p/${f##*/}"; done
  find .tmp/www-$1 -name "*.html" -o -name "*.css" -o -name "*.js" | xargs gzip -k6
  docker run -d --name $P-$1 -p 127.0.0.1:$2:8443 -p 127.0.0.1:$(($2 + 100))-$(($2 + 109)):8500-8509 -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/www-$1":/www:ro -v "$ICI/.tmp/log-$1":/log -v "$ICI/.tmp/nginx-$1.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit ${FILE:-1000}; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/${X}reglages.txt; }
srv lent 18810 "delay 150ms rate 1600kbit"; srv rapide 19010 "delay 60ms rate 9mbit"; sleep 3
if [ "${SEUL:-}" != moteurs ]; then node mesure.mjs lent 18810 $N "$S" > brut/${X}lent.jsonl 2> brut/lent.err & a=$!; node mesure.mjs rapide 19010 $N "$S" > brut/${X}rapide.jsonl 2> brut/rapide.err & b=$!
wait $a || { cat brut/lent.err; exit 1; }; wait $b || { cat brut/rapide.err; exit 1; }; fi
[ -z "$X" ] || { rm -f brut/*.err; wc -l brut/$X*.jsonl; exit 0; }
M=${2:-$N}; node moteurs.mjs lent 18810 $M "$S" > brut/moteurs-lent.jsonl 2> brut/moteurs-lent.err & a=$!; node moteurs.mjs rapide 19010 $M "$S" > brut/moteurs-rapide.jsonl 2> brut/moteurs-rapide.err & b=$!
wait $a || { cat brut/moteurs-lent.err; exit 1; }; wait $b || { cat brut/moteurs-rapide.err; exit 1; }
[ "${SEUL:-}" = moteurs ] || for r in lent rapide; do cp .tmp/log-$r/nginx.log brut/$r-nginx.log; done
{ docker exec $P-lent nginx -v; cat brut/*.err; [ "${SEUL:-}" != moteurs ] || cat brut/versions.txt; } 2>&1 | sort -u > .tmp/versions.txt; mv .tmp/versions.txt brut/versions.txt; cat brut/versions.txt; rm -f brut/*.err; wc -l brut/*.jsonl
