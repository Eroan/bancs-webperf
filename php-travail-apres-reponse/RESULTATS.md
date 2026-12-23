# Résultats : travail de 500 ms après l'envoi de la page

Série du 2026-12-23. PHP-FPM 8.4.28 ; nginx version: nginx/1.26.3 ; Server version: Apache/2.4.72 (Debian) ; mod_php 8.4.29 ; LiteSpeed/1.9.6 Open (BUILD built: Fri Dec 18 16:32:44 UTC 2026)  ; /usr/local/lsws/lsphp84
Témoins : conformes.

## nginx et PHP-FPM

| Méthode | Premier octet (ms) | Fin de la réponse (ms) | Page reçue | Travail allé au bout |
|---|---|---|---|---|
| aucun travail (témoin) | 1 (1 à 1) | 1 (1 à 2) | complet | sans objet |
| travail en fin de script | 503 (502 à 505) | 503 (502 à 505) | complet | 5 sur 5 |
| `register_shutdown_function()` | 502 (501 à 503) | 503 (502 à 504) | complet | 5 sur 5 |
| `flush()` puis travail | 503 (501 à 504) | 503 (501 à 505) | complet | 5 sur 5 |
| `X-Accel-Buffering: no`, `flush()`, travail | 1 (0 à 3) | 504 (502 à 510) | complet | 5 sur 5 |
| `Content-Length`, `flush()`, travail | 504 (502 à 511) | 504 (503 à 511) | complet | 5 sur 5 |
| `fastcgi_finish_request()` ou `litespeed_finish_request()` | 1 (1 à 1) | 1 (1 à 1) | complet | 5 sur 5 |
| même chose, puis `echo` et `flush()` | 1 (1 à 1) | 1 (1 à 1) | complet | 0 sur 5 |
| même chose, `ignore_user_abort(true)` avant | 1 (0 à 1) | 1 (1 à 2) | complet | 5 sur 5 |
| même chose, `echo` pris dans un tampon jeté | 1 (0 à 1) | 1 (1 à 1) | complet | 5 sur 5 |

## Apache, mod_php

| Méthode | Premier octet (ms) | Fin de la réponse (ms) | Page reçue | Travail allé au bout |
|---|---|---|---|---|
| aucun travail (témoin) | 1 (0 à 1) | 1 (1 à 1) | complet | sans objet |
| travail en fin de script | 505 (502 à 506) | 505 (502 à 506) | complet | 5 sur 5 |
| `register_shutdown_function()` | 503 (502 à 504) | 504 (502 à 505) | complet | 5 sur 5 |
| `flush()` puis travail | 1 (1 à 1) | 502 (502 à 504) | complet | 5 sur 5 |
| `X-Accel-Buffering: no`, `flush()`, travail | 1 (1 à 1) | 504 (503 à 505) | complet | 5 sur 5 |
| `Content-Length`, `flush()`, travail | 1 (0 à 1) | 503 (502 à 505) | complet | 5 sur 5 |
| `fastcgi_finish_request()` ou `litespeed_finish_request()` | 1 (1 à 1) | 1 (1 à 1) | indisponible | 0 sur 5 |
| même chose, puis `echo` et `flush()` | 1 (1 à 2) | 1 (1 à 2) | indisponible | 0 sur 5 |
| même chose, `ignore_user_abort(true)` avant | 1 (0 à 1) | 1 (1 à 1) | indisponible | 0 sur 5 |
| même chose, `echo` pris dans un tampon jeté | 1 (1 à 2) | 1 (1 à 2) | indisponible | 0 sur 5 |

## OpenLiteSpeed, lsphp

| Méthode | Premier octet (ms) | Fin de la réponse (ms) | Page reçue | Travail allé au bout |
|---|---|---|---|---|
| aucun travail (témoin) | 1 (0 à 1) | 1 (1 à 1) | complet | sans objet |
| travail en fin de script | 1 (1 à 3) | 502 (502 à 504) | complet | 5 sur 5 |
| `register_shutdown_function()` | 1 (1 à 1) | 502 (501 à 505) | complet | 5 sur 5 |
| `flush()` puis travail | 1 (1 à 1) | 503 (501 à 505) | complet | 5 sur 5 |
| `X-Accel-Buffering: no`, `flush()`, travail | 1 (1 à 3) | 504 (501 à 508) | complet | 5 sur 5 |
| `Content-Length`, `flush()`, travail | 1 (1 à 2) | 502 (502 à 505) | complet | 5 sur 5 |
| `fastcgi_finish_request()` ou `litespeed_finish_request()` | 1 (0 à 3) | 1 (1 à 3) | complet | 5 sur 5 |
| même chose, puis `echo` et `flush()` | 1 (1 à 1) | 1 (1 à 2) | complet | 5 sur 5 |
| même chose, `ignore_user_abort(true)` avant | 1 (1 à 1) | 1 (1 à 1) | complet | 5 sur 5 |
| même chose, `echo` pris dans un tampon jeté | 1 (1 à 1) | 1 (1 à 2) | complet | 5 sur 5 |

## Dix requêtes ensemble, cinq processus, `fastcgi_finish_request()` avant le travail

Cinq plus rapides : 1 (1 à 5) ms ; cinq plus lentes : 500 (495 à 506) ms.

## Requête suivante du même visiteur pendant le travail

Session laissée ouverte : 494 (492 à 496) ms ; refermée par `session_write_close()` : 1 (1 à 1) ms.
