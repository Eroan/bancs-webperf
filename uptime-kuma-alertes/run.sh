#!/bin/bash
# Série du banc uptime-kuma-alertes : PASSAGES passages (2 par défaut), conteneur Uptime Kuma neuf à chaque passage.
# Prérequis : Docker, Node 22+ (npm install), Python 3. Conteneurs préfixés banc-kuma-, supprimés en fin de passage.
set -euo pipefail
cd "$(dirname "$0")"
IMAGE=louislam/uptime-kuma:2.5.13
[ -d node_modules ] || npm install --silent --no-audit --no-fund
CHARGE="$(top -l 5 -s 1 -n 0 | awk '/CPU usage/ {sub("%","",$7); print $7}' | tail -4 | sort -n | awk '{v[NR]=$1} END {printf "inactivité médiane %.1f %%", (v[2]+v[3])/2}')"
SERIE="brut/serie-$(date -u +%Y-%m-%dT%H-%M)"; mkdir -p "$SERIE"
SECRET=$(mktemp -d)   # mot de passe de l'administrateur du banc, hors du dépôt
printf '{"image": "%s", "empreinte": "%s", "charge": "%s"}\n' "$IMAGE" "$(docker image inspect "$IMAGE" --format '{{index .RepoDigests 0}}')" "$CHARGE" > "$SERIE/serie.json"
NOM=""; PID=""
nettoie(){ [ -n "$NOM" ] && docker rm -f "$NOM" >/dev/null 2>&1 || true; [ -n "$PID" ] && kill "$PID" 2>/dev/null || true; }
trap 'nettoie; rm -rf "$SECRET"' EXIT
for n in $(seq 1 "${PASSAGES:-2}"); do
  P="$SERIE/passage-$n"; MODE="$SECRET/mode-$n"; echo ok > "$MODE"
  SORTIE="$P" MODE="$MODE" python3 cible.py > "$SECRET/port-$n" & PID=$!
  for i in $(seq 50); do [ -s "$SECRET/port-$n" ] && break; sleep 0.1; done
  PC=$(cat "$SECRET/port-$n"); [ "$(curl -s "http://127.0.0.1:$PC/__banc")" = uptime-kuma-alertes ] || { echo "BANC ABSENT"; exit 1; }
  NOM="banc-kuma-$(date +%s)-$n"
  docker run -d --name "$NOM" -p 127.0.0.1::3001 "$IMAGE" >/dev/null
  PK=$(docker port "$NOM" 3001/tcp | head -1 | sed 's/.*://')
  for i in $(seq 120); do curl -s -m 2 "http://127.0.0.1:$PK/api/entry-page" | grep -q 'setup-database' && break; sleep 1; done
  curl -s -X POST -H 'Content-Type: application/json' -d '{"dbConfig":{"type":"sqlite"}}' "http://127.0.0.1:$PK/setup-database" > "$P-base.json"   # Kuma 2 : choix de la base avant tout
  for i in $(seq 120); do curl -s -m 2 "http://127.0.0.1:$PK/api/entry-page" | grep -q '"entryPage"' && break; sleep 1; done
  { openssl rand -base64 18; echo "Aa1!"; } | tr -d '\n' > "$SECRET/pw"   # mot de passe jugé assez fort par Kuma
  JETON=$(openssl rand -hex 12)
  KUMA_PW_FILE="$SECRET/pw" node kuma-setup.js "http://127.0.0.1:$PK" "http://host.docker.internal:$PC" "$JETON" > "$P-setup.json"
  ./scenario.sh "http://127.0.0.1:$PK/api/push/$JETON" "$P" "$MODE"
  docker rm -f "$NOM" >/dev/null; NOM=""
  kill "$PID"; PID=""
done
python3 synthese.py "$SERIE"
