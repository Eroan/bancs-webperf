# Résultats : sérialisation et compression du cache objet (phpredis)

Série du 2026-12-23. WordPress 7.2 ; WooCommerce 11.4.0 ; PHP 8.4.28 ; phpredis 6.4.0 ; igbinary 3.2.17RC1 ; Redis 8.10.2.

Témoins : conformes.

Jeu : 415 valeurs écrites par cinq pages, 297 209 octets une fois sérialisées par PHP (380 de moins de 1 Ko, 31 de 1 à 10 Ko, 4 de plus de 10 Ko, qui font 170 978 octets). 1 valeur(s) sur 416 écartée(s) : objets d'une classe absente du banc.

## Mémoire et durée pour le jeu entier, une clé à la fois, Redis local (médianes de 20 passages)

| Sérialisation | Compression | Mémoire Redis (octets) | Écart | Écriture du jeu (µs) | Lecture du jeu (µs) | dont grandes valeurs, lecture (µs) |
|---|---|---|---|---|---|---|
| PHP | aucune | 338 323 | référence | 5 442 | 5 170 | 124 |
| PHP | lzf | 157 218 | − 54 % | 6 747 | 5 513 | 266 |
| PHP | lz4 | 171 382 | − 49 % | 5 856 | 5 248 | 142 |
| PHP | zstd | 126 131 | − 63 % | 6 570 | 5 594 | 214 |
| igbinary | aucune | 297 648 | − 12 % | 5 566 | 5 179 | 110 |
| igbinary | lzf | 148 118 | − 56 % | 6 769 | 5 439 | 250 |
| igbinary | lz4 | 157 401 | − 53 % | 5 890 | 5 264 | 126 |
| igbinary | zstd | 122 762 | − 64 % | 6 596 | 5 507 | 200 |

## Même jeu, Redis sur un autre hôte (`netem`, 0,5 ms posée ; médianes de 3 passages)

| Sérialisation | Compression | Lecture du jeu (ms) | Lecture des grandes valeurs (ms) |
|---|---|---|---|
| PHP | aucune | 369,8 | 4,7 |
| PHP | lzf | 362,1 | 4,2 |
| PHP | lz4 | 358,4 | 3,9 |
| PHP | zstd | 373,0 | 3,6 |
| igbinary | aucune | 343,4 | 3,7 |
| igbinary | lzf | 367,3 | 4,0 |
| igbinary | lz4 | 370,4 | 4,2 |
| igbinary | zstd | 367,4 | 3,9 |
