# Résultats

Sortie de `run.sh`, adresses remplacées par leur rôle.

```
nginx version: nginx/1.31.9
== relais complet, real_ip sur le nouveau serveur
site=exemple.test hote=exemple.test sni=[exemple.test] client=IP_VISITEUR methode=POST corps=12 pair=IP_ANCIEN
code 200
== sans real_ip sur le nouveau serveur
site=exemple.test hote=exemple.test sni=[exemple.test] client=IP_ANCIEN methode=POST corps=12 pair=IP_ANCIEN
code 200
== sans proxy_set_header Host
site=autre.test hote=IP_NOUVEAU sni=[exemple.test]
code 200
== sans proxy_ssl_server_name ni proxy_ssl_name
site=exemple.test hote=exemple.test sni=[] client=IP_VISITEUR methode=POST corps=12 pair=IP_ANCIEN
code 200
```
