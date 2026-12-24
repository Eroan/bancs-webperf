#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=jlent; N=${1:-9}; Q=${Q:-60000}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir .verrou 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null; : > brut/versions.txt; : > brut/mesures.tsv
image() { case $1 in mariadb*) echo mariadb:11.4;; *) echo mysql:8.4;; esac; }
client() { case $1 in mariadb*) echo mariadb;; *) echo mysql;; esac; }
# quatre serveurs : performance_schema dans son état d'usine, puis dans l'autre
for s in "mariadb OFF" "mariadb-ps ON" "mysql ON" "mysql-ps OFF"; do set -- $s
  docker run -d --name $P-$1 --network $P-net --cpuset-cpus 0-1 --tmpfs /var/lib/mysql -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp -e MYSQL_ROOT_PASSWORD=banc -e MYSQL_DATABASE=wp "$(image $1)" --performance-schema=$2 --innodb-buffer-pool-size=512M --skip-log-bin --max-connections=60 >/dev/null
  docker run -d --name $P-c-$1 --network $P-net --cpuset-cpus 4-9 -v "$PWD":/b:ro --entrypoint sleep "$(image $1)" 86400 >/dev/null; done
docker cp requetes.sql $P-c-mariadb:/tmp/requetes.sql >/dev/null; docker exec -u 0 $P-c-mariadb chmod 644 /tmp/requetes.sql   # mariadb-slap refuse un fichier du dossier monté
sql() { docker exec -i $P-c-$1 $(client $1) -h$P-$1 -uroot -pbanc wp -N "${@:2}" 2>/dev/null; }
for s in mariadb mariadb-ps mysql mysql-ps; do i=0; until sql $s -e 'select 1' >/dev/null; do i=$((i+1)); [ $i -lt 90 ] || { echo "ÉCHEC : $s injoignable"; exit 1; }; sleep 1; done
  sql $s < donnees.sql >/dev/null; echo "$s $(sql $s -e "select version(), @@performance_schema, (select count(*) from wp_postmeta)" | tr '\t' ' ')" | tee -a brut/versions.txt; done
regle() { # serveur, cas
  local V="SET GLOBAL slow_query_log=0; SET GLOBAL general_log=0; SET GLOBAL long_query_time=10; SET GLOBAL log_queries_not_using_indexes=0; SET GLOBAL slow_query_log_file='/tmp/lent.log'; SET GLOBAL general_log_file='/tmp/general.log';" D
  case $1 in mariadb*) D="SET GLOBAL log_slow_verbosity='query_plan,explain';"; V="$V SET GLOBAL log_slow_verbosity='';";; *) D="SET GLOBAL log_slow_extra=1;"; V="$V SET GLOBAL log_slow_extra=0;";; esac
  case $2 in temoin|schema) ;; demi) V="$V SET GLOBAL long_query_time=0.5; SET GLOBAL slow_query_log=1;";; zero) V="$V SET GLOBAL long_query_time=0; SET GLOBAL slow_query_log=1;";; detail) V="$V $D SET GLOBAL long_query_time=0; SET GLOBAL slow_query_log=1;";; general) V="$V SET GLOBAL general_log=1;";; esac
  docker exec $P-$1 sh -c 'rm -f /tmp/lent.log /tmp/general.log'; sql $1 -e "$V FLUSH LOGS;" >/dev/null; }
mesure() { # serveur, cas affiché, passage
  local d; d=$(docker exec $P-c-mariadb mariadb-slap -h$P-$1 -uroot -pbanc --skip-ssl --create-schema=wp --no-drop --query=/tmp/requetes.sql --delimiter=';' --concurrency=8 --number-of-queries=$Q 2>/dev/null | awk '/Average number of seconds/ {print $(NF-1)}')
  local o; o=$(docker exec $P-$1 sh -c 'cat /tmp/lent.log /tmp/general.log 2>/dev/null | wc -c')
  [ -n "$d" ] || { echo "ÉCHEC : charge muette ($1 $2)"; exit 1; }
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "${1%-ps}" "$2" "$3" "$Q" "$d" "$o" >> brut/mesures.tsv; }
for s in mariadb mariadb-ps mysql mysql-ps; do regle $s temoin; mesure $s chauffe 0; done
for p in $(seq "$N"); do for s in mariadb mysql; do for c in $(printf '%s\n' temoin demi zero detail general schema | sort -R); do
  if [ $c = schema ]; then regle $s-ps temoin; mesure $s-ps schema $p; else regle $s $c; mesure $s $c $p; fi; done; done; done
wc -l brut/mesures.tsv
