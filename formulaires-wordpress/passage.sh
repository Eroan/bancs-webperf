#!/bin/bash
# N=<suffixe> PORT=<port> bash passage.sh <série ou essai…> : site neuf, séries à la suite, démontage
cd "$(dirname "$0")"; export N PORT; bash run.sh monter 2>&1 | tail -2
for s in "$@"; do [ $s = conditionnel ] && bash conditionnel/essai.sh || bash serie.sh $s; echo "fini $s $(date +%H:%M:%S)"; done; bash run.sh demonter >/dev/null 2>&1
