#!/bin/bash
# Dans le conteneur, en root
set -u; export LC_ALL=C
echo "debian=$(cat /etc/debian_version)"; echo "nginx=$(nginx -v 2>&1 | cut -d/ -f2)"; echo "php=$(php -r 'echo PHP_VERSION;')"
D=/plein; remplir() { dd if=/dev/zero of=$D/bourre bs=64k 2>/dev/null; dd if=/dev/zero of=$D/bourre2 bs=1 count=5000 2>/dev/null; }
printf 'reglage=1\n%.0s' $(seq 500) > $D/a.conf; cp $D/a.conf $D/b.conf; cp $D/a.conf $D/c.conf
chown www-data $D; remplir
echo "temoin_df=$(df --output=pcent $D | tail -1 | tr -d ' ')"
(sed 's/1/2/' /b.source > $D/a.conf) 2>/tmp/e; echo "redirection_code=$?"; echo "redirection_taille=$(stat -c %s $D/a.conf)"; echo "redirection_message=$(cut -c1-120 /tmp/e | head -1)"
remplir; sed -i 's/1/2/' $D/b.conf 2>/tmp/e; echo "sed_i_code=$?"; echo "sed_i_taille=$(stat -c %s $D/b.conf)"; echo "sed_i_message=$(cut -c1-120 /tmp/e | head -1)"
remplir; echo "php_retour=$(php -r '$r=@file_put_contents("/plein/c.conf",str_repeat("x",20000)); echo var_export($r,true)," ; taille ",filesize("/plein/c.conf");')"
remplir; echo "php_atomique=$(php -r '$f="/plein/b.conf";$t="$f.tmp";$d=str_repeat("x",20000); if(@file_put_contents($t,$d)===strlen($d)) rename($t,$f); else @unlink($t); echo "taille ",filesize($f);')"
rm -f $D/bourre $D/bourre2
# fichier supprimé, encore ouvert
(exec 7>$D/journal.log; dd if=/dev/zero bs=1M count=12 >&7 2>/dev/null; echo $BASHPID > /tmp/pid; exec sleep 300 7>&7) & sleep 1; P=$(cat /tmp/pid)
rm $D/journal.log; echo "supprime_du_Mo=$(du -sm $D | cut -f1)"; echo "supprime_df_Mo=$(df -m --output=used $D | tail -1 | tr -d ' ')"
echo "supprime_lsof=$(lsof +L1 2>/dev/null | grep journal | awk '{print $1,$4,$7,$9,$10}')"
: > /proc/$P/fd/7; echo "vide_df_Mo=$(df -m --output=used $D | tail -1 | tr -d ' ')"; echo "vide_processus=$(kill -0 $P && echo vivant)"
# inodes
i=0; while touch /inodes/f$i 2>/tmp/e; do i=$((i+1)); done; echo "inodes_df_h=$(df -h --output=pcent /inodes | tail -1 | tr -d ' ')"; echo "inodes_df_i=$(df --output=ipcent /inodes | tail -1 | tr -d ' ')"; echo "inodes_message=$(cat /tmp/e)"
mkdir -p /tmp/arbre/a /tmp/arbre/b; touch /tmp/arbre/a/{1..300} /tmp/arbre/b/{1..20}; echo "inodes_du=$(du --inodes -d1 /tmp/arbre | sort -rn | sed -n 2p | tr '\t' ' ')"
# nginx et PHP
mkdir -p $D/www $D/corps $D/sess; chown -R www-data $D; echo '<h1>ok</h1>' > $D/www/i.html
echo '<?php error_reporting(0); $r=session_start(); $_SESSION["n"]=($_SESSION["n"]??0)+1; echo "session ",$_SESSION["n"]; ' > $D/www/s.php; echo '<?php echo isset($_FILES["f"])?"code ".$_FILES["f"]["error"]:"sans fichier";' > $D/www/t.php
cat > /etc/nginx/sites-enabled/default <<'N'
server { listen 80; root /plein/www; client_body_temp_path /plein/corps; client_max_body_size 20m; location ~ \.php$ { include snippets/fastcgi-php.conf; fastcgi_pass unix:/run/php/fpm.sock; } }
N
sed -i "s#^listen = .*#listen = /run/php/fpm.sock#" /etc/php/*/fpm/pool.d/www.conf; printf 'php_admin_value[session.save_path]=/plein/sess\nphp_admin_value[upload_tmp_dir]=/plein/corps\n' >> /etc/php/*/fpm/pool.d/www.conf
mkdir -p /run/php; php-fpm* -D 2>/dev/null || /usr/sbin/php-fpm8.4 -D; nginx; sleep 1; dd if=/dev/urandom of=/tmp/gros bs=1M count=2 2>/dev/null
ses() { rm -f /tmp/j; curl -s -c /tmp/j -b /tmp/j localhost/s.php >/dev/null; curl -s -c /tmp/j -b /tmp/j localhost/s.php; }
echo "avant_session=$(ses)"; echo "avant_envoi=$(curl -s -w ' HTTP %{http_code}' -F f=@/tmp/gros localhost/t.php)"
remplir; echo "plein_statique=$(curl -s -o /dev/null -w '%{http_code}' localhost/i.html)"; echo "plein_session=$(ses)"; echo "plein_envoi=$(curl -s -o /dev/null -w 'HTTP %{http_code}' -F f=@/tmp/gros localhost/t.php)"; echo "plein_journal_nginx=$(grep -o 'No space left on device' /var/log/nginx/error.log | sort | uniq -c | tr -s ' ')"
# réserve ext4
dd if=/dev/zero of=/tmp/img bs=1M count=64 2>/dev/null; mkfs.ext4 -q /tmp/img; echo "ext4_reserve=$(tune2fs -l /tmp/img | awk -F: '/^Block count/{b=$2} /^Reserved block count/{r=$2} END{printf "%.1f %%",100*r/b}')"
echo FIN=1
