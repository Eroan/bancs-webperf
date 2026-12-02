#!/bin/bash
# Série : 10 passages par variante, variantes alternées, garde de repos avant chaque passage.
set -u
cd "$(dirname "$0")"
garde_repos() {  # 0 au repos, 1 refus après attente, 2 instrument muet
  local essai=0 rc
  while :; do
    top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {if (NR < 4) {print "GARDE : moins de 4 relevés"; exit 2}; m = (v[2]+v[3])/2; printf "inactivité médiane %.1f %%\n", m; exit (m < 85)}'
    rc=$?; [ "$rc" -ne 1 ] && return "$rc"
    essai=$((essai+1)); [ "$essai" -lt 10 ] || { echo "GARDE : machine chargée après $essai relevés, série refusée"; return 1; }
    sleep 30
  done
}
{
  sw_vers; sysctl -n hw.model hw.memsize
  defaults read /Applications/Docker.app/Contents/Info.plist CFBundleShortVersionString
  docker version --format 'Engine {{.Server.Version}}'
  docker info --format 'VM: {{.MemTotal}} octets, {{.NCPU}} CPU, noyau {{.KernelVersion}}'
  grep -h 'engine linux/' ~/Library/Containers/com.docker.docker/Data/log/host/com.docker.backend.log | grep 'is running' | tail -1
  docker image inspect -f 'alpine:3.24 {{.Architecture}} {{.Id}}' alpine:3.24
} > brut/machine.txt 2>&1
for n in 01 02 03 04 05 06 07 08 09 10; do
  if [ $((10#$n % 2)) -eq 1 ]; then ordre="tmpfs cache-volume"; else ordre="cache-volume tmpfs"; fi
  for v in $ordre; do
    garde_repos || exit 1
    ./passage.sh "$v" "$n" 120 || exit 1
  done
done
echo SERIE_FINIE
