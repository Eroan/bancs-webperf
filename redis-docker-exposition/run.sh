#!/bin/bash
# Banc redis-docker-exposition (non chronométré) : image officielle redis:8.12.1 lancée sans fichier de configuration,
# port publié sans adresse puis sur 127.0.0.1. Conteneurs préfixés bw-redis-expo-, retirés en fin de banc.
# L'adresse IP du poste sert au test et n'est jamais écrite dans brut/.
set -uo pipefail
cd "$(dirname "$0")"
IMG=redis:8.12.1
H=$(date -u +%Y-%m-%dT%H-%M); J="brut/serie-$H.jsonl"; : > "$J"
e() { python3 -c 'import json,sys; print(json.dumps(dict(zip(sys.argv[1::2], sys.argv[2::2])), ensure_ascii=False))' "$@" >> "$J"; }
ping_() { printf 'PING\r\n' | nc -w 2 "$1" "$2" 2>/dev/null | tr -d '\r\n'; }
docker pull -q "$IMG" > /dev/null
docker rm -f bw-redis-expo-a bw-redis-expo-b > /dev/null 2>&1
docker run -d --name bw-redis-expo-a -p 6379 "$IMG" > /dev/null
docker run -d --name bw-redis-expo-b -p 127.0.0.1::6379 "$IMG" > /dev/null
for i in $(seq 1 20); do docker exec bw-redis-expo-a redis-cli ping 2>/dev/null | grep -q PONG && docker exec bw-redis-expo-b redis-cli ping 2>/dev/null | grep -q PONG && break; sleep 1; done
PA=$(docker port bw-redis-expo-a 6379/tcp | head -1 | sed 's/.*://'); PB=$(docker port bw-redis-expo-b 6379/tcp | head -1 | sed 's/.*://')
IP=$(ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null)
[ -n "$IP" ] || { echo "IP du poste introuvable"; exit 1; }
e docker "$(docker version --format '{{.Server.Version}}')" image "$IMG" condensat "$(docker image inspect -f '{{index .RepoDigests 0}}' "$IMG" | sed 's/.*@//')" \
  redis "$(docker exec bw-redis-expo-a redis-server --version | grep -o 'v=[0-9.]*' | cut -c3-)" systeme "$(sw_vers -productName) $(sw_vers -productVersion)"
e conteneur a publication "-p 6379" ports "$(docker port bw-redis-expo-a | sed 's/:[0-9]*$/:<port>/' | tr '\n' ' ' | sed 's/ $//')"
e conteneur b publication "-p 127.0.0.1::6379" ports "$(docker port bw-redis-expo-b | sed 's/:[0-9]*$/:<port>/' | tr '\n' ' ' | sed 's/ $//')"
e acces "a depuis 127.0.0.1 (témoin)" reponse "$(ping_ 127.0.0.1 "$PA")"
e acces "a depuis l'adresse IP du poste" reponse "$(ping_ "$IP" "$PA")"
e acces "b depuis 127.0.0.1 (témoin)" reponse "$(ping_ 127.0.0.1 "$PB")"
e acces "b depuis l'adresse IP du poste" reponse "$(ping_ "$IP" "$PB")"
for k in protected-mode bind requirepass maxmemory maxmemory-policy save appendonly; do
  e parametre "$k" valeur "$(docker exec bw-redis-expo-a redis-cli CONFIG GET "$k" | tail -1)"
done
e commande "CONFIG REWRITE" reponse "$(docker exec bw-redis-expo-a redis-cli CONFIG REWRITE 2>&1)"
e avertissement_au_demarrage "$(docker logs bw-redis-expo-a 2>&1 | grep -m1 'does not require authentication' | sed 's/^[0-9]*:M [0-9]* [A-Za-z]* [0-9]* [0-9:.]* # //')"
curl -sSfL https://raw.githubusercontent.com/redis/redis/8.12.1/redis.conf -o "brut/redis.conf-8.12.1.tmp" && {
  e redis_conf_livre "$(grep -n '^bind ' brut/redis.conf-8.12.1.tmp | head -1)" protected_mode "$(grep -n '^protected-mode ' brut/redis.conf-8.12.1.tmp | head -1)"
  rm -f brut/redis.conf-8.12.1.tmp; }
docker rm -f bw-redis-expo-a bw-redis-expo-b > /dev/null
grep -q "$IP" "$J" && { echo "IP DU POSTE DANS LE BRUT : série retirée"; rm -f "$J"; exit 1; }
python3 synthese.py "$J"
