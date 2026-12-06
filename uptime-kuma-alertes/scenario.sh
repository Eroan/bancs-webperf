#!/bin/bash
# Phases du banc : écrit la phase dans MODE, envoie les battements de la sonde Push, journalise en JSON (epoch).
# Arguments : URL de la sonde Push (jeton compris), préfixe des fichiers de sortie, fichier MODE.
set -u
U=$1 SORTIE=$2 MODE=$3
log(){ printf '{"t": %s, %s}\n' "$(python3 -c 'import time;print(round(time.time(),3))')" "$1" >> "$SORTIE-scenario.jsonl"; }
phase(){ echo "$1" > "$MODE"; log "\"phase\": \"$2\", \"mode\": \"$1\""; }   # mode servi, nom de la phase
pousse(){ r=$(curl -s -m 10 "$U?$1"); log "\"push\": \"$1\", \"reponse\": $(python3 -c 'import json,sys;print(json.dumps(sys.argv[1]))' "$r")"; }
phase ok ok;      for i in 1 2 3 4 5 6; do pousse "status=up&msg=OK"; sleep 10; done
phase tronque tronque; sleep 90
phase ok ok2;     for i in 1 2 3 4 5; do pousse "status=up&msg=OK"; sleep 10; done
log '"phase": "push-down"'; pousse "status=down&msg=sauvegarde%20en%20echec%20code%201"; sleep 10
phase erreur erreur;  sleep 60
phase ok ok3;     pousse "status=up&msg=OK"; sleep 45
log '"phase": "fin"'
