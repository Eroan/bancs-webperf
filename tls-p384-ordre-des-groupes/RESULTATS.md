# Résultats : P-384 dans l’échange de clés, selon la liste du serveur

- nginx version: nginx/1.30.9
- built with OpenSSL 3.5.7 9 Jun 2026 (running with OpenSSL 3.5.10 1 Dec 2026)
- OpenSSL 3.5.10 1 Dec 2026 (Library: OpenSSL 3.5.10 1 Dec 2026)
- nginx version: nginx/1.30.9
- built with OpenSSL 3.0.13 30 Jan 2024
- OpenSSL 3.0.13 30 Jan 2024 (Library: OpenSSL 3.0.13 30 Jan 2024)
- Server version: Apache/2.4.71 (Unix)
- OpenSSL 3.5.9 29 Sep 2026 (Library: OpenSSL 3.5.9 29 Sep 2026)
- client : OpenSSL 4.1.1 1 Dec 2026 (Library: OpenSSL 4.1.1 1 Dec 2026)

## Groupe obtenu

3 passages par case, identiques. « + HRR » : le serveur a demandé une autre part de clé (Hello Retry Request), un aller-retour de plus.

| Serveur | Liste | hybride | hybride-p384 | classique | classique-p384 | hybride-annonce | sans-p384 | tls12 |
|---|---|---|---|---|---|---|---|---|
| s35 | l0 : `aucune directive` | X25519MLKEM768 | X25519MLKEM768 | X25519 | X25519 | X25519MLKEM768 + HRR | X25519 | X25519 |
| s35 | l1 : `X25519MLKEM768/X25519:prime256v1:secp384r1` | X25519MLKEM768 | X25519MLKEM768 | X25519 | secp384r1 | X25519MLKEM768 + HRR | X25519 | X25519 |
| s35 | l2 : `X25519MLKEM768:secp384r1:X25519:prime256v1` | X25519MLKEM768 | X25519MLKEM768 | X25519 | secp384r1 | X25519 | X25519 | X25519 |
| s35 | l3 : `X25519MLKEM768/secp384r1/X25519:prime256v1` | X25519MLKEM768 | X25519MLKEM768 | secp384r1 + HRR | secp384r1 | X25519MLKEM768 + HRR | X25519 | X25519 |
| s30 | m0 : `aucune directive` | X25519 | secp384r1 | X25519 | secp384r1 | X25519 | X25519 | X25519 |
| s30 | m1 : `X25519:prime256v1:secp384r1` | X25519 | secp384r1 | X25519 | secp384r1 | X25519 | X25519 | X25519 |
| s30 | m2 : `secp384r1:X25519:prime256v1` | X25519 | secp384r1 | X25519 | secp384r1 | X25519 | X25519 | X25519 |
| s30 | m2pref : `secp384r1:X25519:prime256v1` (préférence du serveur) | X25519 | secp384r1 | X25519 | secp384r1 | X25519 | X25519 | secp384r1 |
| s30 | m3 : `secp384r1` | secp384r1 + HRR | secp384r1 | secp384r1 + HRR | secp384r1 | secp384r1 + HRR | échec | secp384r1 |
| apache | l1 : `X25519MLKEM768/X25519:prime256v1:secp384r1` | X25519MLKEM768 | X25519MLKEM768 | X25519 | secp384r1 | X25519MLKEM768 + HRR | X25519 | X25519 |
| apache | l3 : `X25519MLKEM768/secp384r1/X25519:prime256v1` | X25519MLKEM768 | X25519MLKEM768 | secp384r1 + HRR | secp384r1 | X25519MLKEM768 + HRR | X25519 | X25519 |

Écarts à `attendus.tsv` : 0 sur 77.

## Navigateurs

Versions : chrome 159.0.8154.113 ; chrome-p384 159.0.8154.113 ; firefox 159.0 ; firefox-sans-hybride 159.0 ; webkit 27.2. Groupe lu dans le journal de nginx ; valeurs GREASE retirées, `0x11ec` (écrit ainsi sous OpenSSL 3.0) rendu par son nom.

