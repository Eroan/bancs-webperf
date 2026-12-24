#!/bin/bash
# run.sh [passages capacité] [passages délai] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=tlscert; N=${1:-5}; M=${2:-15}; H=18850
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf .tmp; rmdir .verrou 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp; cp nginx.conf certificats.sh .tmp/; docker network create $P-net >/dev/null; : > brut/reglages.txt
docker run --rm -v "$PWD/.tmp":/b nginx:1.30.9 sh /b/certificats.sh /b
for c in rsa2048 rsa4096 p256 p384; do echo "$c $(docker run --rm -v "$PWD/.tmp":/b:ro nginx:1.30.9 sh -c "openssl crl2pkcs7 -nocrl -certfile /b/$c.pem >/dev/null; awk '/BEGIN/{n++} {print > \"/tmp/c\" n}' /b/$c.pem; for i in 1 2; do openssl x509 -in /tmp/c\$i -outform der | wc -c; done" | tr '\n' ' ')"; done > brut/octets.txt; cat brut/octets.txt
srv() { docker run -d --name $P-$1 --network $P-net --cpuset-cpus ${4:-2} ${2:+-p 127.0.0.1:$((H + $2 + 1)):8441 -p 127.0.0.1:$((H + $2 + 2)):8442 -p 127.0.0.1:$((H + $2 + 3)):8443 -p 127.0.0.1:$((H + $2 + 4)):8444} -v "$PWD/.tmp":/b:ro -v "$PWD/.tmp/nginx.conf":/etc/nginx/nginx.conf:ro nginx:1.30.9 >/dev/null
  [ -z "$3" ] || docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
sed 's/ssl_early_data on;//' nginx.conf > .tmp/capacite.conf; docker run -d --name $P-capacite --network $P-net --cpuset-cpus 0 -v "$PWD/.tmp":/b:ro -v "$PWD/.tmp/capacite.conf":/etc/nginx/nginx.conf:ro nginx:1.30.9 >/dev/null; srv lent 0 "delay 150ms rate 1600kbit"; srv rapide 10 "delay 60ms rate 9mbit" 3
docker run -d --name $P-client --network $P-net --cpuset-cpus 4-9 nginx:1.30.9 sleep 86400 >/dev/null; sleep 2
{ docker exec $P-capacite nginx -v; docker exec $P-client openssl version; "${OPENSSL:-/opt/homebrew/bin/openssl}" version; } 2>&1 | tee brut/versions.txt
cpu() { docker exec $P-capacite awk '/^usage_usec/ {print $2}' /sys/fs/cgroup/cpu.stat; }
: > brut/capacite.tsv; : > brut/delai.tsv
for p in $(seq 0 "$N"); do for x in $(for c in 1:rsa2048 2:rsa4096 3:p256 4:p384; do for v in 1_2 1_3; do for r in new reuse; do echo $c:$v:$r; done; done; done | sort -R); do IFS=: read -r i c v r <<< "$x"
  a=$(cpu); docker exec $P-client sh -c "for k in 1 2 3 4 5 6; do openssl s_time -connect $P-capacite:844$i -tls$v -$r -www / -time 2 > /tmp/s\$k 2>&1 & done; wait"; b=$(cpu)
  # s_time écrit une lettre par connexion : r = session reprise, * (TLS 1.2) ou t (TLS 1.3) = neuve
  read -r n k <<< "$(docker exec $P-client sh -c 'cat /tmp/s?' | awk '/real seconds/ {n += $1} /^[rt*]+$/ {k += gsub(/r/, "")} END {print n + 0, k + 0}')"
  [ "$n" -gt 0 ] || { echo "ÉCHEC : aucune connexion ($x)"; exit 1; }; [ $p = 0 ] || printf '%s\t%s\t%s\t%s\t%s\t%s\n' $c ${v/_/.} $r $n $((b - a)) $k >> brut/capacite.tsv; done; done
python3 delai.py lent $H $M >> brut/delai.tsv; python3 delai.py rapide $((H + 10)) $M >> brut/delai.tsv
wc -l brut/*.tsv
