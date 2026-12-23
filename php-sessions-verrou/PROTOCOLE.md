# Protocole : verrou de session PHP et requêtes parallèles d'un même visiteur

## Question

`session_start()` verrouille la session jusqu'à la fin du script. Combien coûtent plusieurs requêtes parallèles du même visiteur (AJAX, onglets),
que change chaque parade, et que se passe-t-il quand les sessions sont dans Redis ?

## Montage

- Un conteneur : nginx (Debian), PHP-FPM 8.4.28, phpredis ; Redis 8.10.2 dans un second conteneur. Trois pools de cinq processus (`pm = static`) : sessions en
  fichiers, sessions dans Redis (réglages d'usine de phpredis), sessions dans Redis avec `redis.session.locking_enabled = 1`.
- `s.php` ouvre la session selon le mode, puis attend 300 ms (`usleep`, un travail qui ne consomme pas de processeur). `ecrit.php` pose une clé dans la
  session, puis attend 200 ms.
- Client `client.php` dans le même conteneur (`curl_multi`), requêtes parties ensemble. Sept passages, médiane et étendue.

## Cas et attendus écrits avant la série

1. Quatre requêtes, même session : en fichiers, la dernière finit vers 1 200 ms ; avec `read_and_close` ou `session_write_close()` avant l'attente, toutes
   vers 300 ms. Témoins : quatre sessions différentes, et aucune session, toutes vers 300 ms.
2. Dix requêtes d'une même session sur cinq processus : la requête d'un autre visiteur, sans session, partie 50 ms après, attend le sixième processus
   libéré, soit environ 1 750 ms si la session reste ouverte (un processus libéré toutes les 300 ms), 550 ms si elle est refermée.
3. Deux écritures parallèles de clés différentes : les deux clés restent avec un verrou, une se perd sans verrou.
4. Verrou Redis tenu 3 s, attente d'usine (100 essais de 20 ms) : ce que reçoit la seconde requête.
5. En-têtes posés par `session_start()` sur une page, et ce qu'en change chaque option.

## Rejouer

`bash run.sh` (construit l'image `phpbanc-fpm` si elle manque), puis `python3 synthese.py`.
