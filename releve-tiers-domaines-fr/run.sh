#!/bin/bash
# Usage : run.sh <top-1m.csv> <identifiant de liste Tranco> <nombre de domaines .fr>
cd "$(dirname "$0")" && mkdir -p brut && python3 releve.py "$1" "$2" "${3:-1500}" && python3 synthese.py
