# Résultats : verrou de session PHP

Série du 2026-12-23. PHP 8.4.28 (cli) (built: Nov 19 2026 14:34:02) (NTS) ; phpredis 6.4.0 ; nginx version: nginx/1.26.3 ; Redis server v=8.10.2 sha=00000000:1 malloc=jemalloc-5.3.0 bits=64 build=c4a0461010fb17f1
Témoins : conformes.


## Quatre requêtes parallèles de 300 ms, fin de la dernière (ms)

| Sessions | `session_start()` gardée ouverte | `read_and_close` | `session_write_close()` avant l'attente | Témoin : quatre visiteurs | Témoin : sans session |
|---|---|---|---|---|---|
| fichiers | 1211 (1205 à 1292) | 304 (301 à 342) | 304 (302 à 323) | 302 (301 à 326) | 304 (302 à 312) |
| Redis, réglages d'usine | 305 (302 à 309) | 304 (303 à 307) | 306 (304 à 315) | 307 (302 à 340) | 304 (303 à 321) |
| Redis, `locking_enabled = 1` | 1237 (1224 à 1260) | 351 (327 à 371) | 329 (324 à 350) | 306 (303 à 331) | 304 (303 à 323) |

## Dix requêtes d'un même visiteur sur un pool de cinq processus : attente d'un autre visiteur, page sans session (ms)

| Sessions | Session gardée ouverte | Session refermée avant l'attente |
|---|---|---|
| fichiers | 1776 (1761 à 1835) | 553 (552 à 554) |
| Redis, réglages d'usine | 568 (515 à 579) | 560 (553 à 609) |
| Redis, `locking_enabled = 1` | 1776 (1774 à 1859) | 557 (555 à 590) |

## Deux écritures parallèles de clés différentes : clés relues ensuite

| Sessions | Clés relues (nombre de passages) |
|---|---|
| fichiers | a+b : 7 |
| Redis, réglages d'usine | b : 7 |
| Redis, `locking_enabled = 1` | a+b : 7 |

## Verrou tenu 3 s, seconde requête partie 100 ms après

| Sessions | Durée de la seconde requête (ms) | Réponse |
|---|---|---|
| fichiers | 2901 | `marque=verrou ouverte=true verrou_ms=2899 handler=files erreur=` |
| Redis, `locking_enabled = 1` | 2291 | `marque=verrou ouverte=false verrou_ms=2289 handler=redis erreur=session_start(): Failed to read session data: redis (path: tcp://phpsess-redis:6379)` |

## En-têtes de réponse

```
### s.php?m=aucune&ms=0
HTTP/1.1 200 OK
### s.php?m=verrou&ms=0
HTTP/1.1 200 OK
Set-Cookie: PHPSESSID=<id>; path=/
Expires: Thu, 19 Nov 1981 08:52:00 GMT
Cache-Control: no-store, no-cache, must-revalidate
Pragma: no-cache
### s.php?m=rc&ms=0
HTTP/1.1 200 OK
Set-Cookie: PHPSESSID=<id>; path=/
Expires: Thu, 19 Nov 1981 08:52:00 GMT
Cache-Control: no-store, no-cache, must-revalidate
Pragma: no-cache
### s.php?m=sanscache&ms=0
HTTP/1.1 200 OK
Set-Cookie: PHPSESSID=<id>; path=/
```
