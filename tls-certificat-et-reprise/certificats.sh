#!/bin/sh
# certificats.sh <dossier> : quatre chaînes à la forme de Let's Encrypt (feuille, intermédiaire ; racine non envoyée)
set -eu; cd "$1"
cle() { case $1 in rsa*) openssl genrsa -out $2.key ${1#rsa} 2>/dev/null;; p*) openssl ecparam -name $([ $1 = p256 ] && echo prime256v1 || echo secp384r1) -genkey -noout -out $2.key;; esac; }
for t in rsa2048 rsa4096 p256 p384; do
  case $t in rsa*) i=rsa2048;; *) i=p384;; esac
  cle $i r-$t; openssl req -x509 -new -key r-$t.key -subj "/C=FR/O=Banc/CN=Racine $t" -days 30 -sha384 -out r-$t.pem 2>/dev/null
  cle $i i-$t; openssl req -new -key i-$t.key -subj "/C=FR/O=Banc/CN=Intermediaire $t" -out i.csr 2>/dev/null; printf 'basicConstraints=critical,CA:TRUE,pathlen:0\nkeyUsage=critical,digitalSignature,keyCertSign,cRLSign\n' > e; openssl x509 -req -in i.csr -CA r-$t.pem -CAkey r-$t.key -CAcreateserial -days 30 -sha384 -extfile e -out i-$t.pem 2>/dev/null
  cle $t f-$t; openssl req -new -key f-$t.key -subj "/CN=banc.test" -out f.csr 2>/dev/null; printf 'subjectAltName=DNS:banc.test,DNS:www.banc.test\nextendedKeyUsage=serverAuth\nkeyUsage=critical,digitalSignature\n' > e; openssl x509 -req -in f.csr -CA i-$t.pem -CAkey i-$t.key -CAcreateserial -days 30 -sha256 -extfile e -out f-$t.pem 2>/dev/null
  cat f-$t.pem i-$t.pem > $t.pem; mv f-$t.key $t.key; chmod 644 $t.key; done
