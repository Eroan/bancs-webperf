#!/bin/bash
# recuperer.sh : bibliothèques tierces, au montage du banc, jamais commitées
set -eu; cd "$(dirname "$0")"; mkdir -p vendor; b=https://cdn.jsdelivr.net/npm
i=0; for u in jquery@3.7.1/dist/jquery.min.js swiper@11.2.10/swiper-bundle.min.js chart.js@4.5.0/dist/chart.umd.min.js gsap@3.13.0/dist/gsap.min.js; do i=$((i+1)); curl -sfL "$b/$u" -o "vendor/$i.js"; done
{ cat vendor/1.js; echo ';'; cat vendor/2.js; echo ';'; cat vendor/3.js; echo ';'; cat vendor/4.js; echo ';window.__fini=1;'; } > vendor/paquet.js; wc -c vendor/paquet.js
