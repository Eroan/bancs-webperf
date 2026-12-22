#!/bin/bash
# Rejoue le banc : un « ancien » nginx relaie vers un « nouveau » nginx (TLS, deux sites), puis chaque ligne du relais
# est retirée à son tour. Prérequis : Docker, openssl. PFX change le préfixe des conteneurs.
set -euo pipefail
B="$(cd "$(dirname "$0")" && pwd)"; PFX=${PFX:-banc-relais}; IMG=${IMG:-nginx:alpine}
menage() { docker rm -f $PFX-ancien $PFX-nouveau >/dev/null 2>&1 || true; docker network rm $PFX-net >/dev/null 2>&1 || true; rm -rf "$B/tmp"; }
menage; trap menage EXIT
mkdir -p "$B/tmp" "$B/brut"; : > "$B/tmp/realip.inc"
for n in exemple.test autre.test; do openssl req -x509 -newkey rsa:2048 -nodes -days 2 -subj "/CN=$n" -addext "subjectAltName=DNS:$n" -keyout "$B/tmp/$n.key" -out "$B/tmp/$n.crt" >/dev/null 2>&1; done
docker network create $PFX-net >/dev/null
docker run -d --name $PFX-nouveau --network $PFX-net -v "$B/tmp":/certs:ro -v "$B/nouveau.conf":/etc/nginx/conf.d/default.conf:ro $IMG >/dev/null
docker run -d --name $PFX-ancien --network $PFX-net -v "$B/tmp":/certs:ro $IMG >/dev/null
NOUVEAU=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' $PFX-nouveau)
ANCIEN=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' $PFX-ancien)
essai() { # libellé, motif des lignes retirées du relais, real_ip actif (1) ou non (0)
  sed "s/IP_NOUVEAU/$NOUVEAU/" "$B/ancien.conf" | grep -vE "$2" > "$B/tmp/ancien-essai.conf"
  docker cp "$B/tmp/ancien-essai.conf" $PFX-ancien:/etc/nginx/conf.d/default.conf >/dev/null
  if [ "$3" = 1 ]; then printf 'set_real_ip_from %s;\nreal_ip_header X-Forwarded-For;\n' "$ANCIEN" > "$B/tmp/realip.inc"; else : > "$B/tmp/realip.inc"; fi
  docker exec $PFX-ancien nginx -s reload 2>/dev/null; docker exec $PFX-nouveau nginx -s reload 2>/dev/null; sleep 2
  echo "== $1"
  docker run --rm --network $PFX-net -v "$B/tmp":/certs:ro --entrypoint curl $IMG -s --cacert /certs/exemple.test.crt --resolve exemple.test:443:$ANCIEN -X POST -d 'champ=valeur' -w 'code %{http_code}\n' https://exemple.test/page/ | sed "s/$ANCIEN/IP_ANCIEN/g; s/$NOUVEAU/IP_NOUVEAU/g; s/client=[0-9][0-9.]*/client=IP_VISITEUR/"
}
{
  docker exec $PFX-ancien nginx -v 2>&1
  essai "relais complet, real_ip sur le nouveau serveur" 'AUCUNE_LIGNE' 1
  essai "sans real_ip sur le nouveau serveur" 'AUCUNE_LIGNE' 0
  essai "sans proxy_set_header Host" 'proxy_set_header Host' 1
  essai "sans proxy_ssl_server_name ni proxy_ssl_name" 'proxy_ssl_(server_name|name)' 1
} | tee "$B/brut/sortie.txt"
{ echo '# Résultats'; echo; echo 'Sortie de `run.sh`, adresses remplacées par leur rôle.'; echo; echo '```'; cat "$B/brut/sortie.txt"; echo '```'; } > "$B/RESULTATS.md"
