# Résultats : l'image principale passe-t-elle devant, selon le serveur ?

Fichier produit par `synthese.py`. caddy v2.11.7 ; chrome 159.0.8154.113 ; nginx version: nginx/1.30.9 ; nginx version: nginx/1.31.11.

## Témoins

- 160 premières visites, 5 par case ; protocole attendu partout : oui ; image principale en LCP : 160.
- Priorité donnée par Chrome : image principale High, script Low, autres images Medium, les mêmes en `high` High.

## 1,6 Mbit/s et 150 ms

| Page | Serveur | LCP | min à max | Rang d’arrivée de l’image principale | Script reçu | `load` |
|---|---|---|---|---|---|---|
| image principale seule | nginx 1.30.9, HTTP/2 | 1288 | 1276 à 1292 | 1 |  | 1275 |
| image principale seule | nginx 1.31.11, HTTP/2 | 1288 | 1272 à 1296 | 1 |  | 1279 |
| image principale seule | Caddy 2.11.7, HTTP/2 | 1292 | 1276 à 1304 | 1 |  | 1274 |
| image principale seule | Caddy 2.11.7, HTTP/3 | 1172 | 1168 à 1196 | 1 |  | 1166 |
| avec un script `async` de 100 Ko | nginx 1.30.9, HTTP/2 | 1948 | 1944 à 1980 | 2 | 1346 | 1943 |
| avec un script `async` de 100 Ko | nginx 1.31.11, HTTP/2 | 1952 | 1940 à 1972 | 2 | 1346 | 1940 |
| avec un script `async` de 100 Ko | Caddy 2.11.7, HTTP/2 | 2108 | 1596 à 2116 | 1 | 2093 | 2097 |
| avec un script `async` de 100 Ko | Caddy 2.11.7, HTTP/3 | 1240 | 1220 à 1240 | 1 | 1717 | 1721 |
| avec huit autres images | nginx 1.30.9, HTTP/2 | 1360 | 1352 à 1376 | 1 |  | 7846 |
| avec huit autres images | nginx 1.31.11, HTTP/2 | 1364 | 1356 à 1384 | 1 |  | 5884 |
| avec huit autres images | Caddy 2.11.7, HTTP/2 | 5272 | 4520 à 7408 | 2 |  | 6472 |
| avec huit autres images | Caddy 2.11.7, HTTP/3 | 2380 | 1960 à 2488 | 1 |  | 5842 |
| avec huit autres images, toutes en `fetchpriority="high"` | nginx 1.30.9, HTTP/2 | 1356 | 1352 à 1356 | 1 |  | 5860 |
| avec huit autres images, toutes en `fetchpriority="high"` | nginx 1.31.11, HTTP/2 | 1364 | 1352 à 1376 | 1 |  | 7845 |
| avec huit autres images, toutes en `fetchpriority="high"` | Caddy 2.11.7, HTTP/2 | 6912 | 1288 à 7428 | 2 |  | 6933 |
| avec huit autres images, toutes en `fetchpriority="high"` | Caddy 2.11.7, HTTP/3 | 5780 | 5352 à 5896 | 2 |  | 5846 |

## 9 Mbit/s et 60 ms

| Page | Serveur | LCP | min à max | Rang d’arrivée de l’image principale | Script reçu | `load` |
|---|---|---|---|---|---|---|
| image principale seule | nginx 1.30.9, HTTP/2 | 408 | 396 à 436 | 1 |  | 399 |
| image principale seule | nginx 1.31.11, HTTP/2 | 404 | 392 à 420 | 1 |  | 397 |
| image principale seule | Caddy 2.11.7, HTTP/2 | 420 | 408 à 436 | 1 |  | 401 |
| image principale seule | Caddy 2.11.7, HTTP/3 | 408 | 380 à 412 | 1 |  | 387 |
| avec un script `async` de 100 Ko | nginx 1.30.9, HTTP/2 | 564 | 552 à 616 | 2 | 409 | 554 |
| avec un script `async` de 100 Ko | nginx 1.31.11, HTTP/2 | 572 | 548 à 576 | 2 | 415 | 559 |
| avec un script `async` de 100 Ko | Caddy 2.11.7, HTTP/2 | 588 | 520 à 640 | 2 | 574 | 577 |
| avec un script `async` de 100 Ko | Caddy 2.11.7, HTTP/3 | 428 | 380 à 476 | 1 | 516 | 519 |
| avec huit autres images | nginx 1.30.9, HTTP/2 | 424 | 416 à 428 | 1 |  | 1826 |
| avec huit autres images | nginx 1.31.11, HTTP/2 | 420 | 408 à 424 | 1 |  | 1817 |
| avec huit autres images | Caddy 2.11.7, HTTP/2 | 980 | 440 à 1664 | 4 |  | 1688 |
| avec huit autres images | Caddy 2.11.7, HTTP/3 | 640 | 548 à 804 | 1 |  | 1280 |
| avec huit autres images, toutes en `fetchpriority="high"` | nginx 1.30.9, HTTP/2 | 424 | 416 à 436 | 1 |  | 1264 |
| avec huit autres images, toutes en `fetchpriority="high"` | nginx 1.31.11, HTTP/2 | 424 | 416 à 444 | 1 |  | 1823 |
| avec huit autres images, toutes en `fetchpriority="high"` | Caddy 2.11.7, HTTP/2 | 1864 | 1520 à 1956 | 5 |  | 1849 |
| avec huit autres images, toutes en `fetchpriority="high"` | Caddy 2.11.7, HTTP/3 | 1428 | 1240 à 1556 | 4 |  | 1401 |

Durées en millisecondes, médianes. Rang : place de l’image principale parmi les images et le script de la page, dans l’ordre de fin de réception.
