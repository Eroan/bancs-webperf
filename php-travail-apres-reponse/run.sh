#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; PFX=phpapres; ICI=$PWD; N=${1:-10}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $PFX-fpm $PFX-apache $PFX-ls >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; : > brut/mesures.tsv
docker image inspect phpbanc-fpm >/dev/null 2>&1 || docker build -q -t phpbanc-fpm ../php-sessions-verrou >/dev/null
docker run -d --name $PFX-fpm phpbanc-fpm sleep 3600 >/dev/null
docker cp www $PFX-fpm:/www >/dev/null; docker cp client.sh $PFX-fpm:/client.sh >/dev/null; docker cp ../php-sessions-verrou/conf.sh $PFX-fpm:/conf.sh >/dev/null
docker exec $PFX-fpm bash /conf.sh 127.0.0.1; sleep 1
docker run -d --name $PFX-apache php:8.4-apache >/dev/null; docker cp www/r.php $PFX-apache:/var/www/html/r.php >/dev/null; docker cp client.sh $PFX-apache:/client.sh >/dev/null
docker run -d --name $PFX-ls litespeedtech/openlitespeed:1.9.6-lsphp84 >/dev/null; sleep 4
R=$(docker exec $PFX-ls sh -c 'ls -d /var/www/vhosts/localhost/html 2>/dev/null || echo /usr/local/lsws/Example/html'); docker cp www/r.php $PFX-ls:$R/r.php >/dev/null; docker cp client.sh $PFX-ls:/client.sh >/dev/null
{ docker exec $PFX-fpm php -r 'echo "PHP-FPM ", PHP_VERSION, "\n";'; docker exec $PFX-fpm nginx -v 2>&1; docker exec $PFX-apache sh -c 'apache2 -v | head -1; php -r "echo \"mod_php \", PHP_VERSION, \"\n\";"'; docker exec $PFX-ls sh -c '/usr/local/lsws/bin/openlitespeed -v | head -1; ls -d /usr/local/lsws/lsphp*'; } | tee brut/versions.txt
docker exec $PFX-fpm bash /client.sh http://127.0.0.1:8081 nginx-fpm "$N" > .tmp1 &
docker exec $PFX-apache bash /client.sh http://127.0.0.1 mod_php "$N" > .tmp2 &
docker exec $PFX-ls sh -c 'command -v curl' >/dev/null && docker exec $PFX-ls bash /client.sh http://127.0.0.1 litespeed "$N" > .tmp3 &
wait; cat .tmp1 .tmp2 .tmp3 > brut/mesures.tsv; rm -f .tmp1 .tmp2 .tmp3
