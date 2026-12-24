# Résultats : l'image principale passe-t-elle devant, selon le serveur ?

Fichier produit par `synthese.py`. caddy v2.11.7 ; chrome 159.0.8154.113 ; nginx version: nginx/1.30.9 ; nginx version: nginx/1.31.11.

## Témoins

- 160 premières visites, 5 par case ; protocole attendu partout : oui ; image principale en LCP : 160.
- Priorité donnée par Chrome : image principale High, script Low, autres images Medium, les mêmes en `high` High.

## 1,6 Mbit/s et 150 ms

| Page | Serveur | LCP | min à max | Rang d’arrivée de l’image principale | Script reçu | `load` |
|---|---|---|---|---|---|---|
| image principale seule | nginx 1.30.9, HTTP/2 | 1408 | 1404 à 1424 | 1 |  | 1401 |
| image principale seule | nginx 1.31.11, HTTP/2 | 1420 | 1408 à 1432 | 1 |  | 1405 |
| image principale seule | Caddy 2.11.7, HTTP/2 | 1428 | 1424 à 1432 | 1 |  | 1414 |
| image principale seule | Caddy 2.11.7, HTTP/3 | 1172 | 1164 à 1188 | 1 |  | 1167 |
| avec un script `async` de 100 Ko | nginx 1.30.9, HTTP/2 | 1956 | 1948 à 1972 | 2 | 1376 | 1948 |
| avec un script `async` de 100 Ko | nginx 1.31.11, HTTP/2 | 1956 | 1936 à 1964 | 2 | 1369 | 1946 |
| avec un script `async` de 100 Ko | Caddy 2.11.7, HTTP/2 | 1976 | 1960 à 1988 | 2 | 1951 | 1962 |
| avec un script `async` de 100 Ko | Caddy 2.11.7, HTTP/3 | 1236 | 1228 à 1312 | 1 | 1715 | 1717 |
| avec huit autres images | nginx 1.30.9, HTTP/2 | 1428 | 1420 à 1440 | 1 |  | 6039 |
| avec huit autres images | nginx 1.31.11, HTTP/2 | 1440 | 1416 à 1456 | 1 |  | 6054 |
| avec huit autres images | Caddy 2.11.7, HTTP/2 | 5156 | 1948 à 6060 | 2 |  | 6042 |
| avec huit autres images | Caddy 2.11.7, HTTP/3 | 2232 | 2060 à 2460 | 1 |  | 5837 |
| avec huit autres images, toutes en `fetchpriority="high"` | nginx 1.30.9, HTTP/2 | 1432 | 1416 à 1436 | 1 |  | 6040 |
| avec huit autres images, toutes en `fetchpriority="high"` | nginx 1.31.11, HTTP/2 | 1424 | 1420 à 1432 | 1 |  | 6038 |
| avec huit autres images, toutes en `fetchpriority="high"` | Caddy 2.11.7, HTTP/2 | 4104 | 2028 à 6048 | 2 |  | 6045 |
| avec huit autres images, toutes en `fetchpriority="high"` | Caddy 2.11.7, HTTP/3 | 5856 | 5772 à 5876 | 2 |  | 5846 |

## 9 Mbit/s et 60 ms

| Page | Serveur | LCP | min à max | Rang d’arrivée de l’image principale | Script reçu | `load` |
|---|---|---|---|---|---|---|
| image principale seule | nginx 1.30.9, HTTP/2 | 488 | 484 à 500 | 1 |  | 478 |
| image principale seule | nginx 1.31.11, HTTP/2 | 488 | 476 à 504 | 1 |  | 480 |
| image principale seule | Caddy 2.11.7, HTTP/2 | 492 | 480 à 496 | 1 |  | 482 |
| image principale seule | Caddy 2.11.7, HTTP/3 | 396 | 360 à 440 | 1 |  | 391 |
| avec un script `async` de 100 Ko | nginx 1.30.9, HTTP/2 | 584 | 572 à 592 | 2 | 468 | 570 |
| avec un script `async` de 100 Ko | nginx 1.31.11, HTTP/2 | 588 | 576 à 592 | 2 | 475 | 577 |
| avec un script `async` de 100 Ko | Caddy 2.11.7, HTTP/2 | 576 | 492 à 624 | 1 | 585 | 586 |
| avec un script `async` de 100 Ko | Caddy 2.11.7, HTTP/3 | 408 | 376 à 416 | 1 | 493 | 494 |
| avec huit autres images | nginx 1.30.9, HTTP/2 | 488 | 480 à 496 | 1 |  | 1305 |
| avec huit autres images | nginx 1.31.11, HTTP/2 | 488 | 476 à 504 | 1 |  | 1301 |
| avec huit autres images | Caddy 2.11.7, HTTP/2 | 988 | 596 à 1316 | 2 |  | 1305 |
| avec huit autres images | Caddy 2.11.7, HTTP/3 | 644 | 576 à 708 | 1 |  | 1302 |
| avec huit autres images, toutes en `fetchpriority="high"` | nginx 1.30.9, HTTP/2 | 492 | 472 à 588 | 1 |  | 1302 |
| avec huit autres images, toutes en `fetchpriority="high"` | nginx 1.31.11, HTTP/2 | 484 | 480 à 492 | 1 |  | 1298 |
| avec huit autres images, toutes en `fetchpriority="high"` | Caddy 2.11.7, HTTP/2 | 1056 | 640 à 1304 | 2 |  | 1317 |
| avec huit autres images, toutes en `fetchpriority="high"` | Caddy 2.11.7, HTTP/3 | 1392 | 1260 à 1492 | 4 |  | 1389 |

Durées en millisecondes, médianes. Rang : place de l’image principale parmi les images et le script de la page, dans l’ordre de fin de réception.
