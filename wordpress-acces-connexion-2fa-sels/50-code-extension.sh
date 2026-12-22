#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
# Code d'extension : droit, jeton, entrée, requête préparée, téléversement, échappement
P=edl-securite; W="docker exec -u www-data -e HOME=/tmp $P-wp wp"; U=http://localhost:8971; A=$U/wp-admin/admin-post.php
docker exec -i $P-wp sh -c 'mkdir -p wp-content/mu-plugins; cat > wp-content/mu-plugins/banc-form.php' < code-exemple.php
echo '<?php add_action("admin_post_nonce_banc",function(){ echo wp_create_nonce("exemple_enregistrer"); exit; });' > /tmp/edl-n.php
docker exec -i $P-wp sh -c 'cat > wp-content/mu-plugins/banc-nonce.php' < /tmp/edl-n.php
$W user create abo abo@example.test --role=subscriber --user_pass=$MDP >/dev/null 2>&1
$W user create red red@example.test --role=editor --user_pass=$MDP >/dev/null 2>&1
log(){ curl -s -o /dev/null -c $1 $U/wp-login.php; curl -s -o /dev/null -b $1 -c $1 -d "log=$2&pwd=$3&testcookie=1" $U/wp-login.php; curl -s -b $1 "$A?action=nonce_banc"; }
E1=/tmp/edl-e1; A1=/tmp/edl-a1; rm -f $E1 $A1; N=$(log $E1 red $MDP); NA=$(log $A1 abo $MDP)
c(){ n=$1; shift; curl -s -o /tmp/edl-r -w '%{http_code}' "$@" $A > /tmp/edl-c; echo "$n : $(cat /tmp/edl-c) $(python3 -I -c 'import re;t=open("/tmp/edl-r",encoding="utf8").read();m=re.search(r"<body.*",t,re.S);t=m.group(0) if m else t;t=re.sub(r"(?s)<style.*?</style>|<script[^>]*src.*?</script>","",t);print(re.sub(r"\s+"," ",t)[:230])')"; }
printf '%%PDF-1.4\n1 0 obj\n<<>>\nendobj\n%%%%EOF\n' > /tmp/edl.pdf; echo '<?php echo 1;' > /tmp/edl.php; cp /tmp/edl.php /tmp/edl-faux.pdf; cp /tmp/edl.php /tmp/edl-faux.jpg
c "sans connexion" -d "action=exemple_enregistrer&titre=x"
c "abonné, nonce valable" -b $A1 -d "action=exemple_enregistrer&titre=x&_wpnonce=$NA"
c "éditeur sans nonce" -b $E1 -d "action=exemple_enregistrer&titre=x"
c "éditeur avec nonce" -b $E1 -F action=exemple_enregistrer -F "_wpnonce=$N" -F "titre=L'été & co <b>gras</b>"
c "pdf" -b $E1 -F action=exemple_enregistrer -F "_wpnonce=$N" -F titre=ok -F "piece=@/tmp/edl.pdf"
c "php" -b $E1 -F action=exemple_enregistrer -F "_wpnonce=$N" -F titre=ok -F "piece=@/tmp/edl.php"
c "php renommé en .pdf" -b $E1 -F action=exemple_enregistrer -F "_wpnonce=$N" -F titre=ok -F "piece=@/tmp/edl-faux.pdf"
c "php renommé en .jpg" -b $E1 -F action=exemple_enregistrer -F "_wpnonce=$N" -F titre=ok -F "piece=@/tmp/edl-faux.jpg"
$W eval 'global $wpdb; echo $wpdb->prepare("SELECT ID FROM %i WHERE ID = %d OR post_title = %s",$wpdb->posts,"3 OR 1=1","L\x27été"),"\n";'
docker exec $P-wp rm wp-content/mu-plugins/banc-form.php wp-content/mu-plugins/banc-nonce.php; rm -f /tmp/edl*
echo "== Apache : xmlrpc.php refusé par <Files>"
docker exec $P-wp sh -c 'cp .htaccess /tmp/h 2>/dev/null || : > /tmp/h; printf "<Files \"xmlrpc.php\">\n  Require all denied\n</Files>\n" | cat - /tmp/h > .htaccess; apache2 -v | head -1'
for u in /xmlrpc.php //xmlrpc.php /wp-login.php; do echo "  $u : $(curl -s --path-as-is -o /dev/null -w '%{http_code}' $U$u)"; done
docker exec $P-wp sh -c 'cp /tmp/h .htaccess'
echo "== Apache : xmlrpc.php refusé par RewriteRule (forme lue aussi par OpenLiteSpeed)"
docker exec $P-wp sh -c 'printf "<IfModule mod_rewrite.c>\nRewriteEngine On\nRewriteRule ^xmlrpc\\.php$ - [F,L]\n</IfModule>\n" | cat - /tmp/h > .htaccess; head -4 .htaccess'
for u in /xmlrpc.php //xmlrpc.php /wp-login.php; do echo "  $u : $(curl -s --path-as-is -o /dev/null -w '%{http_code}' $U$u)"; done
docker exec $P-wp sh -c 'cp /tmp/h .htaccess'
echo "== sels : délai avant que la rotation soit vue par le serveur"
log(){ rm -f $1; curl -s -o /dev/null -c $1 $U/wp-login.php; curl -s -o /dev/null -b $1 -c $1 -d "log=$2&pwd=$3&testcookie=1" $U/wp-login.php; }
adm(){ curl -s -o /dev/null -w '%{http_code}' -b $1 $U/wp-admin/profile.php; }
docker exec $P-wp sh -c 'cat /usr/local/etc/php/conf.d/opcache-recommended.ini | grep -v "^;"'
K1=$(mktemp); log $K1 edit2 $MDP; echo "  session avant : $(adm $K1)"; $W config shuffle-salts; for i in 0 1 2 3 4 6; do echo "  +${i} : $(adm $K1)"; sleep 1; done
log $K1 edit2 $MDP; echo "  reconnexion : $(adm $K1)"; $W config shuffle-salts >/dev/null; docker exec $P-wp apache2ctl graceful >/dev/null 2>&1; sleep 1; echo "  rotation puis rechargement du serveur : $(adm $K1)"
