# Résultats : cookies trop lourds

Série du 2026-12-23, serveurs aux réglages d'usine sauf mention.

Témoins : conformes.

## Plus long en-tête `Cookie` accepté (un seul en-tête, valeur après `Cookie: `)

| Serveur | Taille acceptée (octets) | Code au-dessus | Début du corps |
|---|---|---|---|
| nginx 1.30.9, HTTP/1.1 | 8 182 | 400 | 400 Request Header Or Cookie Too Large 400 Bad Request Request Header Or Cookie Too Large nginx/1.30.9 |
| nginx 1.30.9, HTTP/2 | 10 247 | 000 | (aucune réponse, connexion ou flux coupé) |
| nginx, `large_client_header_buffers 4 32k`, HTTP/1.1 | 32 758 | 400 | 400 Request Header Or Cookie Too Large 400 Bad Request Request Header Or Cookie Too Large nginx/1.30.9 |
| nginx, `large_client_header_buffers 4 32k`, HTTP/2 | 40 998 | 000 | (aucune réponse, connexion ou flux coupé) |
| Apache 2.4.71 | 8 183 | 400 | 400 Bad Request Bad Request Your browser sent a request that this server could not understand. Size of a request header field exceeds server limit. |
| Apache, `LimitRequestFieldSize 32768` | 32 761 | 400 | 400 Bad Request Bad Request Your browser sent a request that this server could not understand. Size of a request header field exceeds server limit. |
| OpenLiteSpeed 1.9.6 | 65 443 | 414 | 414 Request-URI Too Large @media (prefers-color-scheme:dark){body{background-color:#000!important}} 414 Request-URI Too Large The request URL is over the maxim |
| Caddy 2.11.7 | 14 259 | 431 | 431 Request Header Fields Too Large |
| Node 24 | 16 331 | 431 | (aucune réponse, connexion ou flux coupé) |

## Dix requêtes sur une connexion, montant à 1 Mbit/s, aller-retour ajouté de 100 ms (médianes de trois passages)

| Cookie | HTTP/1.1, octets envoyés | HTTP/1.1, durée (ms) | HTTP/2, octets envoyés | HTTP/2, durée (ms) |
|---|---|---|---|---|
| aucun | 4 008 | 1 294 | 3 756 | 1 267 |
| 1 024 octets | 14 368 | 1 360 | 4 589 | 1 282 |
| 4 096 octets | 45 748 | 1 602 | 37 306 | 1 538 |
| 8 192 octets | 87 368 | 1 966 | 70 736 | 1 806 |

## Dix requêtes en HTTP/2 : cookie en un seul champ, ou un champ par cookie (client Node, octets écrits)

| Cookies | Envoi | Première requête | Deuxième requête | Total des dix |
|---|---|---|---|---|
| aucun | un champ | 78 | 21 | 267 |
| 1 cookie de 2 048 | un champ | 1 726 | 22 | 1 924 |
| 1 cookie de 2 048 | un champ par cookie | 1 715 | 22 | 1 913 |
| 4 cookies de 512 | un champ | 1 733 | 22 | 1 931 |
| 4 cookies de 512 | un champ par cookie | 1 741 | 25 | 1 966 |
| 1 cookie de 4 096 | un champ | 3 373 | 3 316 | 33 217 |
| 1 cookie de 4 096 | un champ par cookie | 3 350 | 3 293 | 32 987 |
| 8 cookies de 512 | un champ | 3 390 | 3 333 | 33 387 |
| 8 cookies de 512 | un champ par cookie | 3 409 | 3 367 | 33 712 |
| 2 cookies de 4 096 | un champ | 6 641 | 6 584 | 65 897 |
| 2 cookies de 4 096 | un champ par cookie | 6 647 | 6 590 | 65 957 |
| 16 cookies de 512 | un champ | 6 694 | 6 637 | 66 427 |
| 16 cookies de 512 | un champ par cookie | 6 732 | 6 690 | 66 942 |

## Chrome réel, dix `fetch()` successifs : octets de requête comptés par nginx (`$request_length`)

| Cookies | HTTP/1.1, dix requêtes | HTTP/2, première | HTTP/2, dernière | HTTP/2, dix requêtes |
|---|---|---|---|---|
| aucun | 5 750 | 45 | 30 | 315 |
| 4 de 512 octets | 26 550 | 95 | 35 | 410 |
| 8 de 512 octets | 47 230 | 3 712 | 3 712 | 37 120 |
| 1 de 2 048 octets | 26 420 | 94 | 33 | 391 |
| 1 de 4 000 octets | 45 940 | 3 593 | 3 593 | 35 930 |
| 2 de 4 000 octets | 85 990 | 6 812 | 6 812 | 68 120 |

## Total de cookies refusé par nginx 1.30.9 d'usine, Chrome 159.0.8154.113, cookies de 2 047 octets

| Protocole | Cookies acceptés | Longueur de `document.cookie` acceptée | Au-dessus |
|---|---|---|---|
| HTTP/1.1 | 3 | 6 145 | 400 |
| HTTP/2 | 15 | 30 733 | ERR_CONNECTION_CLOSED |