| Navigateur | Groupes annoncés | l0 | l1 | l2 | l3 | m0 | m1 | m2 | m2pref | m3 |
|---|---|---|---|---|---|---|---|---|---|---|
| chrome | `X25519MLKEM768:X25519:prime256v1:secp384r1` | X25519MLKEM768 | X25519MLKEM768 | X25519MLKEM768 | X25519MLKEM768 | X25519 | X25519 | X25519 | X25519 | secp384r1 |
| chrome-p384 | `X25519MLKEM768:secp384r1:X25519:prime256v1` | X25519MLKEM768 | X25519MLKEM768 | X25519MLKEM768 | X25519MLKEM768 | secp384r1 | secp384r1 | secp384r1 | secp384r1 | secp384r1 |
| firefox | `X25519MLKEM768:X25519:prime256v1:secp384r1:secp521r1` | X25519MLKEM768 | X25519MLKEM768 | X25519MLKEM768 | X25519MLKEM768 | X25519 | X25519 | X25519 | X25519 | secp384r1 |
| firefox-sans-hybride | `X25519:prime256v1:secp384r1:secp521r1` | X25519 | X25519 | X25519 | secp384r1 | X25519 | X25519 | X25519 | X25519 | secp384r1 |
| webkit | `X25519MLKEM768:X25519:prime256v1:secp384r1:secp521r1` | X25519MLKEM768 | X25519MLKEM768 | X25519MLKEM768 | X25519MLKEM768 | X25519 | X25519 | X25519 | X25519 | secp384r1 |

## Processeur du serveur par connexion neuve

nginx sur un cœur, certificat ECDSA P-256, TLS 1.3, 5 passages de 2 s, six clients. Le journal confirme le groupe de chaque connexion.

| OpenSSL | Liste | Client | Groupe | HRR | Médiane (ms) | Min à max |
|---|---|---|---|---|---|---|
| 3.5 | l1 | hybride | X25519MLKEM768 | non | 0,20 | 0,19 à 0,20 |
| 3.5 | l1 | classique | X25519 | non | 0,16 | 0,16 à 0,16 |
| 3.5 | l1 | classique-p384 | secp384r1 | non | 0,38 | 0,38 à 0,38 |
| 3.5 | l3 | classique | secp384r1 | oui | 0,39 | 0,39 à 0,39 |
| 3.0 | m1 | classique | X25519 | non | 0,16 | 0,16 à 0,17 |
| 3.0 | m1 | classique-p384 | secp384r1 | non | 1,21 | 1,21 à 1,22 |
| 3.0 | m3 | classique | secp384r1 | oui | 1,23 | 1,23 à 1,25 |

## Délai avant le premier octet, connexion neuve

15 mesures par case, lancement du client retranché ; médiane (min à max).

| Serveur | Liste | Client | Groupe | HRR | 150 ms (ms) | 60 ms (ms) |
|---|---|---|---|---|---|---|
| s35 | l1 | classique-p384 | secp384r1 | non | 469 (457 à 484) | 189 (184 à 197) |
| s35 | l1 | classique | X25519 | non | 462 (454 à 505) | 187 (180 à 215) |
| s35 | l1 | hybride | X25519MLKEM768 | non | 472 (462 à 488) | 192 (181 à 198) |
| s35 | l3 | classique | secp384r1 | oui | 624 (618 à 644) | 260 (250 à 278) |
| s30 | m1 | classique | X25519 | non | 465 (454 à 487) | 189 (178 à 197) |
| s30 | m3 | classique | secp384r1 | oui | 624 (618 à 633) | 262 (250 à 293) |
| s35 | l3 | hybride | X25519MLKEM768 | non | 472 (464 à 519) | 189 (181 à 285) |
| s30 | m1 | hybride-p384 | secp384r1 | non | 466 (416 à 481) | 194 (167 à 242) |

Coût du Hello Retry Request : s35, l3 contre l1, client classique : +162 ms et +72 ms ; s30, m3 contre m1 : +159 ms et +73 ms.

Charge moyenne du poste (1, 5, 15 min) avant et après les durées : 11.00 8.51 7.63 ; 5.76 7.10 7.20.
