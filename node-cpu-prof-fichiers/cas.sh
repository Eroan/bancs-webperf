#!/bin/sh
# Cas joués dans le conteneur, chacun dans un dossier neuf. Attendus écrits dans ATTENDUS.md.
cp /banc/lent.cjs /tmp/lent.cjs; echo "== node $(node -v)"
c() { nom="$1"; shift; rm -rf "/tmp/c"; mkdir /tmp/c; cd /tmp/c || exit 1; "$@" > out.txt 2>&1; code=$?; echo "-- $nom : sortie $code, $(find /tmp/c /tmp/abs -name '*.cpuprofile*' 2>/dev/null | sed 's/[0-9]\{8\}\.[0-9]\{6\}/DATE/; s/DATE\.[0-9]*\./DATE.PID./' | sort | tr '\n' ' ')$(grep -v '^$' out.txt | head -2 | tr '\n' ' ')"; rm -rf /tmp/abs; }
c option node --cpu-prof /tmp/lent.cjs
c options_env env NODE_OPTIONS="--cpu-prof" node /tmp/lent.cjs
c dir_relatif_env env NODE_OPTIONS="--cpu-prof --cpu-prof-dir=./p" node /tmp/lent.cjs
c dir_absolu_env env NODE_OPTIONS="--cpu-prof --cpu-prof-dir=/tmp/abs" node /tmp/lent.cjs
c nom_pid node --cpu-prof --cpu-prof-name='P.${pid}.cpuprofile' /tmp/lent.cjs
c nom_fixe_env env NODE_OPTIONS="--cpu-prof --cpu-prof-name=fixe.cpuprofile" node /tmp/lent.cjs
c sigterm sh -c 'node --cpu-prof -e "setInterval(()=>{},1000)" & p=$!; sleep 1; kill -TERM $p; wait $p'
c sigint sh -c 'node --cpu-prof -e "setInterval(()=>{},1000);process.on(\"SIGTERM\",()=>process.exit(0))" & p=$!; sleep 1; kill -TERM $p; wait $p'
