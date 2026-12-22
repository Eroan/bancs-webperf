#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
# ClamAV et Linux Malware Detect sur un dossier témoin : fichier EICAR (test antivirus standard) et fichiers sains
docker run --rm --name edl-securite-scan debian:13 bash -c '
apt-get -qq update >/dev/null; apt-get -qq install -y clamav clamav-freshclam curl ca-certificates git cron procps inotify-tools yara >/dev/null 2>&1
clamscan --version; freshclam --quiet 2>&1 | tail -2; clamscan --version
mkdir -p /srv/site/wp-content/uploads /root/quarantaine; cd /srv/site; echo "<?php echo 1;" > sain.php
printf "%s%s" "X5O!P%@AP[4\\PZX54(P^)7CC)7}\$EICAR-STANDARD-" "ANTIVIRUS-TEST-FILE!\$H+H*" > wp-content/uploads/temoin.php; wc -c wp-content/uploads/temoin.php
echo "== clamscan"; clamscan -r --infected --exclude-dir=/cache/ /srv/site; echo "code $?"
echo "== clamscan --move"; cp -a /srv/site /srv/site2; clamscan -r --infected --no-summary --move=/root/quarantaine /srv/site2; ls -l /root/quarantaine
echo "== maldet"; cd /tmp && git clone -q --depth 1 --branch v2.0.1 https://github.com/rfxn/linux-malware-detect && cd linux-malware-detect && (./install.sh 2>&1 | tail -4); maldet --version 2>&1 | head -2
chown -R www-data /srv/site; maldet -co quarantine_hits=0,email_alert=0 -a /srv/site 2>&1 | tail -12; echo "code $?"
grep -E "^(quarantine_hits|quarantine_clean|email_alert|scan_ignore_root|autoupdate_signatures)=" /usr/local/maldetect/conf.maldet; ls /etc/cron.d /etc/cron.daily | grep -i mald; ls -l /srv/site/wp-content/uploads' 2>&1
