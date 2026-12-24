# Résultats : sérialisation et compression du cache objet (phpredis)

Série du 2026-12-23. WordPress 7.2 ; WooCommerce 11.4.0 ; PHP 8.4.28 ; phpredis 6.4.0 ; igbinary 3.2.17RC1 ; Redis 8.10.2.

Témoins : conformes.

Jeu : 415 valeurs écrites par cinq pages, 297 209 octets une fois sérialisées par PHP (380 de moins de 1 Ko, 31 de 1 à 10 Ko, 4 de plus de 10 Ko, qui font 170 978 octets). 1 valeur(s) sur 416 écartée(s) : objets d'une classe absente du banc.

## Mémoire et durée pour le jeu entier, une clé à la fois, Redis local (médianes de 20 passages)

| Sérialisation | Compression | Mémoire Redis (octets) | Écart | Écriture du jeu (µs) | Lecture du jeu (µs) | dont grandes valeurs, lecture (µs) |
|---|---|---|---|---|---|---|
| PHP | aucune | 338 323 | référence | 5 392 | 5 110 | 116 |
| PHP | lzf | 157 218 | − 54 % | 6 562 | 5 372 | 258 |
| PHP | lz4 | 171 382 | − 49 % | 5 750 | 5 140 | 137 |
| PHP | zstd | 126 131 | − 63 % | 6 434 | 5 493 | 204 |
| igbinary | aucune | 297 648 | − 12 % | 5 434 | 5 085 | 108 |
| igbinary | lzf | 148 118 | − 56 % | 6 598 | 5 346 | 246 |
| igbinary | lz4 | 157 401 | − 53 % | 5 788 | 5 130 | 125 |
| igbinary | zstd | 122 762 | − 64 % | 6 426 | 5 425 | 194 |

## Même jeu, Redis sur un autre hôte (`netem`, 0,5 ms posée ; médianes de 3 passages)

| Sérialisation | Compression | Lecture du jeu (ms) | Lecture des grandes valeurs (ms) |
|---|---|---|---|
| PHP | aucune | 467,0 | 5,5 |
| PHP | lzf | 482,8 | 4,6 |
| PHP | lz4 | 504,6 | 4,9 |
| PHP | zstd | 475,1 | 4,9 |
| igbinary | aucune | 508,6 | 5,0 |
| igbinary | lzf | 486,9 | 6,1 |
| igbinary | lz4 | 560,1 | 5,1 |
| igbinary | zstd | 400,5 | 5,2 |
