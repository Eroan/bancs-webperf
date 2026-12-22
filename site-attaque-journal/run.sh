#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p brut; python3 journal.py > brut/lignes.txt
docker run --rm -v "$PWD":/b:ro debian:trixie-slim bash /b/tri.sh /b/brut/access.log > brut/tri-mawk.txt
printf 'FROM debian:trixie-slim\nRUN apt-get update -qq && apt-get install -y -qq gawk >/dev/null\n' | docker build -q -t bancgawk - >/dev/null
docker run --rm -v "$PWD":/b:ro bancgawk bash -c 'awk --version | sed -n 1p; bash /b/tri.sh - < /b/brut/access.log' > brut/tri-gawk.txt
docker run --rm -v "$PWD/nginx.conf":/etc/nginx/conf.d/default.conf:ro nginx:stable bash -c 'nginx; sleep 1; for i in $(seq 200); do echo "localhost/avec?v=$i"; done | xargs -n 20 curl -s -o /dev/null; for i in $(seq 200); do curl -s -o /dev/null "localhost/sans?v=$i"; done; for i in $(seq 200); do curl -s -o /dev/null -w "une %{http_code}\n" -H "X-Ip: 1" localhost/limite; done | sort | uniq -c; for i in $(seq 200); do curl -s -o /dev/null -w "deux-cents %{http_code}\n" -H "X-Ip: $i" localhost/limite; done | sort | uniq -c; sleep 1; sort /tmp/origine.log | uniq -c' 2>/dev/null | grep -vE 'app' > brut/nginx.txt
python3 synthese.py | tee RESULTATS.md
