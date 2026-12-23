#!/bin/bash
# client.sh <base> <serveur> <passages> : une ligne TSV par requête
B=$1; S=$2; N=$3; rm -rf /tmp/marques; mkdir -p /tmp/marques; chmod 777 /tmp/marques
u() { curl -s --compressed -o "/tmp/corps$5" -w "$S\t$1\t%{time_starttransfer}\t%{time_total}\t%{size_download}\t%{http_code}" ${4:+-b "PHPSESSID=$4"} "$B/r.php?m=$2&id=$3$6"; grep -q 'INDISPONIBLE' "/tmp/corps$5" && printf '\tindisponible' || { grep -q '<!-- fin -->' "/tmp/corps$5" && printf '\tcomplet' || printf '\tTRONQUE'; }; }
for i in $(seq 0 "$N"); do for m in rien direct arret flush accel longueur finish finish-echo finish-ignore finish-tampon; do
  l=$(u "$m" "$m" "$m$i" '' '' ''); sleep 0.65; [ -f "/tmp/marques/$m$i" ] && f=oui || f=non; [ "$i" = 0 ] || printf '%s\t%s\n' "$l" "$f"; done; done
if [ "$S" = nginx-fpm ]; then for i in 1 2 3 4 5; do
  for k in 1 2 3 4 5 6 7 8 9 10; do { u saturation finish "sat$i$k" '' "s$k" '' ; echo; } > /tmp/sat$k & done; wait; cat /tmp/sat? /tmp/sat10; sleep 1.2
  for s in ouverte ferme; do id=$(head -c16 /dev/urandom | od -An -tx1 | tr -d ' \n'); u "x" finish "" "$id" '' "&s=$s" >/dev/null; { u "session-$s" rien "" "$id" '' "&s=$s"; echo; }; sleep 0.8; done; done; fi
