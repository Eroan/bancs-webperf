#!/bin/bash
# Exécuté dans le conteneur nginx officiel.
L=/var/log/nginx/error.log; rm -f $L; cp /b/conf/nginx.conf /etc/nginx/nginx.conf
mkdir -p /srv/{a,b,c,ofc,img}; for d in a b c; do echo ok > /srv/$d/x.txt; done
# images fictives : le contenu dit quel fichier a été servi
for f in complet.jpg complet.jpg.avif complet.jpg.webp remplace.jpg remplace.avif remplace.webp webpseul.png webpseul.png.webp avifseul.jpg avifseul.jpg.avif nu.jpg; do echo "$f" > /srv/img/$f; done
mkdir -p /srv/lien /srv/debit; ln -s /srv/img /srv/lien/vide; head -c 1000000 /dev/zero > /srv/debit/f.bin
nginx -t 2>&1 | tail -1; nginx; nginx -v 2>&1; sleep .5; U=http://127.0.0.1
h() { curl -s -D - -o /dev/null $U$1 | tr -d '\r' | grep -iE '^(x-frame|cache-control)' | paste -sd'|' -; }
echo; echo "### 1. add_header et l'héritage"
for d in a b c; do echo "/$d/ : $(h /$d/x.txt)"; done
echo; echo "### 2. open_file_cache (valid 5s) et un fichier remplacé par mv"
echo ancien > /srv/ofc/f.css; curl -s $U/ofc/f.css >/dev/null; echo nouveau > /srv/n; mv /srv/n /srv/ofc/f.css
for s in 0 2 4 6; do echo "t = $s s : $(curl -s $U/ofc/f.css)"; sleep 2; done
echo; echo "### 3. client_max_body_size"
head -c 2097152 /dev/zero > /tmp/2m; head -c 4194304 /dev/zero > /tmp/4m
for c in "defaut 2m" "envoi 2m" "envoi 4m"; do set -- $c; echo "/$1/ avec $2 : $(curl -s -o /dev/null -w '%{http_code}' -H 'Expect:' --data-binary @/tmp/$2 $U/$1/)"; done
grep 'too large' $L | cut -c1-200
echo; echo "### 4. worker_connections 20 : 30 connexions ouvertes en même temps"; : > $L
for i in $(seq 30); do (exec 3<>/dev/tcp/127.0.0.1/80; printf 'GET /a/x.txt HTTP/1.1\r\nHost: b\r\n\r\n' >&3; read -t 2 -u3 l; echo "${l:-rien}" | tr -d '\r'; sleep 3) & done 2>/dev/null | sort | uniq -c
grep -o '[0-9]* worker_connections.*' $L | sort | uniq -c
echo "-- 30 téléchargements en cours (connexions occupées, non réutilisables)"; : > $L; sleep 4
for i in $(seq 30); do curl -s -m 9 -o /dev/null -w '%{http_code} %{exitcode}\n' $U/debit/f.bin & done | sort | uniq -c; wait
grep -o '[0-9]* worker_connections.*' $L | sed 's/, client.*//' | sort | uniq -c
echo; echo "### 5. négociation AVIF puis WebP"
n() { curl -s -D /tmp/h -H "Accept: $2" $U/img/$1 | tr -d '\n'; echo "  [$(grep -iE '^(content-type|vary)' /tmp/h | tr -d '\r' | paste -sd'|' -)]"; }
for f in complet.jpg remplace.jpg webpseul.png avifseul.jpg nu.jpg; do
  for a in "image/avif,image/webp,*/*" "image/webp,*/*" "*/*"; do printf '%-13s %-27s -> ' $f "$a"; n $f "$a"; done; done
echo "absent.jpg : $(curl -s -o /dev/null -w '%{http_code}' $U/img/absent.jpg) ; nu.jpg?v=2 : $(curl -s $U/img/nu.jpg?v=2) ; complet.jpg?v=2 en avif : $(curl -s -H 'Accept: image/avif' $U/img/complet.jpg?v=2)"

echo "-- variante fautive : map à valeur vide, client qui n'accepte que WebP"; curl -s -H 'Accept: image/webp,*/*' $U/vide/complet.jpg
grep -n avif /etc/nginx/mime.types
