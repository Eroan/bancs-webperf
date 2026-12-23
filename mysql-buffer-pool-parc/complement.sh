#!/bin/bash
# complement.sh : recherche sur la grosse table, puis cache des tables avec huit clients (voir PROTOCOLE.md)
set -eu
cd "$(dirname "$0")"; ICI=$PWD; P=bpbanc; sed -n '/^mkdir .verrou/p;/^menage()/p;/^trap menage/p;/^d() {/p;/^db() {/p;/^arret() {/p' run.sh | sed 's/--cpus 4/--cpus 8/' > .fonctions; . ./.fonctions; rm -f .fonctions   # source <(…) ne charge rien sous bash 3.2
db --innodb-buffer-pool-size=2G --innodb-flush-log-at-trx-commit=0 --innodb-redo-log-capacity=2G
d /b/genere.php $P-db gros 110000 >/dev/null & for k in $(seq 1 14); do d /b/genere.php $P-db s$k 2000 >/dev/null & done; wait; arret
: > brut/recherche.tsv; for m in 128M 2G 128M 2G; do db --innodb-buffer-pool-size=$m; d /b/recherche.php $P-db $m >> brut/recherche.tsv; arret; done
: > brut/simultane.tsv; for t in 1 2; do for r in "4000 16" "4000 1" "24000 16"; do set -- $r; db --innodb-buffer-pool-size=2G --table-open-cache=$1 --table-open-cache-instances=$2 --table-definition-cache=2000 --open-files-limit=65000; d /b/tables.php $P-db x 0 1000 1 >/dev/null
  for c in 1 2 3 4 5 6 7 8; do d /b/tables.php $P-db "$1 / $2" "$t-$c" 200 1500 > brut/.c$c & done; wait; cat brut/.c? >> brut/simultane.tsv; rm -f brut/.c?; echo "memoire	$1 / $2	$t	$(docker exec $P-db sh -c 'grep VmRSS /proc/1/status' | tr -dc 0-9)" >> brut/simultane.tsv; arret; done; done; wc -l brut/recherche.tsv brut/simultane.tsv
