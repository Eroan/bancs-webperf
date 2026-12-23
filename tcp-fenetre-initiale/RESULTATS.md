# Résultats : fenêtre TCP initiale

Série du 2026-12-23, nginx 1.30.9, TLS 1.3, aller-retour de 100 ms. tcp_slow_start_after_idle 1, congestion cubic.

Témoins : conformes.

## Octets cumulés reçus, réponse de 300 Ko, par aller-retour après l'envoi de la requête (médianes)

| Fenêtre | 1er (avant 150 ms) | 2e (avant 250 ms) | 3e (avant 350 ms) | 4e (avant 450 ms) |
|---|---|---|---|---|
| 10 segments | 0 | 32 768 | 98 304 | 212 992 |
| 20 segments | 16 384 | 81 920 | 147 456 | 212 992 |
| 30 segments | 32 768 | 114 688 | 163 840 | 307 453 |
| 10 segments, `ssl_buffer_size 4k` | 8 192 | 36 864 | 94 208 | 208 896 |

## Fin de la réponse selon sa taille (ms, médianes)

| Fenêtre | 5 Ko | 10 Ko | 12 Ko | 14 Ko | 20 Ko | 30 Ko | 45 Ko | 60 Ko | 100 Ko | 150 Ko | 300 Ko |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 segments | 102 | 101 | 202 | 202 | 202 | 205 | 303 | 303 | 406 | 407 | 507 |
| 20 segments | 103 | 103 | 101 | 102 | 101 | 202 | 203 | 203 | 302 | 304 | 607 |
| 30 segments | 101 | 102 | 101 | 101 | 101 | 102 | 203 | 202 | 203 | 304 | 409 |
| 10 segments, `ssl_buffer_size 4k` | 104 | 102 | 202 | 201 | 203 | 204 | 305 | 303 | 405 | 410 | 509 |
| 10 segments, 5 Mbit/s et file de 20 paquets | 111 | 120 | 207 | 210 | 220 | 236 | 320 | 344 | 430 | 564 | 918 |
| 30 segments, 5 Mbit/s et file de 20 paquets | 111 | 120 | 123 | 127 | 137 | 154 | 217 | 242 | 347 | 470 | 815 |

## Premier octet déchiffré par le client selon la taille de la réponse (ms, médianes)

| Réglage | 5 Ko | 10 Ko | 12 Ko | 14 Ko | 20 Ko | 30 Ko |
|---|---|---|---|---|---|---|
| 10 segments | 102 | 101 | 202 | 202 | 202 | 204 |
| 20 segments | 103 | 103 | 101 | 102 | 101 | 102 |
| 30 segments | 101 | 102 | 101 | 101 | 101 | 102 |
| 10 segments, `ssl_buffer_size 4k` | 104 | 102 | 102 | 101 | 102 | 103 |

## Plus grosse réponse complète au premier aller-retour (corps, pas de 250 octets)

| Réglage | Octets |
|---|---|
| 10 segments, `ssl_buffer_size 16k` | 11 250 |
| 10 segments, `ssl_buffer_size 4k` | 10 750 |
| 10 segments, 4k, `ssl_session_tickets off` | 10 750 |
| 20 segments, 16k | plus de 14 500 |

## Réponse de 60 Ko sur une connexion déjà chaude (300 Ko reçus avant)

| `tcp_slow_start_after_idle` | Aussitôt (ms) | Après 1 s d'inactivité (ms) |
|---|---|---|
| 1 (usine) | 102 | 208 |
| 0 | 106 | 105 |

## Paquets utiles envoyés par nginx, réponse de 20 Ko, fenêtre de 10 (`tcpdump` côté client)

| Protocole | Instant (ms) | Segments | Octets | Détail |
|---|---|---|---|---|
| https | 200 | 2 | 1 819 | 1448, 371 |
| https | 300 | 10 | 12 190 | 303, 303, 1448, 1448, 1448, 1448, 1448, 1448, 1448, 1448 |
| https | 400 | 7 | 9 196 | 1448, 1448, 1448, 1448, 1448, 1448, 508 |
| http | 200 | 10 | 13 288 | 256, 1448, 1448, 1448, 1448, 1448, 1448, 1448, 1448, 1448 |
| http | 300 | 6 | 7 448 | 1448, 1448, 1448, 1448, 1448, 208 |
