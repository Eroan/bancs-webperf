#!/bin/bash
# Démarre les conteneurs, relève, synthétise, retire les conteneurs. Usage : bash run.sh
cd "$(dirname "$0")" && bash conf/lancer.sh && python3 releve.py; r=$?
bash conf/lancer.sh arret; [ $r = 0 ] && python3 synthese.py
