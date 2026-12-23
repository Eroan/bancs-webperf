#!/bin/bash
# run.sh : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=interbanc; ICI=$PWD
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-mysql $P-mariadb >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf "$ICI/.tmp"; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null
docker run -d --name $P-mysql --network $P-net --tmpfs /var/lib/mysql -e MYSQL_ROOT_PASSWORD=banc -e MYSQL_DATABASE=banc mysql:8.4 >/dev/null
docker run -d --name $P-mariadb --network $P-net --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=banc mariadb:11.4 >/dev/null
serie() { s=$1; mkdir -p .tmp/$s; i=0; d() { docker run --rm --network $P-net -v "$ICI":/b:ro -v "$ICI/.tmp/$s":/r phpbanc-fpm "$@"; }
  until d php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-$s'","root","banc","banc")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 60 ] || { echo "ÉCHEC : $s injoignable"; return 1; }; sleep 1; done
  cat > .tmp/$s/prepare.php <<'X'
<?php require '/b/commun.php'; $c = cnx($argv[1]); q($c, 'DROP TABLE IF EXISTS stock'); q($c, 'DROP TABLE IF EXISTS journal'); q($c, 'CREATE TABLE stock (id int PRIMARY KEY, ref varchar(20), qte int) ENGINE=InnoDB'); q($c, 'CREATE TABLE journal (id int AUTO_INCREMENT PRIMARY KEY, texte varchar(20)) ENGINE=InnoDB'); for ($i = 1; $i <= 1000; $i++) q($c, "INSERT INTO stock VALUES ($i, 'R$i', 1000000)");
X
  cat > .tmp/$s/reste.php <<'X'
<?php require '/b/commun.php'; echo "vendus\t", q(cnx($argv[1]), 'SELECT 10 * 1000000 - SUM(qte) FROM stock WHERE id <= 10')->fetch_row()[0], "\n";
X
  : > brut/$s-charge.tsv
  for m in desordre ordre reprise; do d php /r/prepare.php $P-$s; rm -f .tmp/$s/go; for k in $(seq 20); do echo "php /b/client.php $P-$s $m $k &"; done > .tmp/$s/tous.sh; echo wait >> .tmp/$s/tous.sh
    (sleep 1.5; touch .tmp/$s/go) & d sh /r/tous.sh >> brut/$s-charge.tsv; d php /r/reste.php $P-$s | sed "s/^/$m	/" >> brut/$s-charge.tsv; done
  d php /r/prepare.php $P-$s; d php /b/cas.php $P-$s > brut/$s-cas.tsv; }
serie mysql & A=$!; wait $A; serie mariadb; wc -l brut/*
