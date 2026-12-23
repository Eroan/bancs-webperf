#!/bin/bash
# poids.sh <hôte> : octets envoyés et durée de 10 requêtes sur une connexion, montant bridé
H=$1; tc qdisc add dev eth0 root netem delay 100ms rate 1mbit limit 10000 || exit 1
tx() { cat /sys/class/net/eth0/statistics/tx_bytes; }
u=""; for i in 1 2 3 4 5 6 7 8 9 10; do u="$u -o /dev/null URL?$i"; done
for p in 1 2 3; do for v in http1.1 http2; do for t in 0 1024 4096 8192; do
  : > /tmp/k; [ $t = 0 ] || { printf 'header = "Cookie: a=%s"\n' "$(head -c $((t*3)) /dev/urandom | base64 -w0 | tr -dc 'a-zA-Z0-9' | head -c $t)" > /tmp/k; }
  a=$(tx); d=$(date +%s%N); curl -sk --$v -w '%{http_code}\n' -K /tmp/k ${u//URL/https:\/\/$H\/i.txt} > /tmp/o; e=$(date +%s%N); sleep 0.3; b=$(tx)
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' $p $v $t $((b-a)) $(((e-d)/1000000)) "$(sort -u /tmp/o | tr '\n' ' ')"; done; done; done
