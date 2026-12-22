#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
docker run --rm --name edl-securite-scan debian:13 bash -c '
apt-get -qq update >/dev/null; apt-get -qq install -y clamav clamav-freshclam curl ca-certificates git cron procps inotify-tools yara >/dev/null 2>&1; freshclam --quiet >/dev/null 2>&1
mkdir -p /srv/site/wp-content/uploads; echo "<?php /* fichier sain du temoin */ echo 1;" > /srv/site/sain.php
printf "%s%s" "X5O!P%@AP[4\\PZX54(P^)7CC)7}\$EICAR-STANDARD-" "ANTIVIRUS-TEST-FILE!\$H+H*" > /srv/site/wp-content/uploads/temoin.php
cd /tmp; git clone -q --depth 1 --branch v2.0.1 https://github.com/rfxn/linux-malware-detect 2>/dev/null; cd linux-malware-detect; ./install.sh >/dev/null 2>&1; maldet -u 2>&1 | tail -1
f(){ echo "== $1"; shift; "$@" 2>&1 | grep -E "empty|completed|hits|files|FOUND|\{hit\}|quarantin" | tail -5; echo "code ${PIPESTATUS[0]}"; }
stat -c "%U:%G %s %n" /srv/site/sain.php
f "root:root, defaut" maldet -a /srv/site
chown -R www-data /srv/site; f "www-data:root, defaut" maldet -a /srv/site
chown -R www-data:www-data /srv/site; f "www-data:www-data, defaut" maldet -a /srv/site
chown -R root:root /srv/site; f "root:root, scan_ignore_root=0" maldet -co quarantine_hits=0,scan_ignore_root=0 -a /srv/site; maldet --report latest 2>&1 | tail -22; ls -l /srv/site/wp-content/uploads
f "quarantaine demandee" maldet -co quarantine_hits=1,scan_ignore_root=0 -a /srv/site; ls -la /srv/site/wp-content/uploads /usr/local/maldetect/quarantine | tail -8' 2>&1
