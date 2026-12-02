#!/bin/bash
# Un passage : relève le RSS du processus de la VM de Docker Desktop (Docker VMM) chaque seconde
# avant, pendant et après un conteneur qui occupe de la mémoire, puis l'écrit en TSV.
# Usage : passage.sh <variante: tmpfs|tmpfs-alea|cache-volume> <n° de passage> <secondes après la sortie>
set -u
V=$1; N=$2; APRES=$3; GIO=4
docker run --rm alpine:3.24 true >/dev/null || { echo "ÉCHEC : réveil de la VM"; exit 2; }   # le Resource Saver arrête la VM après 5 min sans conteneur
PID=$(pgrep -f 'Docker Sailor.app/Contents/MacOS/com.docker.sailor' | head -1)
[ -n "$PID" ] || { echo "ÉCHEC : processus com.docker.sailor introuvable (Docker VMM inactif ?)"; exit 2; }
OUT="brut/$V-$N.tsv"; : > "$OUT"
t0=$(python3 -c 'import time;print(time.time())')
releve() { # phase
  local rss; rss=$(ps -o rss= -p "$PID" | tr -d ' ')
  printf '%s\t%s\t%s\n' "$(python3 -c "import time;print(round(time.time()-$t0,1))")" "$1" "$rss" >> "$OUT"
}
meminfo() { docker run --rm alpine:3.24 sh -c "grep -E '^(MemTotal|MemFree|MemAvailable|Cached|Shmem):' /proc/meminfo" | awk -v p="$1" '{print p"\t"$1"\t"$2}' >> "brut/$V-$N.meminfo"; }
: > "brut/$V-$N.meminfo"
meminfo avant
for i in 1 2 3 4 5; do releve avant; sleep 1; done
case $V in
  tmpfs) CMD="dd if=/dev/zero of=/t/f bs=1M count=$((GIO*1024)) status=none && sleep 5 && grep -E '^(MemTotal|MemFree|MemAvailable|Cached|Shmem):' /proc/meminfo"
         ARGS="--tmpfs /t:size=$((GIO+1))g" ;;
  tmpfs-alea) CMD="dd if=/dev/urandom of=/t/f bs=1M count=$((GIO*1024)) status=none && sleep 5 && grep -E '^(MemTotal|MemFree|MemAvailable|Cached|Shmem):' /proc/meminfo"
         ARGS="--tmpfs /t:size=$((GIO+1))g" ;;
  cache-volume) CMD="cat /v/gros.bin > /dev/null && sleep 5 && grep -E '^(MemTotal|MemFree|MemAvailable|Cached|Shmem):' /proc/meminfo"
         ARGS="-v vmm-banc-donnees:/v:ro" ;;
  *) echo "variante inconnue"; exit 2 ;;
esac
docker run -d --name vmm-banc-charge $ARGS alpine:3.24 sh -c "$CMD" >/dev/null
while [ "$(docker inspect -f '{{.State.Running}}' vmm-banc-charge 2>/dev/null)" = true ]; do releve pendant; sleep 1; done
code=$(docker inspect -f '{{.State.ExitCode}}' vmm-banc-charge); docker logs vmm-banc-charge | awk '{print "fin-charge\t"$1"\t"$2}' >> "brut/$V-$N.meminfo"; docker rm vmm-banc-charge >/dev/null
[ "$code" = 0 ] || { echo "ÉCHEC : conteneur sorti en $code"; exit 1; }
for i in $(seq 1 "$APRES"); do releve apres; sleep 1; done
meminfo apres
echo "OK $OUT"
