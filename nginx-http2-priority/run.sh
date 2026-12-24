#!/bin/bash
# run.sh [passages] : trois serveurs en parallèle, un réseau par serveur. Voir PROTOCOLE.md.
set -u
cd "$(dirname "$0")"; B="$PWD"; P="${1:-10}"; mkdir -p www tls brut
[ -s www/a.bin ] || { head -c 8388608 /dev/urandom > www/a.bin; head -c 8388608 /dev/urandom > www/b.bin; echo banc-h2prio > www/__banc; }
[ -s tls/k.pem ] || openssl req -x509 -newkey rsa:2048 -nodes -keyout tls/k.pem -out tls/c.pem -days 30 -subj "/CN=srv" >/dev/null 2>&1
serveur() {
  local V="$1" N="h2prio-$(echo "$1" | tr . -)" O="brut/$1.txt"
  docker rm -f "$N-srv" "$N-curl" "$N-node" >/dev/null 2>&1; docker network rm "$N" >/dev/null 2>&1; docker network create "$N" >/dev/null
  docker run -d --name "$N-srv" --network "$N" --network-alias srv --cap-add NET_ADMIN -v "$B":/b:ro -v "$B/site.conf":/etc/nginx/conf.d/default.conf:ro "nginx:$V" >/dev/null
  docker run -d --name "$N-curl" --network "$N" -v "$B":/b:ro debian:trixie sleep 1800 >/dev/null
  docker run -d --name "$N-node" --network "$N" -v "$B":/b:ro node:24-slim sleep 1800 >/dev/null
  docker exec "$N-srv" sh -c 'apt-get update -qq >/dev/null 2>&1; apt-get install -y -qq iproute2 >/dev/null 2>&1; ip link set dev eth0 mtu 1500; tc qdisc add dev eth0 root netem rate 80mbit'
  docker exec "$N-curl" sh -c 'apt-get update -qq >/dev/null 2>&1; apt-get install -y -qq curl >/dev/null 2>&1'
  { echo "# $(docker exec "$N-srv" nginx -v 2>&1) ; $(docker exec "$N-srv" tc qdisc show dev eth0 | head -1) ; $(docker exec "$N-curl" curl -V | head -1 | cut -d' ' -f1-2) ; node $(docker exec "$N-node" node -v) ; témoin $(docker exec "$N-curl" curl -sk --http2 https://srv/__banc)"
    for cas in "u=5|u=1" "u=1|u=5" "u=3|u=3"; do a="${cas%%|*}"; b="${cas##*|}"
      docker exec "$N-curl" sh /b/client-curl.sh "$a" "$b" "$P" | sed "s/^/curl|$cas| /"
      docker exec "$N-node" node /b/client-node.mjs "$a" "$b" "$P" 6291456 | sed "s/^/node-6Mio|$cas| /"
      docker exec "$N-node" node /b/client-node.mjs "$a" "$b" "$P" 65535 | sed "s/^/node-64Kio|$cas| /"
      docker exec "$N-node" node /b/client-node.mjs "$a" "$b" "$P" 6291456 200 | sed "s/^/node-6Mio-b-tardif|$cas| /"
    done
    docker exec "$N-srv" sh -c 'cut -d" " -f1,2 /tmp/prio.log | sort | uniq -c' | sed 's/^/# journal /'; } > "$O" 2>&1
  docker rm -f "$N-srv" "$N-curl" "$N-node" >/dev/null; docker network rm "$N" >/dev/null
}
for v in 1.30.9 1.31.9 1.31.11; do serveur "$v" & done; wait
python3 synthese.py
