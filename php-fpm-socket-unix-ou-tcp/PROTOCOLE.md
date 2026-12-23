# Protocole : nginx vers PHP-FPM, socket Unix ou TCP local

## Question

Combien de temps par requête gagne `fastcgi_pass unix:…` sur `127.0.0.1:9000`, à une requête à la fois et sous concurrence, et que se passe-t-il quand la file déborde ?

## Montage

- Un conteneur (nginx 1.26.3, PHP-FPM 8.4.28), un pool `static` de 8 processus qui répond par les deux voies : un pool par cas : socket Unix, TCP local, et les mêmes avec connexions gardées (nginx à 4 processus).
  Script PHP de deux octets, puis réponse de 100 Ko, sans et avec `fastcgi_keep_conn on` et `keepalive 1` (4 × 1 connexions gardées au plus pour 8 processus PHP ; avec 4 × 2, les cas à 32 requêtes simultanées se bloquaient).
- Client `ab` dans le même conteneur, connexions HTTP persistantes, 3 000 requêtes par cas (1 000 pour 100 Ko, 60 pour ce même cas en TCP avec connexions gardées, qui dure des dizaines de millisecondes), concurrence de 1 et de 32, cinq passages en ordre alterné.
- Immobilisation : `keepalive 8` avec 4 processus nginx (32 connexions gardées possibles) devant 8 processus PHP ; rafale de 400 requêtes, puis 12 requêtes ensemble, trois fois,
  comparées au même pool sans connexions gardées. Attendu : des requêtes attendent un processus PHP tenu par une connexion oisive.
- Débordement : `listen.backlog = 4`, un processus occupé 1 s, 40 requêtes ensemble ; codes HTTP et message du journal de nginx pour chaque voie.

## Témoin

Fichier statique servi par le même nginx ; aucune requête en échec dans les cas de durée.

## Rejouer

`bash run.sh && python3 synthese.py`
