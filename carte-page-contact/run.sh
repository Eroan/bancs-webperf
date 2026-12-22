#!/bin/bash
# PUPPETEER : dossier node_modules qui contient puppeteer-core
cd "$(dirname "$0")"; mkdir -p site
for f in js css; do [ -f site/leaflet.$f ] || curl -s -o site/leaflet.$f https://unpkg.com/leaflet@1.9.4/dist/leaflet.$f; done
node mesure.mjs "${1:-3}" && python3 synthese.py
