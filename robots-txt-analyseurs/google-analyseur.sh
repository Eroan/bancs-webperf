#!/bin/bash
# Verdicts de l'analyseur de Google (google/robotstxt, commit 22b355f) compilé dans une image Debian, sur cas.tsv.
# Image construite comme dans le snippet du wiki robots-txt-verifier-par-robot-google-robotstxt (même Dockerfile).
set -euo pipefail
cd "$(dirname "$0")"
COMMIT=22b355ff855419e6a3ff8ff09c0ad7fdb17116f9
IMAGE="robotstxt-google:${COMMIT:0:7}"
if ! docker image inspect "$IMAGE" >/dev/null 2>&1; then
  docker build -q -t "$IMAGE" - > /dev/null <<EOD
FROM debian:trixie
RUN apt-get update && apt-get install -y --no-install-recommends git cmake g++ make ca-certificates \
 && rm -rf /var/lib/apt/lists/*
RUN git clone https://github.com/google/robotstxt.git /src && cd /src && git checkout $COMMIT \
 && mkdir b && cd b && cmake .. -DROBOTS_BUILD_TESTS=OFF && make -j"\$(nproc)" \
 && cp robots /usr/local/bin/ && cp librobots.so /usr/local/lib/ && ldconfig
EOD
fi
grep -v '^#' cas.tsv | while IFS=$'\t' read -r f jeton chemin att; do
  set +e; docker run --rm -v "$PWD/temoins":/t:ro "$IMAGE" robots "/t/$f" "$jeton" "https://exemple.com$chemin" > /dev/null 2>&1; rc=$?; set -e
  case $rc in 0) v=ALLOWED ;; 1) v=DISALLOWED ;; *) v=ERREUR ;; esac
  printf '{"analyseur": "google/robotstxt %s", "fichier": "%s", "jeton": "%s", "chemin": "%s", "verdict": "%s"}\n' "${COMMIT:0:7}" "$f" "$jeton" "$chemin" "$v"
done
