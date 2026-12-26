# Résultats : surcharges verticales d'un repli calibré, reprises du bureau ou tirées de la police

Fichier produit par `synthese.py`. Série du 2026-12-26, Chrome 159.0.8154.113, 176 relevés, deux passages par cas ; cas dont la valeur varie d'un passage à l'autre : 0. Page de 15 blocs.

## Hauteur d'une ligne à 1 000 px de corps, `line-height: normal`

Poppins : 1500 px (105, 35 et 10 % de l'UPM, soit 150 %).

| Repli | `size-adjust` (%) | ascent / descent / line-gap (%) | Total effectif (%) | Hauteur (px) | Écart à Poppins (px) |
|---|---|---|---|---|---|
| bureau, size-adjust seul | 113 | aucune | sans objet | 1299 | -201 |
| bureau, fiche | 113 | 96 / 34,2 / 8,85 | 157,13 | 1571 | 71 |
| bureau, tirées de la police | 113 | 92,92 / 30,97 / 8,85 | 150 | 1500 | 0 |
| android, size-adjust seul | 112,54 | aucune | sans objet | 1319 | -181 |
| android, fiche | 112,54 | 97,24 / 35,78 / 8,89 | 159,71 | 1597 | 97 |
| android, reprises du bureau | 112,54 | 96,39 / 34,34 / 8,89 | 157,13 | 1571 | 71 |
| android, tirées de la police | 112,54 | 93,3 / 31,1 / 8,89 | 150 | 1500 | 0 |

## Déplacement à l'arrivée de la police, `line-height: normal`

| Repli | Largeurs sans changement de césure | Bloc le plus déplacé (px) | CLS | Largeurs avec changement de césure | Bloc le plus déplacé (px) |
|---|---|---|---|---|---|
| bureau, size-adjust seul | 4 sur 4 | 91 | 0,0274 à 0,0823 | aucune | aucune |
| bureau, fiche | 4 sur 4 | 8 | 0,0016 à 0,0047 | aucune | aucune |
| bureau, tirées de la police | 4 sur 4 | 0 | 0,0000 | aucune | aucune |
| android, size-adjust seul | 6 sur 8 | 125 à 143 | 0,1030 à 0,1111 | 344, 412 | 177 à 197 |
| android, fiche | 6 sur 8 | 41 à 47 | 0,0236 à 0,0259 | 344, 412 | 19 à 41 |
| android, reprises du bureau | 6 sur 8 | 10 à 12 | 0,0057 à 0,0069 | 344, 412 | 40 à 44 |
| android, tirées de la police | 6 sur 8 | 0 | 0,0000 | 344, 412 | 48 à 50 |

## Déplacement à l'arrivée de la police, `line-height: 1.5`

| Repli | Largeurs sans changement de césure | Bloc le plus déplacé (px) | CLS | Largeurs avec changement de césure | Bloc le plus déplacé (px) |
|---|---|---|---|---|---|
| bureau, size-adjust seul | 4 sur 4 | 0 | 0,0000 | aucune | aucune |
| bureau, fiche | 4 sur 4 | 0 | 0,0000 | aucune | aucune |
| bureau, tirées de la police | 4 sur 4 | 0 | 0,0000 | aucune | aucune |
| android, size-adjust seul | 6 sur 8 | 0 | 0,0000 | 344, 412 | 48 |
| android, fiche | 6 sur 8 | 0 | 0,0000 | 344, 412 | 48 |
| android, reprises du bureau | 6 sur 8 | 0 | 0,0000 | 344, 412 | 48 |
| android, tirées de la police | 6 sur 8 | 0 | 0,0000 | 344, 412 | 48 |
