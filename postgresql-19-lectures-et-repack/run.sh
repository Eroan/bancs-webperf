#!/bin/bash
# run.sh [tours] : prépare les deux volumes, mesure, synthétise, retire ce qu'il a créé. Voir PROTOCOLE.md.
set -u
cd "$(dirname "$0")"; T="${1:-5}"; PFX=pg19banc
psqlc() { docker exec "$1" psql -U postgres -X -At "${@:2}"; }
demarre() { # $1 nom, $2 version, $3.. options
  docker rm -f "$1" >/dev/null 2>&1; docker run -d --name "$1" --security-opt seccomp=unconfined -v "$PFX-${2//./-}":/var/lib/postgresql -e POSTGRES_HOST_AUTH_METHOD=trust "postgres:$2" "${@:3}" >/dev/null
  local i=0; until docker exec "$1" psql -h 127.0.0.1 -U postgres -Atc 'select 1' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 240 ] || { echo "ÉCHEC : $2 ne démarre pas"; docker logs "$1" | tail -5; exit 1; }; sleep 0.5; done; }
prepare() { demarre "$PFX-init-${1//./-}" "$1"; docker exec "$PFX-init-${1//./-}" pgbench -U postgres -i -s 100 -q postgres >/dev/null 2>&1
  psqlc "$PFX-init-${1//./-}" -c 'VACUUM (ANALYZE) pgbench_accounts' -c CHECKPOINT >/dev/null
  echo "# $1 : $(psqlc "$PFX-init-${1//./-}" -c "select version()" | cut -d' ' -f1-2), $(psqlc "$PFX-init-${1//./-}" -c 'select count(*) from pgbench_accounts') lignes, $(psqlc "$PFX-init-${1//./-}" -c "select pg_size_pretty(pg_relation_size('pgbench_accounts'))"), sommes de contrôle $(psqlc "$PFX-init-${1//./-}" -c 'show data_checksums'), jit $(psqlc "$PFX-init-${1//./-}" -c 'show jit')"
  docker stop "$PFX-init-${1//./-}" >/dev/null; docker rm "$PFX-init-${1//./-}" >/dev/null; }
froid() { docker run --rm --privileged alpine:3.24 sh -c 'sync; echo 3 > /proc/sys/vm/drop_caches'; }
Q="SELECT count(*) FROM pgbench_accounts WHERE abalance <> 0"
t() { psqlc "$PFX-run" -c "SET max_parallel_workers_per_gather = $1" -c '\timing on' -c "$Q" | grep -oE 'Time: [0-9.]+' | cut -d' ' -f2; }
lance() { demarre "$PFX-run" "$1" -c "io_method=$2" ${3:+-c "jit=$3"}
  local r; r=$(psqlc "$PFX-run" -c "select current_setting('io_method')||' '||coalesce(current_setting('io_workers',true),'min '||current_setting('io_min_workers',true)||' max '||current_setting('io_max_workers',true))")
  froid; local a b c; a=$(t 0); b=$(t 0); froid; c=$(t 2)
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$tour" "$1" "$2${3:+, jit $3}" "$r" "$a" "$b" "$c" >> brut/lectures.tsv; docker rm -f "$PFX-run" >/dev/null; }
mkdir -p brut; : > brut/lectures.tsv; : > brut/repack.tsv
{ prepare 18.7 & prepare 19.0 & wait; } > brut/preparation.txt; cat brut/preparation.txt
for tour in $(seq 0 "$T"); do for v in "18.7 sync" "18.7 sync off" "18.7 worker off" "19.0 sync" "18.7 worker" "19.0 worker" "19.0 io_uring"; do lance $v; done; done
demarre "$PFX-run" 19.0; N="$PFX-run"
docker exec "$N" sh -c 'createdb -U postgres r && pgbench -U postgres -i -s 20 -q r >/dev/null 2>&1; printf "%s\n" "\\set a random(1, 2000000)" "UPDATE pgbench_accounts SET abalance = abalance + 1 WHERE aid = :a;" > /tmp/e.sql'
op() { # $1 passage, $2 nom, $3 commande
  docker exec "$N" sh -c 'rm -f /tmp/j.*'; docker exec "$N" pgbench -U postgres -n -c 2 -j 2 -T 12 -l --log-prefix=/tmp/j -f /tmp/e.sql r > /tmp/$PFX.txt 2>&1 & local pid=$!
  sleep 3; local d=0; [ -z "$3" ] || d=$(docker exec "$N" psql -U postgres -X -At -d r -c '\timing on' -c "$3" 2>&1 | tee -a brut/repack-journal.txt | grep -oE 'Time: [0-9.]+' | cut -d' ' -f2); wait $pid
  printf '%s\t%s\t%s\t%s\n' "$1" "$2" "$d" "$(docker exec "$N" sh -c "cat /tmp/j.* | awk '{n++; if (\$3>m) m=\$3; if (\$3>s && \$3<m) s=\$3} END {printf \"%d\t%.1f\", n, m/1000}'")" >> brut/repack.tsv; }
: > brut/repack-journal.txt
for p in 1 2 3; do op $p temoin ''; op $p vacuum-full 'VACUUM FULL pgbench_accounts'; op $p repack 'REPACK pgbench_accounts'; op $p repack-concurrently 'REPACK (CONCURRENTLY) pgbench_accounts'; done
psqlc "$N" -d r -c "SET max_parallel_workers_per_gather = 0" -c "EXPLAIN (ANALYZE, IO) SELECT count(*) FROM pgbench_accounts WHERE abalance <> 0" > brut/explain-io.txt 2>&1
docker rm -f "$N" >/dev/null; docker volume rm "$PFX-18-7" "$PFX-19-0" >/dev/null
python3 synthese.py
