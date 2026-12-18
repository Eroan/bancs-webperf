# Résultats du banc d2-preconnect

## serie-A-lancement-immediat-N10-2026-12-18T19-42.json

darwin 27.2.0 arm64, Node v26.13.0, attente après lancement 0 ms, ressource demandée 1500 ms après `load`, charge au départ ['inactivité médiane 85.3 %'] / loadavg [5.8, 5.2, 5.2], à la fin [8.8, 11.1, 8.5]

Versions lancées : cft156 = Chrome/156.0.8078.4, chrome159 = Chrome/159.0.8154.108, hs159 = HeadlessChrome/159.0.8154.59

### Témoin de l'instrument (sans indice, deux requêtes successives : la seconde reprend la connexion)

| navigateur | origine | ressource | n | seconde requête à connectStart -1 |
|---|---|---|---|---|
| hs159 | locale | script | 2 | 2 |
| hs159 | locale | police | 2 | 2 |
| hs159 | distante | script | 2 | 2 |
| hs159 | distante | police | 2 | 2 |
| cft156 | locale | script | 2 | 2 |
| cft156 | locale | police | 2 | 2 |
| cft156 | distante | script | 2 | 2 |
| cft156 | distante | police | 2 | 2 |
| chrome159 | locale | script | 2 | 2 |
| chrome159 | locale | police | 2 | 2 |
| chrome159 | distante | script | 2 | 2 |
| chrome159 | distante | police | 2 | 2 |

### Cas

| navigateur | origine | preconnect | ressource | n | requête sur connexion déjà ouverte (connectStart -1) | local : connexion ouverte plus de 500 ms avant la requête | local : fermée avant la requête |
|---|---|---|---|---|---|---|---|
| hs159 | locale | aucun | script | 10 | 0 | 0 | 0 |
| hs159 | locale | sans crossorigin | script | 10 | 0 | 0 | 0 |
| hs159 | locale | avec crossorigin | police | 10 | 0 | 0 | 0 |
| hs159 | locale | aucun | police | 10 | 0 | 0 | 0 |
| hs159 | locale | avec crossorigin | script | 3 | 0 | 0 | 0 |
| hs159 | locale | sans crossorigin | police | 3 | 0 | 0 | 0 |
| hs159 | distante | aucun | script | 10 | 0 | — | — |
| hs159 | distante | sans crossorigin | script | 10 | 0 | — | — |
| hs159 | distante | avec crossorigin | police | 10 | 0 | — | — |
| hs159 | distante | aucun | police | 10 | 0 | — | — |
| hs159 | distante | avec crossorigin | script | 3 | 0 | — | — |
| hs159 | distante | sans crossorigin | police | 3 | 0 | — | — |
| cft156 | locale | aucun | script | 10 | 0 | 0 | 0 |
| cft156 | locale | sans crossorigin | script | 10 | 10 | 10 | 0 |
| cft156 | locale | avec crossorigin | police | 10 | 10 | 10 | 0 |
| cft156 | locale | aucun | police | 10 | 0 | 0 | 0 |
| cft156 | locale | avec crossorigin | script | 3 | 0 | 3 | 0 |
| cft156 | locale | sans crossorigin | police | 3 | 0 | 3 | 0 |
| cft156 | distante | aucun | script | 10 | 0 | — | — |
| cft156 | distante | sans crossorigin | script | 10 | 10 | — | — |
| cft156 | distante | avec crossorigin | police | 10 | 10 | — | — |
| cft156 | distante | aucun | police | 10 | 0 | — | — |
| cft156 | distante | avec crossorigin | script | 3 | 0 | — | — |
| cft156 | distante | sans crossorigin | police | 3 | 0 | — | — |
| chrome159 | locale | aucun | script | 10 | 0 | 0 | 0 |
| chrome159 | locale | sans crossorigin | script | 10 | 1 | 10 | 9 |
| chrome159 | locale | avec crossorigin | police | 10 | 0 | 10 | 10 |
| chrome159 | locale | aucun | police | 10 | 0 | 0 | 0 |
| chrome159 | locale | avec crossorigin | script | 3 | 0 | 3 | 3 |
| chrome159 | locale | sans crossorigin | police | 3 | 0 | 3 | 3 |
| chrome159 | distante | aucun | script | 10 | 0 | — | — |
| chrome159 | distante | sans crossorigin | script | 10 | 0 | — | — |
| chrome159 | distante | avec crossorigin | police | 10 | 0 | — | — |
| chrome159 | distante | aucun | police | 10 | 0 | — | — |
| chrome159 | distante | avec crossorigin | script | 3 | 0 | — | — |
| chrome159 | distante | sans crossorigin | police | 3 | 0 | — | — |

## serie-B-attente-3s-N10-2026-12-18T19-57.json

darwin 27.2.0 arm64, Node v26.13.0, attente après lancement 3000 ms, ressource demandée 1500 ms après `load`, charge au départ ['inactivité médiane 85.0 %'] / loadavg [6.9, 9.6, 8.3], à la fin [3.0, 5.5, 6.8]

Versions lancées : chrome159 = Chrome/159.0.8154.108

### Témoin de l'instrument (sans indice, deux requêtes successives : la seconde reprend la connexion)

| navigateur | origine | ressource | n | seconde requête à connectStart -1 |
|---|---|---|---|---|
| chrome159 | locale | script | 1 | 1 |
| chrome159 | locale | police | 1 | 1 |
| chrome159 | distante | script | 1 | 1 |
| chrome159 | distante | police | 1 | 1 |

### Cas

| navigateur | origine | preconnect | ressource | n | requête sur connexion déjà ouverte (connectStart -1) | local : connexion ouverte plus de 500 ms avant la requête | local : fermée avant la requête |
|---|---|---|---|---|---|---|---|
| chrome159 | locale | aucun | script | 10 | 0 | 0 | 0 |
| chrome159 | locale | sans crossorigin | script | 10 | 10 | 10 | 0 |
| chrome159 | locale | avec crossorigin | police | 10 | 10 | 10 | 0 |
| chrome159 | locale | aucun | police | 10 | 0 | 0 | 0 |
| chrome159 | distante | aucun | script | 10 | 0 | — | — |
| chrome159 | distante | sans crossorigin | script | 10 | 10 | — | — |
| chrome159 | distante | avec crossorigin | police | 10 | 10 | — | — |
| chrome159 | distante | aucun | police | 10 | 0 | — | — |

Témoins conformes, passages complets.
