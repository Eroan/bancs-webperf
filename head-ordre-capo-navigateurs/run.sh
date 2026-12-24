#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. CAS=page,page bash run.sh : série complémentaire sur le réseau lent. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=caponav; ICI=$PWD; N=${1:-7}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
export IMAGE POLICE; : ${IMAGE:?chemin d un fichier local}; : ${POLICE:?chemin d un fichier local}; trap menage EXIT; mkdir -p brut .tmp/www; python3 genere.py .tmp/www; echo ok > .tmp/www/vide.html
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj /CN=127.0.0.1 -addext subjectAltName=IP:127.0.0.1 >/dev/null 2>&1; chmod 644 .tmp/k.pem
S=$(openssl x509 -in .tmp/c.pem -pubkey -noout | openssl pkey -pubin -outform der | openssl dgst -sha256 -binary | base64)
cp nginx.conf tiers.js .tmp/; : > brut/reglages.txt; X=${CAS:+-complement}; if [ -n "$X" ]; then RS=lent; rm -f brut/*-complement*; else RS='lent rapide'; rm -f brut/*.jsonl brut/*.log; fi
srv() { # moteur réseau port netem
  local n=$P-$1-$2 w=.tmp/www-$1-$2 l=.tmp/log-$1-$2; cp -R .tmp/www $w; mkdir $l; chmod 777 $l; find $w -name '*.html' | while IFS= read -r f; do sed -i '' "s#TIERS#https://127.0.0.1:$(($3 + 50))#g" "$f"; done; find $w -name "*.html" -o -name "*.css" -o -name "*.js" | xargs gzip -k6
  docker run -d --name $n -p 127.0.0.1:$3:8443 -p 127.0.0.1:$(($3 + 50)):8444 -v "$ICI/.tmp":/b:ro -v "$ICI/$w":/www:ro -v "$ICI/$l":/log -v "$ICI/.tmp/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run -d --name $n-tiers --network container:$n -v "$ICI/.tmp":/b:ro -v "$ICI/$l":/log node:24-alpine node /b/tiers.js >/dev/null
  docker run --rm --network container:$n --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $4 limit 1000; echo \"$1 $2 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
i=0; for m in chrome firefox webkit; do srv $m lent $((18700 + i)) "delay 150ms rate 1600kbit"; srv $m rapide $((18710 + i)) "delay 60ms rate 9mbit"; i=$((i + 1)); done; sleep 3
for r in $RS; do i=0; q=18700; [ $r = rapide ] && q=18710; E=''; for m in chrome firefox webkit; do node mesure.mjs $m $r $((q + i)) $N "$S" > brut/$m-$r$X.jsonl 2> brut/$m-$r.err & E="$E $!"; i=$((i + 1)); done; for e in $E; do wait $e || { cat brut/*.err; exit 1; }; done; done
for m in chrome firefox webkit; do for r in $RS; do cp .tmp/log-$m-$r/nginx.log brut/$m-$r$X-nginx.log; done; done
[ -n "$X" ] || node preconnect.mjs 5 > brut/preconnect.jsonl
{ docker exec $P-chrome-lent nginx -v; cat brut/*.err; } 2>&1 | sort -u | tee brut/versions.txt; rm -f brut/*.err; wc -l brut/*.jsonl
