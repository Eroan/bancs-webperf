#!/bin/bash
# sonde.sh <nom> <url> [options curl] : limite acceptée, puis réponse au-dessus
N=$1; U=$2; shift 2
head -c 900000 /dev/urandom | base64 -w0 | tr -dc 'a-zA-Z0-9' > /tmp/alea
code() { rm -f /tmp/corps; head -c "$1" /tmp/alea > /tmp/v; printf 'header = "Cookie: a=' > /tmp/k; cat /tmp/v >> /tmp/k; printf '"\n' >> /tmp/k; curl -s -o /tmp/corps -w '%{http_code}' --max-time 5 "${@:2}" -K /tmp/k "$U" 2>/dev/null || true; }
t=$(code 100 "$@"); [ "$t" = 200 ] || { printf '%s\tTEMOIN %s\n' "$N" "$t"; exit; }
b=100; h=300000; c=$(code $h "$@"); if [ "$c" = 200 ]; then printf '%s\t>300000\t200\t\n' "$N"; exit; fi
while [ $((h-b)) -gt 1 ]; do m=$(((b+h)/2)); [ "$(code $m "$@")" = 200 ] && b=$m || h=$m; done
c=$(code $h "$@"); printf '%s\t%s\t%s\t%s\n' "$N" "$((b+2))" "$c" "$([ -s /tmp/corps ] || echo '(aucune réponse, connexion ou flux coupé)'; tr '\r\n' '  ' 2>/dev/null < /tmp/corps | sed 's/<[^>]*>/ /g; s/  */ /g' | cut -c1-160)"
