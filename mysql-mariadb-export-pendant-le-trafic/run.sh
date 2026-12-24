#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md
set -eu
cd "$(dirname "$0")"; P=export; N=${1:-5}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker ps -aq --filter "name=^$P-" | xargs docker rm -f -v >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rm -rf .tmp; rmdir .verrou 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut .tmp; chmod 777 .tmp; docker network create $P-net >/dev/null; : > brut/versions.txt; : > brut/exports.tsv; : > brut/pages.tsv
docker run -d --name $P-mariadb --network $P-net --cpuset-cpus 0-1 --tmpfs /var/lib/mysql --tmpfs /sortie:mode=1777 -e MARIADB_ROOT_PASSWORD=banc -e MARIADB_DATABASE=wp mariadb:11.4 --innodb-buffer-pool-size=2G --innodb-log-file-size=512M >/dev/null
docker run -d --name $P-mysql --network $P-net --cpuset-cpus 0-1 --tmpfs /var/lib/mysql --tmpfs /sortie:mode=1777 -e MYSQL_ROOT_PASSWORD=banc -e MYSQL_DATABASE=wp mysql:8.4 --innodb-buffer-pool-size=2G --innodb-redo-log-capacity=1G --skip-log-bin >/dev/null
docker run -d --name $P-php --network $P-net --cpuset-cpus 4-9 -v "$PWD":/b:ro -v "$PWD/.tmp":/t --entrypoint sleep wordpress:cli-php8.4 86400 >/dev/null
sql() { docker exec -i $P-$1 $1 -uroot -pbanc wp -N "${@:2}" 2>/dev/null; }
for s in mariadb mysql; do i=0; until docker exec $P-php php -r 'mysqli_report(0); exit(@mysqli_connect($argv[1], "root", "banc", "wp") ? 0 : 1);' $P-$s 2>/dev/null; do i=$((i+1)); [ $i -lt 90 ] || { echo "ÉCHEC : $s injoignable"; exit 1; }; sleep 1; done
  docker exec -i $P-$s $s -uroot -pbanc wp < donnees.sql >/dev/null 2>.tmp/charge.err || { echo "ÉCHEC : chargement de $s"; tail -3 .tmp/charge.err; exit 1; }; echo "$s $(sql $s -e "select version(), (select count(*) from wp_postmeta), (select round(sum(data_length + index_length) / 1e6) from information_schema.tables where table_schema = 'wp')" | tr '\t' ' ')" | tee -a brut/versions.txt; done
commande() { # serveur, cas : l'export tel qu'une sauvegarde l'écrit, sur le serveur
  local d=mariadb-dump; [ $1 = mysql ] && d=mysqldump; d="$d -uroot -pbanc"
  case $2 in
    aucun) echo 'sleep 6';;
    defaut) echo "$d wp > /sortie/x";;
    unique) echo "$d --single-transaction wp > /sortie/x";;
    gzip) echo "$d --single-transaction wp | gzip > /sortie/x";;
    zstd) echo "$d --single-transaction wp | zstd -q -3 > /sortie/x";;
    zstd-nice) echo "nice -n 19 $d --single-transaction wp | nice -n 19 zstd -q -3 > /sortie/x";;
    backup) echo "mariadb-backup --backup --stream=xbstream -uroot -pbanc --datadir=/var/lib/mysql 2>/tmp/backup.log > /sortie/x";; esac; }
passage() { # serveur, cas, passage : la charge couvre l'export et trois secondes de chaque côté
  rm -f .tmp/c.*; sql $1 -e 'TRUNCATE commandes' ; docker exec $P-php sh -c "for k in 0 1 2 3; do php /b/charge.php $P-$1 60 /t/c \$k & done; wait" >/dev/null 2>&1 & local ch=$!; sleep 3
  local r; r=$(docker exec $P-$1 bash -c "set -o pipefail; a=\$(date +%s.%N); { $(commande $1 $2); } 2>/tmp/err; c=\$?; b=\$(date +%s.%N); echo \"\$a \$b \$c \$(stat -c %s /sortie/x 2>/dev/null || echo 0)\"; rm -f /sortie/x"); sleep 3
  docker exec $P-php sh -c 'pkill php' || true; wait $ch 2>/dev/null || true; set -- $1 $2 $3 $r; [ "$6" = 0 ] || { echo "ÉCHEC : $1 $2 code $6"; docker exec $P-$1 tail -3 /tmp/err; exit 1; }
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' $1 $2 $3 $4 $5 $7 >> brut/exports.tsv; cat .tmp/c.* | awk -v m=$1 -v c=$2 -v p=$3 -v a=$4 -v b=$5 'BEGIN {OFS="\t"; CONVFMT = "%.4f"} $1 >= a - .5 && $1 <= b && NF == 4 {print m, c, p, sprintf("%.2f", $1 - a), $2, $3, $4}' >> brut/pages.tsv; }
passage mariadb aucun 0; passage mysql aucun 0
for p in $(seq "$N"); do for x in $(printf '%s\n' mariadb:aucun mariadb:defaut mariadb:unique mariadb:gzip mariadb:zstd mariadb:zstd-nice mariadb:backup mysql:aucun mysql:defaut mysql:unique mysql:gzip mysql:zstd | sort -R); do passage ${x%:*} ${x#*:} $p; done; done
wc -l brut/exports.tsv brut/pages.tsv
