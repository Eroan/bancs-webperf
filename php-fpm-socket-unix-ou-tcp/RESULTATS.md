# Résultats : nginx vers PHP-FPM, socket Unix ou TCP local

Série du 2026-12-23. PHP 8.4.28 (cli) (built: Nov 19 2026 14:34:02) (NTS) ; nginx version: nginx/1.26.3, même conteneur.

Témoins : conformes.

## Durée d'une requête HTTP complète, une à la fois (µs, médiane et étendue de cinq passages)

| Voie | Réponse de 2 octets | Réponse de 100 Ko |
|---|---|---|
| socket Unix | 83 (75 à 90) | 111 (101 à 126) |
| TCP, 127.0.0.1 | 100 (90 à 105) | 120 (111 à 125) |
| socket Unix, connexions gardées | 60 (52 à 63) | 98 (92 à 150) |
| TCP, connexions gardées | 57 (56 à 62) | 30 573 (28 193 à 34 748) |
| témoin : fichier statique | 21 (15 à 25) | sans objet |

## Débit à 32 requêtes simultanées, huit processus PHP (requêtes par seconde)

| Voie | Réponse de 2 octets | Réponse de 100 Ko |
|---|---|---|
| socket Unix | 51 584 (41 431 à 54 453) | 32 319 (28 507 à 33 091) |
| TCP, 127.0.0.1 | 53 277 (43 022 à 54 531) | 33 216 (32 850 à 35 666) |
| socket Unix, connexions gardées | 51 396 (43 395 à 52 336) | 30 297 (23 416 à 33 510) |
| TCP, connexions gardées | 51 560 (50 127 à 52 451) | 1 149 (1 045 à 1 509) |
| témoin : fichier statique | 193 874 (163 764 à 336 022) | sans objet |

## Douze requêtes après une rafale, huit processus PHP, 4 processus nginx (trois rafales)

| Réglage | Requêtes servies en moins de 100 ms | Codes | La plus longue (s) |
|---|---|---|---|
| sans connexion gardée | 36 sur 36 | 200 : 36 | 0,0 |
| `keepalive 8` et `fastcgi_keep_conn on` | 14 sur 36 | 200 : 14, 504 : 22 | 5,0 |

## File pleine (`listen.backlog = 4`, un processus occupé une seconde par requête, 40 requêtes ensemble)

```
ub	502	34	0.010064
ub	200	6	0.010064
ub	journal	     34 connect() to unix:/run/ub.sock failed (11: Resource temporarily unavailable) while connecting to upstream
tb	000	29	12.0099
tb	200	11	12.0099
somaxconn	4096
```
