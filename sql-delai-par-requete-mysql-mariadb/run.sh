#!/bin/bash
# Rejoue le banc. Prérequis : Docker. Quatre moteurs, un à la fois, sur un réseau Docker, attente depuis un client.
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p brut; : > brut/releve.tsv
P=edl-obs-sql
menage(){ docker rm -f $P >/dev/null 2>&1 || true; }
trap menage EXIT
for image in mysql:8.4 mysql:9.7 mariadb:11.4 mariadb:12.3; do
  menage
  docker run -d --name $P --tmpfs /var/lib/mysql -e MYSQL_ROOT_PASSWORD=banc -e MARIADB_ROOT_PASSWORD=banc $image >/dev/null
  client=mysql; case $image in mariadb*) client=mariadb;; esac
  for i in $(seq 1 90); do docker exec $P $client -h127.0.0.1 -uroot -pbanc -e 'SELECT 1' >/dev/null 2>&1 && break; sleep 1; done
  v=$(docker exec $P $client -h127.0.0.1 -uroot -pbanc -N -e 'SELECT VERSION()' 2>/dev/null)
  # Une jointure croisée calculée, pas SLEEP() : SLEEP rend 1 sans erreur quand il est interrompu.
  LENTE='COUNT(*) FROM information_schema.COLLATIONS a, information_schema.COLLATIONS b, information_schema.COLLATIONS c, information_schema.COLLATIONS d WHERE CRC32(CONCAT(a.COLLATION_NAME, b.COLLATION_NAME, c.COLLATION_NAME, d.COLLATION_NAME)) = 3'
  essai(){
    local debut fin s
    debut=$(python3 -c 'import time; print(time.time())')
    s=$( (docker exec $P timeout 8 $client -h127.0.0.1 -uroot -pbanc -N --show-warnings -e "$2" 2>&1 || true) | { grep -v 'Using a password' || true; } | tr '\n' ' ' | cut -c1-170)
    fin=$(python3 -c 'import time; print(time.time())')
    printf '%s\t%s\t%s\t%s\n' "$image ($v)" "$1" "$(python3 verdict.py "$debut" "$fin" "$s")" "$s" >> brut/releve.tsv
    docker exec $P $client -h127.0.0.1 -uroot -pbanc -N -e "SELECT CONCAT('KILL ', ID, ';') FROM information_schema.PROCESSLIST WHERE INFO LIKE 'SELECT%CRC32%' AND ID <> CONNECTION_ID()" 2>/dev/null | docker exec -i $P $client -h127.0.0.1 -uroot -pbanc >/dev/null 2>&1 || true
  }
  essai 'aucun délai (témoin)' "SELECT $LENTE"
  essai 'indication MAX_EXECUTION_TIME(1000)' "SELECT /*+ MAX_EXECUTION_TIME(1000) */ $LENTE"
  essai 'SET STATEMENT max_statement_time=1 FOR' "SET STATEMENT max_statement_time=1 FOR SELECT $LENTE"
  essai 'SET SESSION max_execution_time=1000' "SET SESSION max_execution_time=1000; SELECT $LENTE"
  essai 'SET SESSION max_statement_time=1' "SET SESSION max_statement_time=1; SELECT $LENTE"
done
python3 synthese.py
