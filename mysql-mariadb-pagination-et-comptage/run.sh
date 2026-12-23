#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=pagebanc; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-mysql $P-mariadb >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null
docker run -d --name $P-mysql --network $P-net --tmpfs /var/lib/mysql:size=3g -e MYSQL_ROOT_PASSWORD=banc -e MYSQL_DATABASE=banc mysql:8.4 --skip-log-bin --innodb-buffer-pool-size=2G >/dev/null
docker run -d --name $P-mariadb --network $P-net --tmpfs /var/lib/mysql:size=3g -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=banc mariadb:11.4 --innodb-buffer-pool-size=2G >/dev/null
d() { docker run --rm --network $P-net -v "$ICI":/b:ro phpbanc-fpm php "$@"; }
prep() { i=0; until d -r 'mysqli_report(0); exit(@mysqli_connect("'$P-$1'","root","banc","banc")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : $1 injoignable"; return 1; }; sleep 1; done; d /b/genere.php $P-$1 > brut/$1-table.tsv; }
prep mysql & prep mariadb & wait
for s in mysql mariadb; do d /b/mesure.php $P-$s > brut/$s.tsv; done; wc -l brut/*
