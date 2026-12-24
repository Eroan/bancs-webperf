#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Chrome lancé seul, sans fenêtre et sans client DevTools.
set -eu
cd "$(dirname "$0")"; P=navspec; ICI=$PWD; N=${1:-5}; IMAGE=${IMAGE:?chemin d une image jpg}; CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
PIDS=''; menage() { for p in $PIDS; do kill "$p" 2>/dev/null || true; done; docker rm -f $P-lent $P-rapide >/dev/null 2>&1 || true; sleep 1; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp; cp "$IMAGE" .tmp/hero.jpg; cp serveur.mjs .tmp/
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj /CN=localhost -addext subjectAltName=DNS:localhost >/dev/null 2>&1; chmod 644 .tmp/k.pem
SPKI=$(openssl x509 -in .tmp/c.pem -pubkey -noout | openssl pkey -pubin -outform der | openssl dgst -sha256 -binary | openssl base64)
: > brut/reglages.txt; "$CH" --version > brut/versions.txt; docker run --rm node:24-alpine node --version >> brut/versions.txt
for r in "lent 18481 150ms 1600kbit" "rapide 18482 60ms 9mbit"; do set -- $r; mkdir -p .tmp/$1; chmod 777 .tmp/$1
  docker run -d --name $P-$1 -p 127.0.0.1:$2:8443 -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/$1":/s node:24-alpine node /b/serveur.mjs $N >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem delay $3 rate $4 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt
  i=0; until [ -s .tmp/$1/pret ]; do i=$((i+1)); [ $i -lt 30 ] || { echo "ÉCHEC : serveur"; docker logs $P-$1; exit 1; }; sleep 1; done
  "$CH" --headless=new --user-data-dir="$ICI/.tmp/profil-$1" --no-first-run --use-mock-keychain --password-store=basic --window-size=500,900 --ignore-certificate-errors-spki-list="$SPKI" "https://localhost:$2/depart?k=0" >/dev/null 2>&1 & PIDS="$PIDS $!"; done
for r in lent rapide; do i=0; until [ -f .tmp/$r/fini ]; do i=$((i+1)); [ $i -lt ${LIMITE:-1500} ] || { echo "ÉCHEC : $r inachevé"; break; }; sleep 1; done; cp .tmp/$r/mesures.jsonl brut/$r.jsonl; cp .tmp/$r/requetes.jsonl brut/$r-requetes.jsonl; cp .tmp/$r/pret brut/poids.json; done; wc -l brut/*.jsonl
