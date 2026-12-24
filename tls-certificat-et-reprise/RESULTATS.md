# Résultats : type de clé du certificat, version de TLS et reprise de session

nginx version: nginx/1.30.9 ; OpenSSL 3.5.10 1 Dec 2026 (Library: OpenSSL 3.5.10 1 Dec 2026) ; OpenSSL 4.1.1 1 Dec 2026 (Library: OpenSSL 4.1.1 1 Dec 2026)

## Coût processeur d’une connexion côté serveur

nginx sur un cœur, 5 passages de 2 s, six clients. Processeur consommé par le conteneur divisé par le nombre de connexions, une requête par connexion.

| Certificat | TLS 1.3, connexion neuve (ms) | Connexions par seconde et par cœur | TLS 1.3, reprise (ms) | TLS 1.2, neuve (ms) | TLS 1.2, reprise (ms) |
|---|---|---|---|---|---|
| RSA 2 048 | 0,52 | 1 906 | 0,17 | 0,46 | 0,06 |
| RSA 4 096 | 2,30 | 435 | 0,17 | 2,22 | 0,06 |
| ECDSA P-256 | 0,20 | 5 128 | 0,17 | 0,14 | 0,06 |
| ECDSA P-384 | 0,28 | 3 553 | 0,17 | 0,22 | 0,06 |

Témoin : sessions réellement reprises, 100,0 % au moins des connexions des cas « reprise », 0,0 % au plus des cas « neuve ».

## Octets

| Certificat | Feuille (octets) | Intermédiaire (octets) | Lus par le client pendant la négociation TLS 1.3 |
|---|---|---|---|
| RSA 2 048 | 880 | 873 | 3 406 |
| RSA 4 096 | 1 136 | 873 | 3 918 |
| ECDSA P-256 | 513 | 532 | 2 513 |
| ECDSA P-384 | 541 | 533 | 2 574 |

## Délai avant le premier octet, connexion neuve

15 mesures par case, lancement du client retranché.

| Certificat | Version | Session | Réseau lent, 150 ms (ms) | Réseau rapide, 60 ms (ms) |
|---|---|---|---|---|
| RSA 2 048 | TLS 1.3 | neuve | 484 | 194 |
| RSA 4 096 | TLS 1.2 | neuve | 654 | 271 |
| RSA 4 096 | TLS 1.2 | reprise | 479 | 204 |
| RSA 4 096 | TLS 1.3 | neuve | 492 | 205 |
| RSA 4 096 | TLS 1.3 | reprise | 481 | 205 |
| RSA 4 096 | TLS 1.3 | reprise, 0-RTT | 321 | 134 |
| ECDSA P-256 | TLS 1.2 | neuve | 626 | 263 |
| ECDSA P-256 | TLS 1.2 | reprise | 472 | 203 |
| ECDSA P-256 | TLS 1.3 | neuve | 482 | 194 |
| ECDSA P-256 | TLS 1.3 | reprise | 482 | 203 |
| ECDSA P-256 | TLS 1.3 | reprise, 0-RTT | 319 | 137 |
| ECDSA P-384 | TLS 1.3 | neuve | 481 | 198 |
