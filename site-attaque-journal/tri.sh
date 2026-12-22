#!/bin/bash
# Usage : bash tri.sh access.log   (format combined ; journal sur l'entrée standard avec « - »)
f=${1:--}; t=$(mktemp); trap 'rm -f "$t"' EXIT; cat "$f" > "$t"
top() { sort | uniq -c | sort -rn | awk -v n="$1" 'NR <= n'; }
echo "== Requêtes par minute, les plus chargées"; awk '{print substr($4, 2, 17)}' "$t" | top 10
echo "== Réseaux (/24 en IPv4, /48 en IPv6)"; awk '{n = split($1, a, ":"); if (n > 1) print a[1] ":" a[2] ":" a[3] "::/48"; else {split($1, b, "."); print b[1] "." b[2] "." b[3] ".0/24"}}' "$t" | top 8
echo "== Adresses"; awk '{print $1}' "$t" | top 5
echo "== Agents"; awk -F'"' '{print $6}' "$t" | top 5
echo "== Chemins : appels, chaînes de requête différentes"
awk '{i = index($7, "?"); c = i ? substr($7, 1, i - 1) : $7; n[c]++; if (i && !(($7) in vu)) {vu[$7]; d[c]++}} END {for (c in n) print n[c], d[c] + 0, c}' "$t" | sort -rn | awk 'NR <= 5'
echo "== Codes de réponse"; awk '{print $9}' "$t" | top 6
