#!/bin/bash
# Lit Restart=, OOM et chemins dans les unités des paquets, sans rien installer
. /etc/os-release; echo "== $PRETTY_NAME"; apt-get update -qq; cd /tmp
for p in "$@"; do apt-get download -qq $p >/dev/null 2>&1; f=$(ls ${p}_*.deb 2>/dev/null | head -1); [ -z "$f" ] && { echo "$p absent"; continue; }; echo "-- $f"; rm -rf x; dpkg -x $f x; for u in $(find x -name '*.service' | grep -E 'mysql|maria|fpm|redis-server|nginx|apache2'); do echo "${u#x}: $(grep -hE '^(Restart|RestartSec|OOMScoreAdjust|LimitNOFILE|TasksMax)=' $u | paste -sd' ' -)"; done; grep -rhsE '^(log_error|log_bin|expire_logs_days|binlog_expire|max_binlog_size)' x/etc | sort -u | paste -sd'|' -; done
