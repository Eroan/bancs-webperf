# Joué dans le conteneur : pour chaque configuration, quels groupes le serveur accepte-t-il ?
openssl req -x509 -newkey ec -pkeyopt ec_paramgen_curve:prime256v1 -nodes -keyout /tmp/k.pem -out /tmp/c.pem -days 2 -subj /CN=site.test 2>/dev/null
echo "version|$(nginx -v 2>&1 | sed 's/.*nginx.//')|$(openssl version | cut -d' ' -f2)"
for c in site-seul http serveur-par-defaut serveur-unique; do
  nginx -t -c /banc/conf/$c.conf >/tmp/t 2>&1 && t=ok || t=refus
  echo "test|$c|$t"
  nginx -c /banc/conf/$c.conf; sleep 1
  for g in X25519 prime256v1 secp384r1 X448 ffdhe2048 X25519MLKEM768; do
    r=$(echo | timeout 5 openssl s_client -connect 127.0.0.1:443 -servername site.test -tls1_3 -groups $g 2>&1)
    if echo "$r" | grep -q 'Cipher is TLS_'; then v=accepté; else v=refusé; fi
    echo "groupe|$c|$g|$v"
  done
  nginx -c /banc/conf/$c.conf -s stop; sleep 1
done
