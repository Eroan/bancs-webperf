#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; PFX=iwbanc; ICI=$PWD; N=${1:-7}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$PFX-" | xargs docker rm -f >/dev/null 2>&1 || true; docker network rm $PFX-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/www; for k in 5 10 12 14 20 30 45 60 100 150 300; do head -c $((k*1024)) /dev/urandom > .tmp/www/$k.bin; done
for o in $(seq 9500 250 14500); do head -c $o /dev/urandom > .tmp/www/s$o.bin; done
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 2 -subj /CN=banc >/dev/null 2>&1; chmod 644 .tmp/k.pem
docker network create $PFX-net >/dev/null
srv() { # nom, initcwnd, ssl_buffer_size, netem
  printf 'server { listen 80; listen 443 ssl; ssl_certificate /b/c.pem; ssl_certificate_key /b/k.pem; ssl_buffer_size %s; %s root /b/www; }\n' "$3" "${5:-}" > .tmp/$1.conf
  docker run -d --name $PFX-$1 ${6:-} --network $PFX-net -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/$1.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run --rm --network container:$PFX-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $4 && r=\$(ip route show default) && ip route change \$r initcwnd $2 && s=\$(ip route show dev eth0 | grep -v default) && ip route change \$s dev eth0 initcwnd $2; echo \"$1 : \$(ip route show dev eth0 | grep -v default) ; \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
: > brut/reglages.txt; L='delay 100ms limit 10000'; E='delay 100ms rate 5mbit limit 20'
srv iw10 10 16k "$L"; srv iw20 20 16k "$L"; srv iw30 30 16k "$L"; srv iw10b4 10 4k "$L"; srv iw10tk 10 4k "$L" 'ssl_session_tickets off;'; srv iw10ac 10 16k "$L" '' '--sysctl net.ipv4.tcp_slow_start_after_idle=0'; srv etroit10 10 16k "$E"; srv etroit30 30 16k "$E"
cat brut/reglages.txt; docker run --rm --privileged --network container:$PFX-iw10 alpine:3.24 sh -c 'echo "tcp_slow_start_after_idle $(cat /proc/sys/net/ipv4/tcp_slow_start_after_idle), congestion $(cat /proc/sys/net/ipv4/tcp_congestion_control)"' | tee brut/noyau.txt
for s in iw10 iw20 iw30 iw10b4 etroit10 etroit30; do docker run --rm --name $PFX-c-$s --network $PFX-net -v "$ICI/client.mjs":/c.mjs:ro node:24-slim node /c.mjs $PFX-$s $s $N > brut/$s.jsonl & done
c() { docker run --rm --name $PFX-c-$1-$2 --network $PFX-net -v "$ICI/client.mjs":/c.mjs:ro node:24-slim node /c.mjs $PFX-$1 $1 $N $2 > brut/$2-$1.jsonl & }
for s in iw10 iw10b4 iw10tk iw20; do c $s seuil; done; c iw10 inactif; c iw10ac inactif; wait
docker run --rm --network $PFX-net --cap-add NET_ADMIN --cap-add NET_RAW alpine:3.24 sh -c 'apk add -q tcpdump curl >/dev/null 2>&1; for u in https http; do tcpdump -i eth0 -nn -tt -q "tcp and host '$PFX'-iw10" > /t 2>/dev/null & sleep 1; curl -sk -o /dev/null $u://'$PFX'-iw10/20.bin; sleep 1; pkill tcpdump; sleep .3; awk -v u=$u "/ IP /{t=\$1; if(!a)a=t; if (\$3 ~ /[.](443|80)\$/ && \$NF>0) print u, int((t-a)*10+.5)*100, \$NF}" /t; done' > brut/paquets.txt
wc -l brut/*.jsonl | tail -1
