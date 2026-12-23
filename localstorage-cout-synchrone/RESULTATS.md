# Résultats : coût synchrone de `localStorage`

Série du 2026-12-23, Chrome 159.0.8154.113, Firefox 159.0, WebKit 27.2, Mac ARM, sans ralentissement du processeur.

Témoins : conformes.

## Premier accès (ms, médiane et étendue)

| Navigateur | Volume stocké | Navigateur relancé | Seconde page, même navigateur | Seconde page, processeur ralenti 9 fois |
|---|---|---|---|---|
| Chrome | une clé | 0,27 (0,26 à 0,74) | 0,20 (0,20 à 0,21) | 2,10 (1,99 à 3,20) |
| Chrome | 100 Ko | 0,48 (0,47 à 0,65) | 0,33 (0,29 à 0,38) | 2,98 (1,24 à 4,18) |
| Chrome | 1000 Ko | 2,02 (1,85 à 2,30) | 1,59 (1,37 à 1,87) | 5,38 (4,31 à 6,14) |
| Chrome | 4500 Ko | 6,79 (6,64 à 7,33) | 4,62 (4,24 à 5,51) | 20,88 (17,67 à 23,24) |
| Firefox | une clé | 1,52 (1,40 à 1,76) | 0,04 (0,04 à 0,08) | sans objet |
| Firefox | 100 Ko | 1,50 (1,38 à 2,64) | 0,04 (0,04 à 0,06) | sans objet |
| Firefox | 1000 Ko | 1,76 (1,52 à 1,96) | 0,04 (0,02 à 0,06) | sans objet |
| Firefox | 4500 Ko | 1,68 (1,60 à 1,82) | 0,04 (0,04 à 0,06) | sans objet |
| WebKit | une clé | 0,04 (0,04 à 0,32) | 0,04 (0,02 à 0,06) | sans objet |
| WebKit | 100 Ko | 0,08 (0,02 à 1,46) | 0,04 (0,02 à 0,28) | sans objet |
| WebKit | 1000 Ko | 0,04 (0,04 à 0,06) | 0,04 (0,02 à 0,78) | sans objet |
| WebKit | 4500 Ko | 0,54 (0,30 à 11,40) | 5,70 (4,68 à 5,86) | sans objet |

## Accès suivants, 4,5 Mo stockés

| Navigateur | Lecture de 20 octets (µs) | Écriture de 20 octets (µs) | Écriture de 100 Ko (ms) |
|---|---|---|---|
| Chrome | 0,4 | 1,7 | 0,11 |
| Firefox | 0,4 | 1,2 | 0,12 |
| WebKit | 0,2 | 0,6 | 0,04 |

## État JSON d'une seule clé

| Navigateur | Taille (caractères) | `getItem()` (ms) | `JSON.parse()` (ms) |
|---|---|---|---|
| Chrome | 992 763 | 0,04 (0,03 à 0,05) | 1,77 (1,75 à 1,83) |
| Firefox | 992 763 | 0,00 (0,00 à 0,02) | 2,52 (2,50 à 2,98) |
| WebKit | 992 763 | 0,00 (0,00 à 0,00) | 1,54 (1,46 à 1,64) |
