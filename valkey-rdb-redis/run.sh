#!/bin/bash
# Banc valkey-rdb-redis (non chronométré) : Valkey 9.2.1 démarré sur le dump.rdb écrit par un autre serveur.
# Volumes et conteneurs préfixés bw-rdb-, retirés en fin de banc.
set -uo pipefail
cd "$(dirname "$0")"
VK=valkey/valkey:9.2.1
H=$(date -u +%Y-%m-%dT%H-%M); J="brut/serie-$H.jsonl"; : > "$J"
e() { python3 -c 'import json,sys; print(json.dumps(dict(zip(sys.argv[1::2], sys.argv[2::2])), ensure_ascii=False))' "$@" >> "$J"; }
nettoie() { docker rm -f bw-rdb-ecrit bw-rdb-lit > /dev/null 2>&1; docker volume rm bw-rdb-redis8 bw-rdb-redis72 bw-rdb-valkey > /dev/null 2>&1; }
nettoie
for i in redis:8.12.1 redis:7.2.17 "$VK" alpine:3.24; do docker pull -q "$i" > /dev/null; done
attend() { for i in $(seq 1 20); do docker exec "$1" "$2" ping 2>/dev/null | grep -q PONG && return 0; sleep 1; done; return 1; }
ecrit() {  # $1 image, $2 volume, $3 client
  docker run -d --name bw-rdb-ecrit -v "$2":/data "$1" > /dev/null; attend bw-rdb-ecrit "$3"
  docker exec bw-rdb-ecrit "$3" set cle valeur > /dev/null; docker exec bw-rdb-ecrit "$3" save > /dev/null
  local v; v=$(docker exec bw-rdb-ecrit sh -c "\$(echo $3 | sed 's/-cli/-server/') --version" | grep -o 'v=[0-9.]*' | cut -c3-)
  docker rm -f bw-rdb-ecrit > /dev/null
  e ecrit_par "$1" version "$v" entete "$(docker run --rm -v "$2":/data alpine:3.24 head -c 9 /data/dump.rdb)"
}
lit() {  # $1 volume, $2 provenance
  docker run -d --name bw-rdb-lit -v "$1":/data "$VK" > /dev/null; sleep 4
  local etat cle
  etat=$(docker inspect -f '{{.State.Status}} code {{.State.ExitCode}}' bw-rdb-lit)
  cle=$(docker exec bw-rdb-lit valkey-cli get cle 2>/dev/null | tr -d '\r')
  e lu_par "$VK" provenance "$2" etat "$etat" cle_relue "${cle:-}" \
    journal "$(docker logs bw-rdb-lit 2>&1 | grep -E "RDB format|Fatal error|DB loaded|Loading RDB" | sed 's/^[0-9]*:M [0-9]* [A-Za-z]* [0-9]* [0-9:.]* [#*] //' | tr '\n' '|' | sed 's/|$//')"
  docker rm -f bw-rdb-lit > /dev/null
}
e docker "$(docker version --format '{{.Server.Version}}')" valkey_condensat "$(docker image inspect -f '{{index .RepoDigests 0}}' "$VK" | sed 's/.*@//')"
ecrit redis:8.12.1 bw-rdb-redis8 redis-cli
ecrit redis:7.2.17 bw-rdb-redis72 redis-cli
ecrit "$VK" bw-rdb-valkey valkey-cli
lit bw-rdb-valkey "dump écrit par Valkey 9.2.1 (témoin positif)"
lit bw-rdb-redis72 "dump écrit par Redis 7.2.17 (témoin positif)"
lit bw-rdb-redis8 "dump écrit par Redis 8.12.1"
nettoie
python3 synthese.py "$J"
