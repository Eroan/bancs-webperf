# Protocole : combien de processus PHP-FPM, et qui doit exécuter le cron

## Questions

1. Sur 4 cœurs, que gagne un pool de 5, 10, 20 ou 40 processus quand les pages calculent, attendent, ou quand quelques pages lentes occupent des places ?
2. Pendant que des tâches planifiées tournent, que voient les visiteurs selon que les tâches passent par les visites, par un appel HTTP à `wp-cron.php`, par PHP en ligne de commande ou par WP-CLI ?

## Montage

- WordPress 7.2 sans extension ni cache de page, MariaDB dans un autre conteneur, PHP-FPM limité à 4 cœurs, `pm = static`.
- Boucle fermée : chaque visiteur redemande une page dès qu'il a reçu la précédente. `?attente=N` fait dormir la page, comme un appel à un service extérieur.
- Tâches : douze événements uniques en retard, une seconde de calcul chacun, événements du cœur retirés, numéro et processus écrits à chaque exécution. En ligne de commande, elles tournent dans le même conteneur que PHP-FPM et partagent ses 4 cœurs.
- Deux séries, dans un ordre puis dans l'autre.

## Attendus écrits avant la série

Pages qui calculent : débit égal de 5 à 40 processus. Pages qui attendent : débit proportionnel au nombre de processus. Pages lentes : pool de 5 bloqué, dès 10 plus d'effet.
Cron : par HTTP ou par les visites, une tâche occupe un des 5 processus ; en ligne de commande, elle ne prend que du calcul.

## Limites

Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ : les écarts de quelques pour cent ne sont pas à interpréter.
Base et client de charge hors des 4 cœurs. Mémoire suffisante partout : le banc ne montre pas ce qui se passe quand le pool dépasse la mémoire.

## Rejouer

`bash run.sh 6 && python3 synthese.py`
