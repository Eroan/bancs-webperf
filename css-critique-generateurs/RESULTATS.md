# Résultats : CSS critique d'une page Bootstrap, trois générateurs

Série du 2026-12-22 : critical 9.1.0, beasties 0.5.7, bootstrap 5.3.9, playwright 1.65.0, chromium 159.0.8154.113.

Témoins : conformes.

Écart : élément du premier écran (800 px de haut) dont la position ou la taille diffère de plus d'un pixel du rendu avec la feuille entière.

| Générateur | CSS (octets) | gzip -9 | écarts à 375 px | écarts à 768 px | écarts à 1280 px | écarts à 1440 px | Règles du bas de page gardées |
|---|---|---|---|---|---|---|---|
| critical, moteur statique | 39104 | 7313 | 0 | 0 | 0 | 0 | `.table`, `.accordion`, `.pagination`, `.form-select` |
| critical, moteur de rendu (375 et 1440 px) | 19315 | 4643 | 17 | 10 | 42 | 30 | `.table` |
| Beasties | 30387 | 6068 | 0 | 0 | 0 | 0 | `.table`, `.accordion`, `.pagination`, `.form-select` |
| témoin : feuille entière | 232360 | 30895 | 0 | 0 | 0 | 0 | `.table`, `.accordion`, `.pagination`, `.form-select` |
| témoin négatif : règles .container retirées du moteur de rendu | 19291 | 4647 | 21 | 14 | 52 | 40 | `.table` |

Exemples d'éléments en écart :

- critical, moteur de rendu (375 et 1440 px) : `375 px SECTION.container py-5` ; `375 px DIV.alert alert-danger d-none` ; `375 px DIV.row align-items-center g-5`
- témoin négatif : règles .container retirées du moteur de rendu : `375 px DIV.container` ; `375 px A.navbar-brand` ; `375 px BUTTON.navbar-toggler`
