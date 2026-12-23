# Protocole : faire travailler PHP après l'envoi de la réponse

## Question

Un courriel, un appel d'API ou une purge lancés en fin de page retardent-ils le visiteur ? Quelles méthodes libèrent vraiment la connexion, sous PHP-FPM
derrière nginx, sous mod_php et sous LiteSpeed, et qu'est-ce qu'elles ne libèrent pas ?

## Montage

- nginx et PHP-FPM 8.4.28 (image `phpbanc-fpm` du banc `php-sessions-verrou`), pool de cinq processus ; `php:8.4-apache` ; OpenLiteSpeed 1.9.6 avec lsphp 8.4.
- `r.php` envoie 60 Ko de HTML, puis attend 500 ms (`usleep`, le « travail »), selon la méthode. Un marqueur daté dans un fichier prouve que le travail est allé à son terme.
- Client curl dans le conteneur : premier octet, fin de réponse, octets reçus. Cinq passages par cas, médiane et étendue.

## Cas

- `direct` : travail à la fin du script. `arret` : dans `register_shutdown_function()`, là où s'exécute le crochet `shutdown` de WordPress.
- `flush` : `flush()` avant le travail. `longueur` : `Content-Length` exact puis `flush()`.
- `finish` : `fastcgi_finish_request()` ou `litespeed_finish_request()` avant le travail.
- `finish-echo` : même chose, puis `echo` et `flush()` avant le travail, `ignore_user_abort` à sa valeur d'usine.
- `finish-ignore` : `ignore_user_abort(true)` avant. `finish-tampon` : `echo` dans un `ob_start()` jeté. `accel` : en-tête `X-Accel-Buffering: no` et `flush()`.
- Saturation : dix requêtes `finish` ensemble sur cinq processus. Attendu : les cinq dernières attendent 500 ms, le processus restant occupé.
- Session gardée ouverte pendant le travail : la requête suivante du même visiteur attend. Attendu : oui sans `session_write_close()`, non avec.

Témoin : `rien`, sans travail, fini en moins de 60 ms.

## Rejouer

`bash run.sh && python3 synthese.py`
