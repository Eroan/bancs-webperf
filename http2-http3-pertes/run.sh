#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=h23pertes; ICI=$PWD; N=${1:-20}; IMAGE=${IMAGE:?chemin d une image jpg}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/www; python3 genere.py .tmp/www "$IMAGE"; gzip -k6 .tmp/www/*.js .tmp/www/*.html .tmp/www/*.css
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj /CN=localhost -addext subjectAltName=DNS:localhost >/dev/null 2>&1; chmod 644 .tmp/k.pem
S=$(openssl x509 -in .tmp/c.pem -pubkey -noout | openssl pkey -pubin -outform der | openssl dgst -sha256 -binary | base64)
: > brut/reglages.txt; rm -f brut/*.jsonl
printf '{\n admin off\n auto_https disable_redirects\n}\nhttps://localhost:8443 {\n tls /b/c.pem /b/k.pem\n root * /b/www\n file_server {\n  precompressed gzip\n }\n}\n' > .tmp/Caddyfile
docker network create $P-net >/dev/null; G=$(docker network inspect -f '{{(index .IPAM.Config 0).Gateway}}' $P-net)
# chaque serveur répond par son propre routeur, qui porte seul le retard, le débit et la perte : posés sur le serveur, ils agissent sur des paquets groupés (GSO)
srv() { docker run -d --name $P-$1 --network $P-net -p 127.0.0.1:$2:8443/tcp -p 127.0.0.1:$2:8443/udp -v "$ICI/.tmp":/b:ro -v "$4":$5:ro $6 >/dev/null
  docker run -d --name $P-$1-r --network $P-net --sysctl net.ipv4.ip_forward=1 --sysctl net.ipv4.conf.all.send_redirects=0 --sysctl net.ipv4.conf.default.send_redirects=0 --cap-add NET_ADMIN --entrypoint sleep phpbanc-fpm 7200 >/dev/null; R=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' $P-$1-r)
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off tx-udp-segmentation off; ip route add $G/32 via $R; ip route replace default via $R"
  docker exec $P-$1-r bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off gro off tx-udp-segmentation off; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
port=18520; L=''
for x in "lent delay 150ms rate 1600kbit" "rapide delay 60ms rate 9mbit"; do r=${x%% *}; q=${x#* }; for l in 0 1 3; do port=$((port + 1)); n="$q$([ $l = 0 ] || echo " loss $l%")"; srv $r-$l $port "$n" "$ICI/nginx.conf" /etc/nginx/conf.d/default.conf nginx:1.30.9; srv $r-$l-c $((port + 100)) "$n" "$ICI/.tmp/Caddyfile" /etc/caddy/Caddyfile caddy:2.11.7; L="$L $r:$l:$port"; done; done
for x in $L; do IFS=: read -r r l p <<< "$x"; node mesure.mjs $r $l $p $N "$S" > brut/$r-$l.jsonl 2> brut/$r-$l.err & done; wait
{ docker exec $P-lent-0 nginx -v 2>&1; docker exec $P-lent-0-c caddy version | sed 's/ .*//;s/^/caddy /'; cat brut/*.err; } | sort -u | tee brut/versions.txt; rm -f brut/*.err
for x in $L; do IFS=: read -r r l p <<< "$x"; for c in $r-$l $r-$l-c; do echo "$c $(docker exec $P-$c-r tc -s qdisc show dev eth0 | awk '/Sent/ {gsub(",","",$7); print $4, $7}')"; done; done > brut/pertes.txt; wc -l brut/*.jsonl | tail -1
