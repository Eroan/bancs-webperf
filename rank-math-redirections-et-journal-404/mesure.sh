#!/bin/bash
# mesure.sh <étiquette> <n> : dans le conteneur web, une ligne par requête (étiquette, secondes, témoins)
for i in 1 2 3 4 5; do curl -s -o /dev/null http://localhost/hello-world/; done
for i in $(seq 1 "$2"); do curl -s -o /dev/null -D /tmp/h -w '%{http_code};%{time_total}' http://localhost/hello-world/ > /tmp/t; echo "$1;$(cat /tmp/t);$(tr -d '\r' < /tmp/h | sed -n 's/^X-Banc: //p')"; done
