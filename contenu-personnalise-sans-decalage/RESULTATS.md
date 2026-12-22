# Résultats : contenu personnalisé au-dessus du premier écran, avec ou sans décalage

Série `serie-5p-2026-12-22T10-14-18-722Z.json` du 2026-12-22 : 5 passages, Playwright 1.65.0, sans fenêtre. Moteurs lancés : chrome 159.0.8154.113, firefox 159.0, webkit 27.2. Script externe servi à 300 ms, donnée à 500 ms de plus, corps tardif à 600 ms. Charge du poste : 4.6 au début, 6.2 à la fin.

Fichier produit par `synthese.py`. « Décalage » : le haut de la bannière change entre deux images après le premier rendu. FCP en ms, médiane [min, max].

| Moteur | Cas | Décalage | FCP | CLS (Chrome) | Bloc affiché | Conforme à l'attendu |
|---|---|---|---|---|---|---|
| chrome | `temoin-vide` | 0/5 | 44 [44, 52] | 0.000 | 0/5 | oui |
| chrome | `async` | 5/5 | 40 [36, 56] | 0.105 | 5/5 | oui |
| chrome | `async-blocking` | 0/5 | 332 [324, 336] | 0.000 | 5/5 | oui |
| chrome | `defer-blocking` | 0/5 | 332 [320, 340] | 0.000 | 5/5 | oui |
| chrome | `async-blocking/neuf` | 0/5 | 324 [316, 332] | 0.000 | 0/5 | oui |
| chrome | `en-ligne` | 0/5 | 48 [44, 56] | 0.000 | 5/5 | oui |
| chrome | `en-ligne/neuf` | 0/5 | 52 [40, 56] | 0.000 | 0/5 | oui |
| chrome | `reserve` | 0/5 | 40 [36, 48] | 0.000 | 5/5 | oui |
| chrome | `reserve/neuf` | 0/5 | 52 [48, 60] | 0.000 | 0/5 | oui |
| chrome | `module-await-fetch` | 5/5 | 328 [320, 336] | 0.105 | 5/5 | oui |
| chrome | `module-import-json` | 0/5 | 828 [824, 832] | 0.000 | 5/5 | oui |
| chrome | `corps-tardif/querySelector` | 0/5 | 632 [612, 636] | 0.000 | 0/5 | oui |
| chrome | `corps-tardif/element` | 0/5 | 620 [612, 624] | 0.000 | 5/5 | oui |
| firefox | `temoin-vide` | 0/5 | 11 [9, 19] | - | 0/5 | oui |
| firefox | `async` | 5/5 | 24 [12, 25] | - | 5/5 | oui |
| firefox | `async-blocking` | 5/5 | 19 [10, 23] | - | 5/5 | oui |
| firefox | `defer-blocking` | 5/5 | 14 [9, 25] | - | 5/5 | oui |
| firefox | `async-blocking/neuf` | 0/5 | 22 [14, 25] | - | 0/5 | oui |
| firefox | `en-ligne` | 0/5 | 11 [7, 20] | - | 5/5 | oui |
| firefox | `en-ligne/neuf` | 0/5 | 8 [6, 15] | - | 0/5 | oui |
| firefox | `reserve` | 0/5 | 20 [10, 24] | - | 5/5 | oui |
| firefox | `reserve/neuf` | 0/5 | 20 [8, 31] | - | 0/5 | oui |
| firefox | `module-await-fetch` | 5/5 | 19 [9, 27] | - | 5/5 | oui |
| firefox | `module-import-json` | 5/5 | 22 [11, 24] | - | 5/5 | oui |
| firefox | `corps-tardif/querySelector` | 0/5 | 613 [608, 620] | - | 0/5 | oui |
| firefox | `corps-tardif/element` | 0/5 | 611 [606, 619] | - | 5/5 | oui |
| webkit | `temoin-vide` | 0/5 | 18 [10, 38] | - | 0/5 | oui |
| webkit | `async` | 5/5 | 13 [6, 17] | - | 5/5 | oui |
| webkit | `async-blocking` | 0/5 | 310 [307, 312] | - | 5/5 | oui |
| webkit | `defer-blocking` | 0/5 | 309 [308, 311] | - | 5/5 | oui |
| webkit | `async-blocking/neuf` | 0/5 | 310 [308, 311] | - | 0/5 | oui |
| webkit | `en-ligne` | 0/5 | 15 [11, 20] | - | 5/5 | oui |
| webkit | `en-ligne/neuf` | 0/5 | 12 [6, 17] | - | 0/5 | oui |
| webkit | `reserve` | 0/5 | 12 [6, 13] | - | 5/5 | oui |
| webkit | `reserve/neuf` | 0/5 | 13 [12, 18] | - | 0/5 | oui |
| webkit | `module-await-fetch` | 5/5 | 311 [305, 313] | - | 5/5 | oui |
| webkit | `module-import-json` | 0/5 | 818 [812, 824] | - | 5/5 | oui |
| webkit | `corps-tardif/querySelector` | 0/5 | 614 [608, 618] | - | 5/5 | oui |
| webkit | `corps-tardif/element` | 0/5 | 611 [605, 614] | - | 5/5 | oui |

## Entrées piégées dans localStorage, extrait `publie/en-ligne.html`

| Entrée | Liens attendus | chrome | firefox | webkit |
|---|---|---|---|---|
| absente | 0 | 0 | 0 | 0 |
| JSON illisible | 0 | 0 | 0 | 0 |
| objet au lieu de liste | 0 | 0 | 0 | 0 |
| null | 0 | 0 | 0 | 0 |
| liste vide | 0 | 0 | 0 | 0 |
| élément null | 1 | 1 | 1 | 1 |
| javascript: | 0 | 0 | 0 | 0 |
| autre origine | 0 | 0 | 0 | 0 |
| titre non texte | 0 | 0 | 0 | 0 |
| balises dans le titre | 1 | 1 | 1 | 1 |
| six éléments | 4 | 4 | 4 | 4 |
| stockage bloqué (simulé) | 0 | 0 | 0 | 0 |

Poids des scripts en ligne publiés, balises comprises : 716 octets (`en-ligne.html`), 221 octets (`reserve.html`, script du head).

Verdict : tous les cas conformes aux attendus.
