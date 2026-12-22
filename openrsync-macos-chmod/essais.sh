#!/bin/sh
# Un fichier source en 600, un dossier en 700 ; rend les droits obtenus à l'arrivée et le code de sortie de rsync.
T=$(mktemp -d); mkdir -p "$T/src/d"; echo a > "$T/src/a"; chmod 600 "$T/src/a"; chmod 700 "$T/src/d"; umask 022
droits(){ stat -c '%a' "$1" 2>/dev/null || stat -f '%Lp' "$1" 2>/dev/null || echo absent; }
rsync --version | head -1
for o in "-rt" "-a"; do for m in "" "D755,F644" "755" "Du=rwx,Dgo=rx,Fu=rw,Fgo=r" "u=rwX,go=rX" "go+r"; do
  rm -rf "$T/dst"; mkdir "$T/dst"
  if [ -n "$m" ]; then rsync $o --chmod="$m" "$T/src/" "$T/dst/" >/dev/null 2>"$T/err"; else rsync $o "$T/src/" "$T/dst/" >/dev/null 2>"$T/err"; fi
  c=$?; echo "$o|${m:-aucun}|$c|$(droits "$T/dst/a")|$(droits "$T/dst/d")|$(head -1 "$T/err")"
done; done; rm -rf "$T"
