#!/bin/bash
# run.sh [passages] : voir PROTOCOLE.md (environ une minute)
set -eu
cd "$(dirname "$0")"; P=autoreseau; ICI=$PWD; N=${1:-40}
mkdir .verrou 2>/dev/null || { echo "banc déjà en cours (.verrou)"; exit 1; }
menage() { docker rm -f $P-db $P-redis >/dev/null 2>&1 || true; docker network rm $P-net >/dev/null 2>&1 || true; rmdir "$ICI/.verrou" 2>/dev/null || true; }
trap menage EXIT; mkdir -p brut; docker network create $P-net >/dev/null
docker run -d --name $P-db --network $P-net --tmpfs /var/lib/mysql -e MARIADB_DATABASE=wp -e MARIADB_ROOT_PASSWORD=banc mariadb:11.4 --max-allowed-packet=64M >/dev/null
docker run -d --name $P-redis --network container:$P-db redis:8.10.2 redis-server --save '' >/dev/null
p() { docker run --rm --network "$1" -v "$ICI":/b:ro phpbanc-fpm php -d memory_limit=1G /b/mesure.php "$2" "$3" "$3" $N; }
i=0; until docker run --rm --network $P-net phpbanc-fpm php -r 'mysqli_report(0); exit(@mysqli_connect("'$P-db'","root","banc","wp")?0:1);' >/dev/null 2>&1; do i=$((i+1)); [ $i -lt 40 ] || { echo "ÉCHEC : base injoignable"; exit 1; }; sleep 1; done
p $P-net prepare $P-db | tee brut/tailles.txt
{ docker exec $P-db mariadb --version; docker run --rm phpbanc-fpm php -r 'echo "PHP ", PHP_VERSION, " ; phpredis ", phpversion("redis"), " ; igbinary ", phpversion("igbinary"), " ; Redis 8.10.2\n";'; } > brut/versions.txt
p container:$P-db local 127.0.0.1 > brut/mesures.tsv
docker run --rm --cap-add NET_ADMIN --network container:$P-db phpbanc-fpm bash -c 'ip link set dev eth0 mtu 1500; ethtool -K eth0 tso off gso off 2>/dev/null; tc qdisc add dev eth0 root netem delay 500us rate 1gbit limit 20000; tc qdisc show dev eth0 | head -1' > brut/reglages.txt
p $P-net distant $P-db >> brut/mesures.tsv; wc -l brut/mesures.tsv
