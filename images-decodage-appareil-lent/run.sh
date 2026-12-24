#!/bin/bash
# run.sh [passages décodage] [passages pages] : voir PROTOCOLE.md. Playwright se trouve par un lien node_modules posé avant le lancement (non commité).
set -eu
cd "$(dirname "$0")"; P=decod; ICI=$PWD; N=${1:-40}; M=${2:-9}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp" || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp/www .tmp/img; [ -f "${IMAGES:-/absent}/encodages.json" ] && cp "$IMAGES"/* .tmp/img/ || python3 prepare.py .tmp/img; cp .tmp/img/encodages.json brut/
node decodage.mjs .tmp/img "$N" > brut/decodage.jsonl 2> brut/versions.txt || { cat brut/versions.txt; exit 1; }
python3 - <<'X'
import glob, os, shutil
T = '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>x</title><style>body{margin:0}img{display:block;width:100%;height:auto}.g{display:grid;grid-template-columns:repeat(4,1fr);gap:2px}</style></head><body>'
for f, x in (('jpeg', 'jpg'), ('webp', 'webp'), ('avif', 'avif'), ('jxl', 'jxl')):
    shutil.copy(f'.tmp/img/grande-{f}.{x}', f'.tmp/www/grande-{f}.{x}'); V = []
    for t in 0, 1:
        for i in (1, 2, 3, 5, 7, 8, 12, 13, 15, 16, 20, 23): shutil.copy(f'.tmp/img/k{i}-{f}.{x}', f'.tmp/www/{t}k{i}-{f}.{x}'); V.append(f'<img src="{t}k{i}-{f}.{x}" width="768" height="512" alt="">')
    open(f'.tmp/www/photo-{f}.html', 'w').write(T + f'<img src="grande-{f}.{x}" width="1536" height="1024" alt=""><p>Texte</p></body></html>'); open(f'.tmp/www/galerie-{f}.html', 'w').write(T + '<div class="g">' + ''.join(V) + '</div></body></html>')
open('.tmp/www/vide.html', 'w').write('ok')
X
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout .tmp/k.pem -out .tmp/c.pem -days 10 -subj "/CN=www.banc.test" -addext "subjectAltName=DNS:www.banc.test" >/dev/null 2>&1; chmod 644 .tmp/k.pem
S=$(openssl pkey -in .tmp/k.pem -pubout -outform der | openssl dgst -sha256 -binary | base64); : > brut/reglages.txt
cat > .tmp/n.conf <<'X'
types { text/html html; image/jpeg jpg; image/webp webp; image/avif avif; image/jxl jxl; }
server { listen 8443 ssl; http2 on; ssl_certificate /b/c.pem; ssl_certificate_key /b/k.pem; root /b/www; }
X
srv() { docker run -d --name $P-$1 -p 127.0.0.1:$2:8443 -v "$ICI/.tmp":/b:ro -v "$ICI/.tmp/n.conf":/etc/nginx/conf.d/default.conf:ro nginx:1.30.9 >/dev/null
  docker run --rm --network container:$P-$1 --cap-add NET_ADMIN phpbanc-fpm bash -c "ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem $3 limit 1000; echo \"$1 : mtu \$(cat /sys/class/net/eth0/mtu), \$(tc qdisc show dev eth0 | head -1)\"" >> brut/reglages.txt; }
srv rapide 18831 "delay 60ms rate 9mbit"; srv fibre 18832 "delay 20ms rate 50mbit"; sleep 3; : > brut/pages.jsonl
node pages.mjs rapide 18831 $M "$S" >> brut/pages.jsonl 2>> brut/versions.txt; node pages.mjs fibre 18832 $M "$S" >> brut/pages.jsonl 2>> brut/versions.txt
{ cjpeg -version 2>&1 | head -1; echo "cwebp $(cwebp -version | head -1)"; avifenc --version | head -1 | sed 's/^Version:/avifenc/'; cjxl --version | head -1; } >> brut/versions.txt; sort -u brut/versions.txt -o brut/versions.txt; cat brut/versions.txt; wc -l brut/*.jsonl
