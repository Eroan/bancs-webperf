#!/bin/bash
# run.sh [requêtes par case, multiple de 20] : voir PROTOCOLE.md (environ 8 minutes)
set -eu
cd "$(dirname "$0")"; P=tampf; ICI=$PWD; N=${1:-200}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; docker volume rm $P-sock >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/log; chmod 777 .tmp/log; rm -f brut/*; cp -R www .tmp/www; python3 genere.py .tmp/www/c
docker network create $P-net >/dev/null; docker volume create $P-sock >/dev/null
docker run -d --name $P-php --network none -v $P-sock:/run/banc -v "$ICI/.tmp/www":/www:ro -v "$ICI/.tmp/log":/log phpbanc-fpm sh -c 'chmod 777 /run/banc; rm -f /usr/local/etc/php-fpm.d/*.conf; printf "[global]\nerror_log=/log/fpm-erreurs.log\n[www]\nuser=www-data\ngroup=www-data\nlisten=/run/banc/fpm.sock\nlisten.mode=0666\nlisten.backlog=511\npm=static\npm.max_children=5\naccess.log=/log/fpm.log\naccess.format=\"%%{QUERY_STRING}e %%{mili}d\"\n" > /usr/local/etc/php-fpm.d/z.conf; exec php-fpm -F' >/dev/null
docker run -d --name $P-web --network $P-net -v $P-sock:/run/banc -v "$ICI/.tmp/www":/www:ro -v "$ICI/.tmp/log":/log -v "$ICI/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null; sleep 2
local_() { docker run --rm --network container:$P-web -v "$ICI/client.php":/c.php:ro phpbanc-fpm php /c.php "$1" 127.0.0.1 "${@:2}"; }
loin() { docker run --rm --network $P-net -v "$ICI/client.php":/c.php:ro phpbanc-fpm php /c.php "$1" $P-web "${@:2}"; }
{ docker exec $P-web nginx -v 2>&1; docker exec $P-php php -r 'echo "PHP ", PHP_VERSION, "\n";'; echo "page mémoire $(docker exec $P-web getconf PAGESIZE) octets"; echo "processus PHP $(docker exec $P-php sh -c 'grep -l "[p]ool www" /proc/[0-9]*/cmdline | wc -l')"; } > brut/versions.txt; cat brut/versions.txt
disque() { grep -c 'buffered to a temporary file' .tmp/log/erreurs.log || true; }
local_ unite 20 >/dev/null; : > .tmp/log/erreurs.log
local_ unite $N > brut/unite.jsonl
# avertissements par réglage : un seul appel par taille
for v in "usine" "256 Ko" "1 Mo" "sans fichier" "sans tampon"; do for ko in 50 200 800; do a=$(disque); local_ charge "$v" $ko 1 1 0 temoin >/dev/null; echo "$v;$ko;$(( $(disque) - a ))" >> brut/disque.txt; done; done
for serie in A B; do L="usine|256 Ko|1 Mo|sans fichier|sans tampon"; [ $serie = B ] && L="sans tampon|sans fichier|1 Mo|256 Ko|usine"
  IFS='|'; for v in $L; do unset IFS; for ko in 200 800; do echo "$serie;$v;$ko;$(local_ charge "$v" $ko 1 40 5 debit)" >> brut/debit.txt; done; done; unset IFS; done
docker run --rm --network container:$P-web --cap-add NET_ADMIN phpbanc-fpm bash -c 'ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem delay 60ms rate 8mbit limit 1000; echo "mtu $(cat /sys/class/net/eth0/mtu), $(tc qdisc show dev eth0 | head -1)"' > brut/reglages.txt; cat brut/reglages.txt
for serie in A B; do for cas in "200 1" "800 1" "800 0"; do set -- $cas; L="usine|256 Ko|1 Mo|sans fichier|sans tampon"; [ $serie = B ] && L="sans tampon|sans fichier|1 Mo|256 Ko|usine"
  IFS='|'; for v in $L; do unset IFS; e="lent-$serie-$1-$2-$(echo "$v" | tr ' ' '_')"
    loin charge "$v" $1 $2 20 12 "$e" > .tmp/loin.txt & l=$!; sleep 2; ( sleep 4; docker exec $P-web sh -c 'for p in /proc/[0-9]*; do grep -q "worker process" $p/cmdline 2>/dev/null && awk "/^VmRSS/ {print \$2}" $p/status; done' | awk '{s+=$1} END {print s}' > .tmp/mem.txt ) & s=$!
    x=$(local_ sonde "$v" 9); wait $s; wait $l; echo "$serie;$v;$1;$2;$x;$(cat .tmp/loin.txt);$(cat .tmp/mem.txt)" >> brut/lents.txt; done; unset IFS; done; done
grep '^ko=.*lent-' .tmp/log/fpm.log > brut/fpm-lents.log; grep 'temporary file' .tmp/log/erreurs.log | grep -o 'v=lent-[^ &"]*' | sort | uniq -c > brut/disque-lents.txt || true; wc -l brut/*
