#!/bin/bash
# Rejoue le banc. Prérequis : Docker, Python 3. IMAGE=nginx:1.30.9 par défaut.
# Le conteneur porte un nom propre au banc et est retiré à la fin ; l'image tirée n'est pas retirée par ce script.
set -euo pipefail
cd "$(dirname "$0")"
IMAGE="${IMAGE:-nginx:1.30.9}"
NOM="banc-nginx-limit-req-robots"
PORT=$(python3 -c "import socket;s=socket.socket();s.bind(('127.0.0.1',0));print(s.getsockname()[1]);s.close()")
docker rm -f "$NOM" >/dev/null 2>&1 || true
docker run -d --name "$NOM" -p "127.0.0.1:$PORT:80" -v "$PWD/nginx.conf:/etc/nginx/conf.d/default.conf:ro" -v "$PWD/www:/usr/share/nginx/html:ro" "$IMAGE" >/dev/null
trap 'docker rm -f "$NOM" >/dev/null 2>&1 || true' EXIT
sleep 1
docker exec "$NOM" nginx -t
python3 banc.py "$PORT" "$NOM" "$IMAGE"
python3 synthese.py
