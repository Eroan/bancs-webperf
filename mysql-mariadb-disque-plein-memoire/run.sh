#!/bin/bash
# Disque plein, mémoire insuffisante, fichier de table abîmé : que disent le client et le journal ?
cd "$(dirname "$0")"; P=${PREFIXE:-banc-bdd}; MDP=$(head -c 12 /dev/urandom | xxd -p)
attend() { for i in $(seq 60); do docker exec "$1" sh -c "$2 -h127.0.0.1 -uroot -p\$MDP -e 'select 1'" >/dev/null 2>&1 && return 0; sleep 1; done; echo "ÉCHEC : base injoignable"; docker logs --tail 5 "$1" 2>&1; return 1; }
un() { # image, client, taille du disque, options
  local n="$P-$(echo "$1" | tr ':.' '--')" img=$1 c=$2 t=$3; shift 3; docker rm -f "$n" >/dev/null 2>&1
  echo; echo "################ $img"; docker run -d --name "$n" --tmpfs /var/lib/mysql:size=$t -e MDP=$MDP -e MYSQL_ROOT_PASSWORD=$MDP -e MARIADB_ROOT_PASSWORD=$MDP "$img" "$@" >/dev/null; attend "$n" $c || return
  q() { # rend le texte, garde le code de sortie dans $code (124 : délai dépassé)
    docker exec "$n" sh -c "timeout ${T:-20} $c -h127.0.0.1 -uroot -p\$MDP -N -e \"$1\" > /tmp/o 2>&1; echo \$? > /tmp/c; grep -v 'Using a password' /tmp/o"; code=$(docker exec "$n" cat /tmp/c); }
  q "select version()"; q "create database b; create table b.t (id int auto_increment primary key, v longblob) engine=InnoDB; insert into b.t (v) values (repeat('x',1000000))"
  docker exec "$n" sh -c 'head -c 150000000 /dev/zero > /var/lib/mysql/lest.bin'
  echo "### 1. disque rempli par des insertions de 1 Mo (binlog compris)"
  T=60 q "$(for i in $(seq 6); do echo "insert into b.t (v) select v from b.t;"; done)"; for i in $(seq 12); do T=12 q "insert into b.t (v) select v from b.t limit 40"; [ "$code" = 0 ] || break; done; echo "insertion n°$i : code $code (124 : sans réponse en 12 s)"
  docker exec "$n" df -h /var/lib/mysql | tail -1
  [ "$(docker inspect -f '{{.State.Running}}' "$n")" = true ] || { docker inspect -f 'LE SERVEUR S EST ARRÊTÉ : code {{.State.ExitCode}}, OOMKilled {{.State.OOMKilled}}' "$n"; docker logs "$n" 2>&1 | grep -E 'ERROR|signal|Assert' | cut -c1-260 | head -8; docker rm -f "$n" >/dev/null; return; }
  T=8 q "select count(*) from b.t"; echo "lecture : code $code"; T=8 q "show binary logs"; echo "SHOW BINARY LOGS : code $code"; T=8 q "purge binary logs before now()"; echo "PURGE BINARY LOGS : code $code"
  docker logs "$n" 2>&1 | grep -iE 'full|no space|errno: 28|errcode: 28' | grep -v 'Physically writing' | cut -c1-260 | sort -u | head -6
  echo "### 2. 150 Mo libérés à côté de la base (fichier étranger supprimé)"; docker exec "$n" rm /var/lib/mysql/lest.bin; d=$(date +%s); while [ $(( $(date +%s) - d )) -lt 100 ]; do T=5 q "insert into b.t (v) values ('apres')"; [ "$code" = 0 ] && break; sleep 3; done; echo "première insertion acceptée après $(( $(date +%s) - d )) s : code $code"
  T=20 q "flush binary logs; purge binary logs before now() + interval 1 second"; echo "FLUSH puis PURGE BINARY LOGS : code $code"; docker exec "$n" df -h /var/lib/mysql | tail -1
  docker rm -f "$n" >/dev/null
}
if [ "${1:-disque}" = disque ]; then
un mariadb:11.4 mariadb 450m --log-bin --innodb-log-file-size=32M --innodb-buffer-pool-size=64M
un mysql:8.4 mysql 740m --innodb-redo-log-capacity=32M --innodb-buffer-pool-size=64M --mysqlx=OFF
fi; [ "${1:-memoire}" = memoire ] || exit 0
echo; echo "################ mémoire : mariadb:11.4 dans 450 Mo, buffer pool de 1 Go"; n=$P-mem; docker rm -f $n >/dev/null 2>&1
docker run -d --name $n -m 450m --memory-swap 450m -e MDP=$MDP -e MARIADB_ROOT_PASSWORD=$MDP mariadb:11.4 --innodb-buffer-pool-size=1G --innodb-log-file-size=64M >/dev/null; attend $n mariadb && {
echo "démarrée, mémoire occupée : $(docker stats --no-stream --format '{{.MemUsage}}' $n)"
docker exec $n sh -c 'mariadb -h127.0.0.1 -uroot -p$MDP -e "create database b; create table b.t (id int auto_increment primary key, v longblob); insert into b.t (v) values (repeat(char(120),1000000))"; for i in 1 2 3 4 5 6 7 8 9; do timeout 60 mariadb -h127.0.0.1 -uroot -p$MDP -e "insert into b.t (v) select v from b.t" 2>&1 || break; done; echo "arrêt au doublement n°$i"'; }; sleep 1
docker inspect -f 'état {{.State.Status}}, OOMKilled {{.State.OOMKilled}}, code {{.State.ExitCode}}' $n; echo "-- dernières lignes du journal"; docker logs --tail 3 $n 2>&1 | cut -c1-200
echo "-- redémarrage"; docker update -m 1g --memory-swap 1g $n >/dev/null; docker start $n >/dev/null; sleep 8; docker logs --since 9s $n 2>&1 | grep -iE 'crash|recover|ready' | cut -c1-200 | head -5
echo; echo "################ table abîmée : mariadb:11.4"; attend $n mariadb && { docker exec $n sh -c 'mariadb -h127.0.0.1 -uroot -p$MDP -e "create database if not exists b; create table b.u (id int auto_increment primary key, v varchar(200)); insert into b.u (v) values (repeat(\"y\",200)); $(for i in 1 2 3 4 5 6 7 8 9 10 11 12; do echo "insert into b.u (v) select v from b.u;"; done) flush tables b.u for export; unlock tables;"'; docker stop $n >/dev/null
docker start $n >/dev/null; docker stop $n >/dev/null; docker cp $n:/var/lib/mysql/b/u.ibd /tmp/$P-u.ibd; dd if=/dev/urandom of=/tmp/$P-u.ibd bs=16384 seek=5 count=3 conv=notrunc 2>/dev/null; docker cp /tmp/$P-u.ibd $n:/var/lib/mysql/b/u.ibd; rm -f /tmp/$P-u.ibd; docker start $n >/dev/null; docker exec $n chown mysql:mysql /var/lib/mysql/b/u.ibd; attend $n mariadb
docker exec $n sh -c 'mariadb-check -h127.0.0.1 -uroot -p$MDP b u; mariadb -h127.0.0.1 -uroot -p$MDP -e "select count(v) from b.u" 2>&1; mariadb -h127.0.0.1 -uroot -p$MDP -N -e "select count(*) from b.t" 2>&1'; docker logs --since 20s $n 2>&1 | grep -iE 'corrupt|checksum|page' | cut -c1-240 | sort -u | head -5; docker inspect -f 'état {{.State.Status}}' $n; }
docker rm -f $n >/dev/null
