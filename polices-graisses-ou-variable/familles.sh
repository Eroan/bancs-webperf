#!/bin/bash
# familles.sh : poids (en-tête content-length, aucun fichier gardé) des fichiers latins de Fontsource, une graisse et variable, sur jsDelivr
set -eu; cd "$(dirname "$0")"; : > brut/familles.tsv
t() { curl -sSI -L "https://cdn.jsdelivr.net/npm/$1" | tr -d '\r' | awk 'tolower($1)=="content-length:"{v=$2} /^HTTP/{c=$2} END{print (c==200)?v:-1}'; }
for f in inter manrope montserrat open-sans roboto raleway dm-sans work-sans nunito playfair-display source-sans-3 jetbrains-mono; do
  printf '%s\t%s\t%s\t%s\n' $f "$(t "@fontsource/$f@5/files/$f-latin-400-normal.woff2")" "$(t "@fontsource/$f@5/files/$f-latin-700-normal.woff2")" "$(t "@fontsource-variable/$f@5/files/$f-latin-wght-normal.woff2")" >> brut/familles.tsv; done; date +%F > brut/familles-date.txt
