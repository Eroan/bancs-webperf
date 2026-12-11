# Résultats : jQuery 3 en `defer`, `ready` avant les scripts différés qui le suivent

Série `serie-p5.json` du 2026-12-11 : 5 passages, avance.js retardé de 1500 ms, jQuery 3.7.1, Playwright 1.65.0, navigateurs sans fenêtre. Moteurs : chrome 159.0.8154.58, firefox 159.0, webkit 27.2.

Fichier produit par `synthese.py` ; chaque nombre cité ailleurs vient de ce fichier.

## Témoins

- OK : avance.js servi 1500 ms ou plus après sa demande dans chaque chargement lent
- OK : une seule exécution de ready, aucune erreur de page, dans chaque chargement

## Verdicts par variante et par moteur

« DCL » : `DOMContentLoaded`. Compte des chargements par verdict sur la série ; attendu écrit avant la série (PROTOCOLE.md).

| Variante | Moteur | Verdicts | Attendu | Conforme |
|---|---|---|---|---|
| `defer-lent-correctif` | chrome | ready après avance.js et DCL : 5/5 | ready après avance.js et DCL | oui |
| `defer-lent-correctif` | firefox | ready après avance.js et DCL : 5/5 | ready après avance.js et DCL | oui |
| `defer-lent-correctif` | webkit | ready après avance.js et DCL : 5/5 | ready après avance.js et DCL | oui |
| `synchrone-lent` | chrome | ready après avance.js et DCL : 5/5 | ready après avance.js | oui |
| `synchrone-lent` | firefox | ready après avance.js et DCL : 5/5 | ready après avance.js | oui |
| `synchrone-lent` | webkit | ready après avance.js et DCL : 5/5 | ready après avance.js | oui |
| `synchrone-lent-correctif` | chrome | ready après avance.js et DCL : 5/5 | ready après avance.js | oui |
| `synchrone-lent-correctif` | firefox | ready après avance.js et DCL : 5/5 | ready après avance.js | oui |
| `synchrone-lent-correctif` | webkit | ready après avance.js et DCL : 5/5 | ready après avance.js | oui |
| `defer-rapide` | chrome | ready après avance.js et DCL : 5/5 | sans attendu | - |
| `defer-rapide` | firefox | ready après avance.js et DCL : 5/5 | sans attendu | - |
| `defer-rapide` | webkit | ready après avance.js et DCL : 5/5 | sans attendu | - |
| `defer-lent` | chrome | ready AVANT avance.js : 5/5 | ready AVANT avance.js | oui |
| `defer-lent` | firefox | ready AVANT avance.js : 5/5 | ready AVANT avance.js | oui |
| `defer-lent` | webkit | ready AVANT avance.js : 5/5 | ready AVANT avance.js | oui |

