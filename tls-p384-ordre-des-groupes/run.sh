#!/bin/bash
# run.sh [passages capacité] [passages délai] : voir PROTOCOLE.md
set -euo pipefail
cd "$(dirname "$0")"; P=tlsp384; N=${1:-5}; M=${2:-15}; H=20000
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours, ou arrêté de force : vérifier, puis rmdir $PWD/.verrou"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf .tmp; rmdir .verrou 2>/dev/null || true; }
trap menage EXIT
garde_repos() {  # avant CHAQUE série, après toute étape préparatoire lourde ; 0 au repos, 1 refus après attente, 2 instrument muet
  local essai=0 rc
  while :; do
    top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {if (NR < 4) {print "GARDE : moins de 4 relevés"; exit 2}; m = (v[2]+v[3])/2; printf "inactivité médiane %.1f %%\n", m; exit (m < 85)}'
    rc=$?; [ "$rc" -ne 1 ] && return "$rc"
    essai=$((essai+1)); [ "$essai" -lt "${ESSAIS:-10}" ] || { echo "GARDE : machine chargée après $essai relevés, série refusée"; return 1; }
    sleep 30
  done
}
mkdir -p brut .tmp; [ -d node_modules ] || npm i --silent; python3 configurer.py
docker build -q -t $P-noble -f Dockerfile.noble . >/dev/null; docker network create $P-net >/dev/null
docker run --rm -v "$PWD/.tmp":/b nginx:1.30.9 sh -c 'openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:P-256 -nodes -keyout /b/cle.pem -out /b/cert.pem -days 30 -subj /CN=banc.test -addext subjectAltName=DNS:banc.test,DNS:localhost 2>/dev/null; chmod 644 /b/cle.pem'
python3 - <<'PY'
from clients import C
for c, g in C.items(): open(f'.tmp/{c}.cnf', 'w').write(f'openssl_conf = a\n[a]\nssl_conf = b\n[b]\nsystem_default = d\n[d]\nGroups = {g}\n')
PY
image() { [ "$1" = s35 ] && echo nginx:1.30.9 || echo $P-noble; }
ports() { local p; for p in $([ "$1" = s35 ] && echo 8440 8441 8442 8443 || echo 8450 8451 8452 8453 8454); do printf -- '-p 127.0.0.1:%s:%s ' $((p + $2)) $p; done; }
srv() { # srv <s35|s30> <nom> <décalage ou vide> <cœur> <netem ou vide>
  docker run -d --name $P-$2 --network $P-net --cpuset-cpus $4 ${3:+$(ports $1 $3)} -v "$PWD/.tmp":/b:ro -v "$PWD/.tmp/$1.conf":/etc/nginx/nginx.conf:ro $(image $1) >/dev/null
  [ -z "$5" ] || docker run --rm --network container:$P-$2 --cap-add NET_ADMIN $P-noble bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off gro off 2>/dev/null; tc qdisc add dev eth0 root netem $5 limit 1000; echo \"$2 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
: > brut/reglages.txt
srv s35 a35 $H 0 ""; srv s30 a30 $H 1 ""; srv s35 lent35 $((H + 1000)) 2 "delay 150ms rate 1600kbit"; srv s30 lent30 $((H + 1000)) 2 "delay 150ms rate 1600kbit"; srv s35 rapide35 $((H + 2000)) 3 "delay 60ms rate 9mbit"; srv s30 rapide30 $((H + 2000)) 3 "delay 60ms rate 9mbit"
docker run -d --name $P-apache --network $P-net -p 127.0.0.1:$((H + 3000 + 8441)):8441 -p 127.0.0.1:$((H + 3000 + 8443)):8443 -v "$PWD/.tmp":/b:ro -v "$PWD/.tmp/apache.conf":/usr/local/apache2/conf/httpd.conf:ro httpd:2.4.71 >/dev/null
docker run -d --name $P-client --network $P-net --cpuset-cpus 4-9 -v "$PWD/.tmp":/b:ro nginx:1.30.9 sleep 86400 >/dev/null; sleep 2
{ for s in a35 a30; do docker exec $P-$s nginx -V 2>&1 | grep -E 'nginx version|OpenSSL'; docker exec $P-$s openssl version; done; docker exec $P-apache httpd -v | head -1; docker exec $P-apache openssl version; echo "client : $("${OPENSSL:-/opt/homebrew/bin/openssl}" version)"; } > brut/versions.txt
echo "### 1. négociation"; { python3 negocie.py s35 $H 3; python3 negocie.py s30 $H 3; python3 negocie.py apache $((H + 3000)) 3; } > brut/negociation.tsv
echo "### 2. navigateurs"; for s in a35 a30; do docker exec $P-$s sh -c ': > /tmp/tls.log'; done
node navigateurs.mjs $H $H 2> brut/navigateurs-versions.txt; sleep 1; for s in a35 a30; do docker exec $P-$s cat /tmp/tls.log; done | awk 'NF == 5 && $5 != "-"' > brut/navigateurs.txt
echo "### 3. processeur"; garde_repos || exit 1; uptime > brut/charge.txt
cpu() { docker exec $P-$1 awk '/^usage_usec/ {print $2}' /sys/fs/cgroup/cpu.stat; }
: > brut/capacite.tsv
for p in $(seq 0 "$N"); do for x in $(printf '%s\n' a35:8441:l1:hybride a35:8441:l1:classique a35:8441:l1:classique-p384 a35:8443:l3:classique a30:8451:m1:classique a30:8451:m1:classique-p384 a30:8454:m3:classique | sort -R); do IFS=: read -r s port l c <<< "$x"
  docker exec $P-$s sh -c ': > /tmp/tls.log'; a=$(cpu $s)
  docker exec $P-client sh -c "export OPENSSL_CONF=/b/$c.cnf; for k in 1 2 3 4 5 6; do openssl s_time -connect $P-$s:$port -tls1_3 -new -www / -time 2 > /tmp/s\$k 2>&1 & done; wait"; b=$(cpu $s); sleep 0.5
  n=$(docker exec $P-client sh -c 'cat /tmp/s?' | awk '/real seconds/ {n += $1} END {print n + 0}'); g=$(docker exec $P-$s awk '{k[$3]++} END {for (i in k) printf "%s=%d,", i, k[i]}' /tmp/tls.log)
  [ "$n" -gt 0 ] || { echo "ÉCHEC : aucune connexion ($x)"; exit 1; }; [ $p = 0 ] || printf '%s\t%s\t%s\t%s\t%s\t%s\n' $s $l $c $n $((b - a)) "$g" >> brut/capacite.tsv; done; done
echo "### 4. délai"; garde_repos || exit 1; { python3 delai.py lent $((H + 1000)) $((H + 1000)) $M; python3 delai.py rapide $((H + 2000)) $((H + 2000)) $M; } > brut/delai.tsv; uptime >> brut/charge.txt
echo "### 5. synthèse"; python3 synthese.py
