#!/bin/bash
# Poids des fichiers publics des outils, tels que servis à Chrome (Brotli ou gzip). Aucun compte, aucun identifiant réel.
cd "$(dirname "$0")"; o="brut/poids-$(date +%F).tsv"; : > "$o"; t=$(mktemp)
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36"
while IFS=$'\t' read -r f n u; do
  r=$(curl -sL -A "$UA" -H 'Accept-Encoding: br, gzip' -D "$t.h" -o "$t" -w '%{http_code}\t%{size_download}' "$u")
  d=$(curl -sL --compressed -A "$UA" "$u" | wc -c | tr -d ' ')
  h(){ grep -i "^$1:" "$t.h" | tail -1 | cut -d: -f2- | tr -d '\r' | sed 's/^ //'; }
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$f" "$n" "$r" "$d" "$(h content-encoding)" "$(h cache-control)" "$u" >> "$o"
done < scripts.tsv
rm -f "$t" "$t.h"; python3 synthese.py
