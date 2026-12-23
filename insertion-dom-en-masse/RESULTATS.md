# Résultats : insérer mille cartes dans la page

Série du 2026-12-23, Chrome 159.0.8154.113, Firefox 159.0, WebKit 27.2, Mac ARM. Une carte : huit éléments.

Témoins : conformes.

## Mille cartes, script puis style et mise en page (ms, médiane et étendue)

| Écriture | Chrome | Firefox | WebKit | Chrome, processeur ralenti 4 fois |
|---|---|---|---|---|
| createElement, ajout direct à chaque carte | 23,0 (22,5 à 23,6) | 30,3 (28,2 à 50,5) | 54,6 (53,9 à 55,9) | 99 (94 à 104) |
| insertAdjacentHTML, une seule chaîne | 23,3 (23,1 à 24,8) | 26,0 (25,2 à 26,4) | 54,1 (53,7 à 55,4) | 104 (97 à 106) |
| innerHTML, une seule chaîne | 23,4 (22,7 à 24,4) | 31,2 (23,9 à 34,2) | 54,6 (54,4 à 55,8) | 101 (101 à 109) |
| template cloné, replaceChildren(...) | 23,6 (22,3 à 24,2) | 28,4 (24,4 à 30,4) | 53,9 (52,9 à 72,9) | 103 (103 à 106) |
| template cloné, ajout direct à chaque carte | 24,0 (22,5 à 24,4) | 30,1 (27,0 à 62,9) | 54,2 (53,5 à 55,1) | 105 (96 à 108) |
| createElement, DocumentFragment | 24,1 (22,9 à 25,5) | 32,4 (27,8 à 39,2) | 55,6 (54,4 à 56,2) | 103 (97 à 104) |
| template cloné, DocumentFragment | 24,6 (22,2 à 25,4) | 27,7 (26,1 à 39,7) | 54,9 (54,7 à 55,5) | 106 (105 à 109) |
| insertAdjacentHTML à chaque carte | 25,2 (24,8 à 25,5) | 27,3 (25,1 à 34,1) | 55,5 (55,0 à 71,0) | 107 (107 à 109) |
| template cloné, hauteur lue à chaque carte | 261,7 (254,2 à 286,1) | 995,4 (807,2 à 1132,2) | 503,3 (490,4 à 512,9) | 1270 (1128 à 1450) |
| innerHTML += à chaque carte | 1352,1 (1348,5 à 1355,4) | 1487,8 (1484,3 à 2402,3) | 2740,5 (2731,0 à 2758,7) | 5933 (5933 à 5933) |

## Mille cartes, script seul (ms)

| Écriture | Chrome | Firefox | WebKit |
|---|---|---|---|
| createElement, ajout direct à chaque carte | 2,1 (2,1 à 2,2) | 6,4 (6,0 à 12,9) | 4,2 (3,7 à 4,5) |
| insertAdjacentHTML, une seule chaîne | 2,3 (2,2 à 2,5) | 3,9 (3,0 à 4,1) | 4,3 (4,3 à 4,4) |
| innerHTML, une seule chaîne | 2,4 (2,3 à 2,5) | 3,9 (2,6 à 4,6) | 4,4 (4,3 à 4,4) |
| template cloné, replaceChildren(...) | 2,3 (2,2 à 2,3) | 3,9 (3,5 à 4,7) | 3,2 (3,1 à 3,4) |
| template cloné, ajout direct à chaque carte | 2,2 (2,1 à 2,2) | 6,3 (5,2 à 10,5) | 3,3 (3,3 à 3,4) |
| createElement, DocumentFragment | 2,4 (2,3 à 2,8) | 5,8 (5,2 à 6,9) | 4,3 (4,3 à 4,4) |
| template cloné, DocumentFragment | 2,4 (2,3 à 2,5) | 5,0 (4,4 à 9,8) | 3,9 (3,8 à 4,0) |
| insertAdjacentHTML à chaque carte | 3,6 (3,4 à 3,8) | 4,1 (3,5 à 11,2) | 5,1 (5,1 à 7,2) |
| template cloné, hauteur lue à chaque carte | 261,7 (254,2 à 286,1) | 995,4 (807,2 à 1132,1) | 503,3 (490,4 à 512,8) |
| innerHTML += à chaque carte | 1330,3 (1326,5 à 1334,9) | 1465,9 (1463,1 à 2346,4) | 2689,2 (2677,9 à 2708,4) |

## Vingt-quatre cartes, script puis style et mise en page (ms)

| Écriture | Chrome | Firefox | WebKit |
|---|---|---|---|
| createElement, ajout direct à chaque carte | 1,62 (1,57 à 1,80) | 2,74 (2,68 à 3,72) | 2,64 (2,58 à 2,76) |
| insertAdjacentHTML, une seule chaîne | 1,64 (1,61 à 1,82) | 2,54 (2,32 à 2,64) | 2,52 (2,46 à 2,60) |
| innerHTML, une seule chaîne | 1,82 (1,69 à 1,91) | 2,34 (1,24 à 2,48) | 2,48 (2,44 à 2,54) |
| template cloné, replaceChildren(...) | 1,66 (1,61 à 1,85) | 2,70 (1,50 à 6,56) | 2,48 (2,44 à 2,50) |
| template cloné, ajout direct à chaque carte | 1,61 (1,50 à 1,73) | 2,62 (1,50 à 4,62) | 2,62 (2,48 à 2,64) |
| createElement, DocumentFragment | 1,96 (1,64 à 2,03) | 1,66 (1,66 à 12,08) | 2,64 (2,60 à 2,68) |
| template cloné, DocumentFragment | 1,72 (1,67 à 1,82) | 2,58 (1,58 à 3,20) | 2,46 (2,44 à 2,54) |
| insertAdjacentHTML à chaque carte | 1,62 (1,59 à 1,82) | 2,42 (2,12 à 2,54) | 2,50 (2,46 à 2,58) |
| template cloné, hauteur lue à chaque carte | 2,01 (1,90 à 2,08) | 3,98 (3,72 à 4,48) | 3,48 (3,44 à 4,08) |
| innerHTML += à chaque carte | 2,42 (2,32 à 2,59) | 3,40 (2,28 à 5,30) | 3,94 (3,90 à 3,96) |

## Ce qui survit à l'ajout d'un paragraphe dans un bloc déjà rempli

| Navigateur | Écriture | Écouteur du bouton | Texte saisi | Focus |
|---|---|---|---|---|
| Chrome | innerHTML += | perdu | perdu | perdu |
| Chrome | insertAdjacentHTML | conservé | conservé | conservé |
| Firefox | innerHTML += | perdu | perdu | perdu |
| Firefox | insertAdjacentHTML | conservé | conservé | conservé |
| WebKit | innerHTML += | perdu | perdu | perdu |
| WebKit | insertAdjacentHTML | conservé | conservé | conservé |
