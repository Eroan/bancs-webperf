#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; C=fpmsock; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
trap 'docker rm -f $C >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true' EXIT; mkdir -p brut
docker run -d --name $C phpbanc-fpm sleep 1800 >/dev/null
docker exec -i $C bash -s <<'IN'
set -e; which ab >/dev/null || { apt-get update -qq && apt-get install -y -qq apache2-utils; } >/dev/null 2>&1
mkdir -p /w; echo '<?php echo "ok";' > /w/p.php; echo '<?php echo str_repeat("x", 102400);' > /w/g.php; echo '<?php sleep(1); echo "ok";' > /w/l.php; echo ok > /w/s.txt
rm -f /usr/local/etc/php-fpm.d/*.conf /etc/nginx/sites-enabled/*
pool() { printf '[%s]\nuser=www-data\ngroup=www-data\nlisten=%s\nlisten.mode=0666\nlisten.backlog=%s\npm=static\npm.max_children=%s\n' "$1" "$2" "$3" "$4"; }
{ pool u /run/u.sock 511 8; pool t 127.0.0.1:9001 511 8; pool ub /run/ub.sock 4 1; pool tb 127.0.0.1:9003 4 1; pool uk /run/uk.sock 511 8; pool tk 127.0.0.1:9004 511 8; pool f /run/f.sock 511 8; pool f0 /run/f0.sock 511 8; } > /usr/local/etc/php-fpm.d/b.conf
loc() { printf 'location /%s/ { rewrite ^/[^/]+/(.*)$ /$1 break; include fastcgi_params; fastcgi_param SCRIPT_FILENAME /w$uri; fastcgi_pass %s; %s }\n' "$1" "$2" "${3:-}"; }
{ echo 'upstream uk { server unix:/run/uk.sock; keepalive 1; } upstream tk { server 127.0.0.1:9004; keepalive 1; } upstream f { server unix:/run/f.sock; keepalive 8; }
server { listen 80; root /w; access_log off; keepalive_requests 1000000;'; loc u unix:/run/u.sock; loc t 127.0.0.1:9001; loc uk uk 'fastcgi_keep_conn on;'; loc tk tk 'fastcgi_keep_conn on;'; loc f f 'fastcgi_keep_conn on; fastcgi_read_timeout 5s;'; loc f0 unix:/run/f0.sock; loc ub unix:/run/ub.sock; loc tb 127.0.0.1:9003; echo '}'; } > /etc/nginx/conf.d/b.conf
sed -i 's/^worker_processes.*/worker_processes 4;/' /etc/nginx/nginx.conf; php-fpm -D 2>/dev/null; nginx
IN
docker exec $C sh -c 'php -v | head -1; nginx -v 2>&1; for v in u t uk tk ub tb; do printf "%s " "$(curl -s localhost/$v/p.php)"; done; echo' | tee brut/versions.txt
docker exec -i $C bash -s > brut/mesures.tsv <<'IN'
for p in 1 2 3 4 5; do o="u t uk tk"; [ $((p%2)) = 0 ] && o="tk uk t u"
 for c in 1 32; do for f in p g; do for v in $o; do n=3000; [ $f = g ] && n=1000; [ $f$c$v = g1tk ] && n=60
  timeout 10 ab -q -k -n $n -c $c "http://127.0.0.1/$v/$f.php" 2>/dev/null | awk -v e="$v	$f	$c" '/^Failed/{f=$3} /^Non-2xx/{x=$3} /^Requests per/{r=$4} /^Time per request/&&!t{t=$4} /^ *50%/{m=$2} END{print e"\t"t"\t"r"\t"f"\t"x+0}'; done; done
  timeout 10 ab -q -k -n 3000 -c $c http://127.0.0.1/s.txt 2>/dev/null | awk -v e="statique	p	$c" '/^Failed/{f=$3} /^Requests per/{r=$4} /^Time per request/&&!t{t=$4} END{print e"\t"t"\t"r"\t"f"\t0"}'; done; done
IN
docker exec -i $C bash -s > brut/debordement.txt <<'IN'
for v in ub tb; do : > /var/log/nginx/error.log; for i in $(seq 40); do curl -s -m 12 -o /dev/null -w '%{http_code} %{time_total}\n' localhost/$v/l.php & done | awk -v v=$v '{n[$1]++; if($1!=200&&$2>m)m=$2} END{for(k in n)print v"\t"k"\t"n[k]"\t"m+0}'; wait
grep -oE '(connect\(\)[^,]*failed \([^)]*\)[^,]*|upstream timed out[^,]*)' /var/log/nginx/error.log | sort | uniq -c | sed "s/^/$v	journal	/"; sleep 6; done; cat /proc/sys/net/core/somaxconn | sed 's/^/somaxconn	/'
IN
docker exec -i $C bash -s > brut/immobilise.tsv <<'IN'
for v in f0 f; do for r in 1 2 3; do ab -q -n 400 -c 32 http://127.0.0.1/$v/p.php >/dev/null 2>&1 || true; sleep 1
for i in $(seq 12); do curl -s -m 8 -o /dev/null -w "$v\t%{http_code}\t%{time_total}\n" http://127.0.0.1/$v/p.php & done; wait; sleep 1; done; done
IN
wc -l brut/mesures.tsv; cat brut/debordement.txt
