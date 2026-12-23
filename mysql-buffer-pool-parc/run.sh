#!/bin/bash
# run.sh [pages mesurées] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=bpbanc; ICI=$PWD; N=${1:-1500}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db >/dev/null 2>&1 || true; docker volume rm $P-data >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; docker volume create $P-data >/dev/null
d() { docker run --rm --network $P-net -v "$ICI":/b:ro phpbanc-fpm php "$@"; }
# données sur le disque de la VM (volume), O_DIRECT : une page absente du pool est vraiment relue
db() { docker rm -f $P-db >/dev/null 2>&1 || true; docker run -d --name $P-db --network $P-net --cpus 4 -v $P-data:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=banc mysql:8.4 --skip-log-bin --innodb-flush-method=O_DIRECT --innodb-buffer-pool-load-at-startup=OFF --innodb-buffer-pool-dump-at-shutdown=OFF "$@" >/dev/null; i=0; until d -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","root","banc")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 90 ] || { echo "ÉCHEC : base injoignable"; docker logs --tail 5 $P-db; exit 1; }; sleep 0.5; done; }
arret() { docker stop -t 60 $P-db >/dev/null; }
db --innodb-buffer-pool-size=2G --innodb-flush-log-at-trx-commit=0 --innodb-redo-log-capacity=2G; : > brut/bases.tsv
for k in $(seq 1 7); do d /b/genere.php $P-db s$k 2000 > brut/.s$k & done; d /b/genere.php $P-db gros 110000 > brut/.gros & for k in $(seq 8 14); do d /b/genere.php $P-db s$k 2000 > brut/.s$k & done; wait; cat brut/.gros brut/.s* > brut/bases.tsv; rm -f brut/.gros brut/.s*; docker exec $P-db mysqld --version | sed 's/^.*Ver /MySQL /' > brut/versions.txt; arret
: > brut/pages.tsv; for t in 1 2; do for m in 128M 512M 2G; do db --innodb-buffer-pool-size=$m; d /b/pages.php $P-db $m $t 1500 $N >> brut/pages.tsv; arret; done; done
: > brut/tables.tsv; for t in 1 2; do for r in "4000 16" "4000 1" "400 16" "24000 16"; do set -- $r; db --innodb-buffer-pool-size=2G --table-open-cache=$1 --table-open-cache-instances=$2 --table-definition-cache=2000 --open-files-limit=65000; d /b/tables.php $P-db "$1 / $2" $t 2500 $N >> brut/tables.tsv; [ $t = 1 ] && d -r '$c = mysqli_connect("'$P-db'","root","banc"); echo implode(" ", $c->query("SELECT @@table_open_cache, @@table_open_cache_instances, @@table_definition_cache, @@open_files_limit")->fetch_row()), "\n";' >> brut/versions.txt; arret; done; done
wc -l brut/*.tsv
