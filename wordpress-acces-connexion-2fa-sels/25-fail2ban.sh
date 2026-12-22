#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
docker run --rm --name edl-securite-f2b --cap-add NET_ADMIN -v "$PWD/fail2ban:/s:ro" debian:13 bash -c '
apt-get -qq update >/dev/null && apt-get -qq install -y fail2ban nftables python3-systemd >/dev/null 2>&1; fail2ban-client --version | head -1
cp /s/wp-connexion.conf /etc/fail2ban/filter.d/; cp /s/wp-connexion.local /etc/fail2ban/jail.d/; mkdir -p /var/log/nginx; : > /var/log/nginx/access.log
printf "[DEFAULT]\nbackend = polling\n[sshd]\nenabled = false\n" > /etc/fail2ban/jail.d/zz-banc.local
D=$(date "+%d/%b/%Y:%H:%M:%S %z")
l(){ echo "$1 - - [$D] \"$2 HTTP/2.0\" $3 1234 \"-\" \"-\""; }
{ for i in 1 2 3 4 5 6; do l 203.0.113.10 "POST /wp-login.php" 200; done; for i in 1 2 3 4 5 6; do l 203.0.113.11 "GET /wp-login.php" 200; done; l 203.0.113.12 "POST /wp-login.php" 302; for i in 1 2 3 4 5 6; do l 203.0.113.13 "POST /xmlrpc.php" 200; done; for i in 1 2 3 4 5 6; do l 203.0.113.14 "POST /wp-login.php" 429; done; for i in 1 2 3; do l 203.0.113.15 "POST /wp-login.php?action=lostpassword" 302; done; } > /tmp/l
fail2ban-regex /tmp/l /etc/fail2ban/filter.d/wp-connexion.conf | grep -E "Failregex|Lines:"
fail2ban-server -b >/dev/null; sleep 2; cat /tmp/l >> /var/log/nginx/access.log; sleep 6; fail2ban-client status wp-connexion; nft list ruleset | grep -A8 "set addr-set" ; fail2ban-client set wp-connexion unbanip 203.0.113.10; fail2ban-client status wp-connexion | tail -1'
