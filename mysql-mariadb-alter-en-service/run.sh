#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=alterbanc; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-mysql $P-mariadb $P-mariadb1011 >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null
lance() { case $1 in mysql) set -- "$1" mysql:8.4 MYSQL --skip-log-bin;; mariadb) set -- "$1" mariadb:11.4 MARIADB --skip-log-bin;; mariadb1011) set -- "$1" mariadb:10.11 MARIADB --skip-log-bin;; esac
  docker run -d --name $P-$1 --network $P-net --tmpfs /var/lib/mysql:size=3g -e $3_ROOT_PASSWORD=banc -e $3_DATABASE=banc $2 $4 --innodb-buffer-pool-size=1G >/dev/null; }
serie() { s=$1; lance $s; mkdir -p .tmp/$s; i=0
  until docker run --rm --network $P-net phpbanc-fpm php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-$s'","root","banc","banc")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : $s injoignable"; return 1; }; sleep 1; done
  d() { docker run --rm --network $P-net -v "$ICI":/b:ro -v "$ICI/.tmp/$s":/r phpbanc-fpm php "$@"; }
  d /b/genere.php $P-$s 1500000 > brut/$s-table.tsv
  d /b/sonde.php $P-$s lecture > brut/$s-lecture.tsv & d /b/sonde.php $P-$s ecriture > brut/$s-ecriture.tsv &
  d /b/cas.php $P-$s $s > brut/$s-cas.tsv || true; touch .tmp/$s/fin; wait; docker rm -f $P-$s >/dev/null; }
# l'un après l'autre : les durées de modification sont comparées
for s in ${*:-mysql mariadb mariadb1011}; do serie $s; done; cat brut/*-table.tsv; wc -l brut/*-cas.tsv
