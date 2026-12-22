#!/bin/bash
cd "$(dirname "$0")" && . ./commun.sh
# Limiter les tentatives : extension, nginx limit_req, fail2ban, auth HTTP
P=edl-securite; W="docker exec -u www-data -e HOME=/tmp $P-wp wp"; U=http://localhost:8971; N=http://localhost:8972
essai(){ curl -s -d "log=$2&pwd=$3&wp-submit=1" "$1/wp-login.php" -w '\nHTTP%{http_code}' | python3 -c "
import sys,re
t=sys.stdin.read(); m=re.search(r'id=\"login_error\".*?</div>',t,re.S); print(t.rsplit('HTTP',1)[1], re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',m.group(0).split('>',1)[1]))[:170] if m else '(pas de message)')"; }
echo "== témoin : 12 essais faux sans rien"; for i in $(seq 12); do curl -s -o /dev/null -w '%{http_code} ' -d "log=edit2&pwd=x$i" $U/wp-login.php; done; echo
echo "== Limit Login Attempts 3.4.13"; $W plugin activate limit-login-attempts-reloaded | tail -1
for i in $(seq 6); do echo "  $i: $(essai $U edit2 faux$i)"; done
echo "  bon mot de passe pendant le verrouillage : $(essai $U edit2 $MDP)"
echo "  XML-RPC pendant le verrouillage : $(curl -s -H 'Content-Type: text/xml' --data "<?xml version='1.0'?><methodCall><methodName>wp.getUsersBlogs</methodName><params><param><value><string>edit2</string></value></param><param><value><string>$MDP</string></value></param></params></methodCall>" $U/xmlrpc.php | sed 's/<[^>]*>/ /g' | tr -s ' \n' ' ' | cut -c1-160)"
$W option list --search='limit_login_*' --fields=option_name,option_value --format=csv | cut -c1-140 | head -40
echo "-- déverrouiller"; $W option delete limit_login_lockouts limit_login_retries limit_login_retries_valid 2>&1; echo "  après : $(curl -s -o /dev/null -w '%{http_code}' -d "log=edit2&pwd=$MDP" $U/wp-login.php)"
$W plugin deactivate limit-login-attempts-reloaded | tail -1
echo "== nginx 1.31.11 devant : limit_req sur wp-login.php, xmlrpc refusé, auth HTTP sur l'administration"
mkdir -p ng; cat > ng/default.conf <<'C'
map $request_method $cle_connexion { default ""; POST $binary_remote_addr; }
limit_req_zone $cle_connexion zone=connexion:10m rate=6r/m;
log_format court '$remote_addr - - [$time_local] "$request" $status';
server {
  listen 80;
  access_log /var/log/nginx/site.log court;
  location = /wp-login.php {
    limit_req zone=connexion burst=4 nodelay;
    limit_req_status 429;
    proxy_pass http://edl-securite-wp; proxy_set_header Host localhost:8971;
  }
  location ~* ^/+xmlrpc\.php { return 403; }
  location ~ ^/wp-admin/(admin-ajax|admin-post)\.php$ { proxy_pass http://edl-securite-wp; proxy_set_header Host localhost:8971; }
  location ^~ /ferme/ { return 404; }
  location /wp-admin/ {
    auth_basic "Administration"; auth_basic_user_file /etc/nginx/conf.d/acces;
    proxy_pass http://edl-securite-wp; proxy_set_header Host localhost:8971;
  }
  location / { proxy_pass http://edl-securite-wp; proxy_set_header Host localhost:8971; }
}
C
printf 'equipe:%s\n' "$(openssl passwd -apr1 $MDP)" > ng/acces
docker run -d --name $P-ng --network $P-net -p 127.0.0.1:8972:80 -v "$PWD/ng:/etc/nginx/conf.d:ro" nginx:1.31.11 >/dev/null; sleep 2
docker exec $P-ng sh -c 'rm -f /var/log/nginx/site.log; nginx -s reopen' ; docker exec $P-ng nginx -t 2>&1 | tail -1
echo -n "  12 POST : "; for i in $(seq 12); do curl -s -o /dev/null -w '%{http_code} ' -d "log=edit2&pwd=y$i" $N/wp-login.php; done; echo
echo -n "  5 GET pendant la limite : "; for i in $(seq 5); do curl -s -o /dev/null -w '%{http_code} ' $N/wp-login.php; done; echo
sleep 11; echo "  POST 11 s plus tard : $(curl -s -o /dev/null -w '%{http_code}' -d 'log=edit2&pwd=z' $N/wp-login.php)"
for u in /xmlrpc.php //xmlrpc.php /XMLRPC.php; do echo "  $u : $(curl -s --path-as-is -o /dev/null -w '%{http_code}' $N$u)"; done
echo "  wp-admin sans identité : $(curl -s -o /dev/null -w '%{http_code}' $N/wp-admin/) ; avec : $(curl -s -o /dev/null -w '%{http_code}' -u equipe:$MDP $N/wp-admin/) ; admin-ajax.php sans identité : $(curl -s -o /dev/null -w '%{http_code}' -d action=x $N/wp-admin/admin-ajax.php) ; admin-post.php : $(curl -s -o /dev/null -w '%{http_code}' $N/wp-admin/admin-post.php) ; load-styles.php : $(curl -s -o /dev/null -w '%{http_code}' "$N/wp-admin/load-styles.php?c=0") ; css : $(curl -s -o /dev/null -w '%{http_code}' $N/wp-admin/css/login.min.css)"
echo "== mot de passe d'application à travers l'auth HTTP"; $W user application-password create adm2 tr --porcelain > /tmp/edl-ap; echo "  REST hors wp-admin : $(curl -s -o /dev/null -w '%{http_code}' -u "adm2:$(cat /tmp/edl-ap)" "$N/?rest_route=/wp/v2/users/me")"; rm /tmp/edl-ap
echo "== fail2ban"; docker cp $P-ng:/var/log/nginx/site.log brut/site.log 2>/dev/null; docker exec $P-ng cat /var/log/nginx/site.log > brut/site.log; wc -l < brut/site.log
