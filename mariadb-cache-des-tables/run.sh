#!/bin/bash
# run.sh [pages mesurées] : voir PROTOCOLE.md (environ 5 minutes)
set -eu
cd "$(dirname "$0")"; P=matab; ICI=$PWD; O=../mysql-buffer-pool-parc; N=${1:-1500}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db >/dev/null 2>&1 || true; docker volume rm $P-data >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; rm -f brut/*; docker network create $P-net >/dev/null; docker volume create $P-data >/dev/null
d() { docker run --rm --network $P-net -v "$ICI/$O":/b:ro phpbanc-fpm php "$@"; }
db() { docker rm -f $P-db >/dev/null 2>&1 || true; docker run -d --name $P-db --network $P-net --cpus $CPU -v $P-data:/var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc mariadb:11.4 --innodb-buffer-pool-size=1G --open-files-limit=65000 "$@" >/dev/null; i=0; until d -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","root","banc")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 90 ] || { echo "ÉCHEC : base injoignable"; docker logs --tail 5 $P-db; exit 1; }; sleep 0.5; done; }
arret() { docker stop -t 60 $P-db >/dev/null; }
sql() { docker exec $P-db mariadb -uroot -pbanc -Ne "$1"; }
CPU=4; db --innodb-flush-log-at-trx-commit=0; for k in 1 2 3 4 5 6 7 8 9 10 11 12 13 14; do d /b/genere.php $P-db s$k 200 > brut/.s$k & done; wait; cat brut/.s* > brut/bases.tsv; rm -f brut/.s*
sql "SELECT VERSION()" > brut/versions.txt; echo "usine : table_open_cache $(sql 'SELECT @@table_open_cache'), instances $(sql 'SELECT @@table_open_cache_instances'), table_definition_cache $(sql 'SELECT @@table_definition_cache')" >> brut/versions.txt; cat brut/versions.txt; arret
fin() { echo "etat	$1	$2	memoire	$(docker exec $P-db sh -c 'grep VmRSS /proc/1/status' | tr -dc 0-9)"; echo "etat	$1	$2	instances_actives	$(sql "SHOW GLOBAL STATUS LIKE 'Table_open_cache_active_instances'" | cut -f2)"; echo "etat	$1	$2	reglage	$(sql 'SELECT CONCAT(@@table_open_cache, "/", @@table_open_cache_instances, "/", @@table_definition_cache)')"; }
: > brut/seul.tsv; : > brut/huit.tsv
for t in 1 2; do for r in "2000 8 400" "2000 8 2000" "2000 1 2000" "400 8 2000" "400 1 2000" "8000 8 2000"; do set -- $r
  CPU=4; db --table-open-cache=$1 --table-open-cache-instances=$2 --table-definition-cache=$3; d /b/tables.php $P-db "$1 / $2 / $3" $t 2500 $N >> brut/seul.tsv; fin "$1 / $2 / $3" $t >> brut/seul.tsv; arret
  CPU=8; db --table-open-cache=$1 --table-open-cache-instances=$2 --table-definition-cache=$3; d /b/tables.php $P-db x 0 1000 1 >/dev/null; a=$(sql "SHOW GLOBAL STATUS LIKE 'Opened_tables'" | cut -f2)
  for c in 1 2 3 4 5 6 7 8; do d /b/tables.php $P-db "$1 / $2 / $3" "$t-$c" 200 $N > brut/.c$c & done; wait; grep -h '^page' brut/.c? >> brut/huit.tsv; rm -f brut/.c?
  echo "etat	$1 / $2 / $3	$t	ouvertes	$(( $(sql "SHOW GLOBAL STATUS LIKE 'Opened_tables'" | cut -f2) - a ))" >> brut/huit.tsv; fin "$1 / $2 / $3" $t >> brut/huit.tsv; arret; done; done; gzip -9 brut/huit.tsv; ls -l brut
