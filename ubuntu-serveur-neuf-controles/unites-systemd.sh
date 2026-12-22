#!/bin/bash
# Relance automatique prévue par les unités systemd des paquets : lit les .deb, n'installe rien
cd "$(dirname "$0")"; P=${PREFIXE:-banc-unites}
docker run --rm --name "$P-ubuntu" -v "$PWD":/b:ro ubuntu:24.04 bash /b/unites-systemd-lire.sh mysql-server-8.0 mariadb-server php8.3-fpm nginx-common nginx apache2 redis-server
docker run --rm --name "$P-debian" -v "$PWD":/b:ro debian:trixie bash /b/unites-systemd-lire.sh mariadb-server php8.4-fpm nginx-common nginx apache2 redis-server
