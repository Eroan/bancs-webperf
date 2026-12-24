#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=fichiersbanc; ICI=$PWD; N=${1:-7}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { for c in h1 h2 h3 h2p h3p; do docker rm -f $P-$c >/dev/null 2>&1 || true; done; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/www; python3 genere.py .tmp/www > brut/tailles.txt; gzip -k6 .tmp/www/*.js .tmp/www/*.html
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj /CN=localhost -addext subjectAltName=DNS:localhost >/dev/null 2>&1; chmod 644 .tmp/k.pem
S=$(openssl x509 -in .tmp/c.pem -pubkey -noout | openssl pkey -pubin -outform der | openssl dgst -sha256 -binary | base64)
srv() { # nom port h2 h3 netem
  sed "s/@H2@/$3/;s/@H3@/$4/;s/@PORT@/$2/" nginx.conf > .tmp/$1.conf
  docker run -d --name $P-$1 -p 127.0.0.1:$2:8443/tcp -p 127.0.0.1:$2:8443/udp -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/$1.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $5; echo \"$1 : \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
: > brut/reglages.txt; L='delay 50ms rate 10mbit limit 1000'
srv h1 18441 off off "$L"; srv h2 18442 on off "$L"; srv h3 18443 off on "$L"; srv h2p 18444 on off "$L loss 1%"; srv h3p 18445 off on "$L loss 1%"; cat brut/reglages.txt; docker exec $P-h1 nginx -v 2>&1 | tee brut/versions.txt
m() { node mesure.mjs $1 $2 $3 $N "$S" > brut/$1.jsonl 2> brut/$1.err || { echo "échec $1"; head -3 brut/$1.err; }; }
m h1 18441 http/1.1 & m h2 18442 h2 & m h3 18443 h3 & m h2p 18444 h2 & m h3p 18445 h3 & wait; find brut -name '*.err' -empty -delete; wc -l brut/*.jsonl
