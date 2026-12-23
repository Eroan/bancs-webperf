#!/bin/bash
# redemarrage.sh : persistance coupée, ancien dump.rdb encore là : que relit Redis après un redémarrage ?
set -eu
N=redembanc; menage() { docker rm -f $N >/dev/null 2>&1 || true; docker volume rm $N >/dev/null 2>&1 || true; }; trap menage EXIT; r() { docker exec $N redis-cli "$@"; }
cas() { # coupure à chaud seule, ou aussi dans redis.conf ; dump.rdb gardé ou supprimé
  menage; docker volume create $N >/dev/null
  docker run -d --name $N -v $N:/data --user redis redis:8 sh -c '[ -f /data/r.conf ] || printf "save 3600 1 300 100 60 10000\ndir /data\n" > /data/r.conf; exec redis-server /data/r.conf' >/dev/null; sleep 1
  r set titre ancien >/dev/null; r save >/dev/null; r config set save '' >/dev/null; r set titre nouveau >/dev/null
  [ "$2" = conf ] && docker exec $N sh -c 'printf "save \"\"\ndir /data\n" > /data/r.conf'; [ "$3" = supprime ] && docker exec $N rm /data/dump.rdb
  docker restart $N >/dev/null; sleep 1; t=$(r get titre); printf '%s\t%s\t%s\n' "$1" "${t:-vide}" "$(r config get save | sed -n 2p | grep . || echo coupée)"; }
{ cas "CONFIG SET save '' seul" chaud garde; cas "save \"\" aussi dans redis.conf, dump.rdb laissé" conf garde; cas "save \"\" dans redis.conf, dump.rdb supprimé" conf supprime; } | tee brut/redemarrage.tsv
