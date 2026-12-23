# Résultats : taille, profondeur et largeur du DOM face à une interaction

Fichier produit par `synthese.py`. chrome 159.0.8154.113, processeur ralenti quatre fois.

64 pages, 4 par case ; chaque valeur est la médiane des pages, chaque page donnant la médiane de trois gestes. « Clic » : durée Event Timing de l'événement `click` (pas de 8 ms, 0 sous 16 ms) ; « style » et « mise en page » : temps cumulés de Chrome sur le geste, en millisecondes.

## Nombre d'éléments (profondeur constante, grilles de 20)

| Page relevée : éléments, profondeur, enfants de la plus grande grille | vide : clic | style | mise en page | menu : clic | style | mise en page | ajout : clic | style | mise en page | carte : clic | style | mise en page | theme : clic | style | mise en page | police : clic | style | mise en page |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 412, 9, 20 | 16 | 0,0 | 0,0 | 16 | 0,1 | 0,0 | 16 | 0,0 | 0,1 | 16 | 0,0 | 0,1 | 16 | 1,1 | 0,0 | 16 | 1,1 | 2,3 |
| 812, 9, 20 | 16 | 0,0 | 0,0 | 16 | 0,1 | 0,0 | 16 | 0,0 | 0,1 | 16 | 0,0 | 0,1 | 16 | 2,3 | 0,0 | 16 | 2,1 | 4,0 |
| 1412, 9, 20 | 16 | 0,0 | 0,0 | 20 | 0,2 | 0,0 | 16 | 0,0 | 0,0 | 16 | 0,0 | 0,4 | 16 | 3,6 | 0,0 | 16 | 3,1 | 6,7 |
| 3012, 9, 20 | 16 | 0,1 | 0,0 | 16 | 0,6 | 0,0 | 16 | 0,0 | 0,1 | 16 | 0,1 | 0,3 | 16 | 6,9 | 0,0 | 32 | 6,9 | 13,4 |
| 6012, 9, 20 | 16 | 0,0 | 0,0 | 16 | 0,3 | 0,1 | 16 | 0,0 | 0,1 | 16 | 0,1 | 0,6 | 24 | 13,4 | 0,0 | 56 | 13,4 | 25,9 |
| 12012, 9, 20 | 16 | 0,0 | 0,0 | 24 | 0,7 | 0,0 | 16 | 0,0 | 0,0 | 16 | 0,1 | 0,8 | 40 | 26,9 | 0,0 | 96 | 25,7 | 46,6 |

## Profondeur (3 000 éléments)

| Page relevée : éléments, profondeur, enfants de la plus grande grille | vide : clic | style | mise en page | menu : clic | style | mise en page | ajout : clic | style | mise en page | carte : clic | style | mise en page | theme : clic | style | mise en page | police : clic | style | mise en page |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3012, 5, 20 | 16 | 0,0 | 0,0 | 20 | 0,5 | 0,1 | 20 | 0,0 | 0,1 | 16 | 0,1 | 0,3 | 16 | 7,2 | 0,0 | 32 | 6,7 | 14,6 |
| 3012, 9, 20 | 16 | 0,0 | 0,0 | 20 | 0,2 | 0,1 | 16 | 0,0 | 0,0 | 16 | 0,0 | 0,2 | 20 | 7,1 | 0,0 | 32 | 6,7 | 13,4 |
| 3018, 17, 20 | 16 | 0,0 | 0,0 | 20 | 0,3 | 0,0 | 16 | 0,0 | 0,1 | 16 | 0,0 | 0,1 | 20 | 6,5 | 0,0 | 24 | 7,0 | 11,6 |
| 3012, 33, 20 | 16 | 0,0 | 0,0 | 16 | 0,1 | 0,1 | 16 | 0,0 | 0,1 | 16 | 0,2 | 0,5 | 16 | 5,7 | 0,0 | 24 | 6,8 | 9,9 |
| 3026, 65, 20 | 16 | 0,0 | 0,0 | 16 | 0,1 | 0,0 | 16 | 0,0 | 0,1 | 16 | 0,0 | 0,3 | 16 | 5,4 | 0,0 | 24 | 7,8 | 8,8 |

## Enfants directs de la plus grande grille (3 000 éléments)

| Page relevée : éléments, profondeur, enfants de la plus grande grille | vide : clic | style | mise en page | menu : clic | style | mise en page | ajout : clic | style | mise en page | carte : clic | style | mise en page | theme : clic | style | mise en page | police : clic | style | mise en page |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3012, 9, 20 | 16 | 0,0 | 0,0 | 20 | 0,2 | 0,0 | 16 | 0,0 | 0,0 | 16 | 0,2 | 0,4 | 16 | 7,2 | 0,0 | 32 | 6,9 | 13,4 |
| 3012, 9, 60 | 16 | 0,0 | 0,0 | 24 | 0,3 | 0,1 | 20 | 0,0 | 0,1 | 16 | 0,0 | 0,3 | 16 | 7,2 | 0,0 | 32 | 6,8 | 14,0 |
| 3012, 9, 200 | 16 | 0,0 | 0,0 | 24 | 0,5 | 0,0 | 16 | 0,0 | 0,1 | 16 | 0,0 | 0,7 | 16 | 7,5 | 0,0 | 32 | 7,2 | 15,2 |
| 3012, 9, 600 | 16 | 0,0 | 0,0 | 20 | 0,1 | 0,1 | 16 | 0,0 | 0,0 | 16 | 0,1 | 1,0 | 16 | 7,7 | 0,0 | 32 | 6,6 | 15,8 |
| 3012, 9, 1400 | 16 | 0,0 | 0,0 | 24 | 0,5 | 0,1 | 16 | 0,0 | 0,3 | 16 | 0,0 | 2,3 | 16 | 7,6 | 0,0 | 32 | 6,7 | 17,4 |

## Total par geste (style et mise en page, ms)

| Série | Page : éléments, profondeur, enfants | vide | menu | ajout | carte | theme | police |
|---|---|---|---|---|---|---|---|
| nombre | 412, 9, 20 | 0,0 | 0,1 | 0,1 | 0,1 | 1,1 | 3,4 |
| nombre | 812, 9, 20 | 0,0 | 0,1 | 0,1 | 0,2 | 2,3 | 6,1 |
| nombre | 1412, 9, 20 | 0,0 | 0,2 | 0,1 | 0,5 | 3,6 | 9,9 |
| nombre | 3012, 9, 20 | 0,1 | 0,7 | 0,1 | 0,4 | 6,9 | 20,3 |
| nombre | 6012, 9, 20 | 0,0 | 0,4 | 0,1 | 0,6 | 13,4 | 39,3 |
| nombre | 12012, 9, 20 | 0,0 | 0,7 | 0,1 | 1,1 | 26,9 | 72,3 |
| profondeur | 3012, 5, 20 | 0,0 | 0,6 | 0,1 | 0,3 | 7,2 | 21,1 |
| profondeur | 3012, 9, 20 | 0,0 | 0,3 | 0,1 | 0,3 | 7,1 | 20,0 |
| profondeur | 3018, 17, 20 | 0,0 | 0,3 | 0,1 | 0,1 | 6,5 | 18,7 |
| profondeur | 3012, 33, 20 | 0,0 | 0,2 | 0,1 | 0,8 | 5,7 | 16,7 |
| profondeur | 3026, 65, 20 | 0,0 | 0,2 | 0,1 | 0,3 | 5,4 | 16,6 |
| enfants | 3012, 9, 20 | 0,0 | 0,2 | 0,1 | 0,7 | 7,2 | 20,3 |
| enfants | 3012, 9, 60 | 0,0 | 0,3 | 0,1 | 0,3 | 7,2 | 20,8 |
| enfants | 3012, 9, 200 | 0,0 | 0,5 | 0,2 | 0,7 | 7,5 | 22,4 |
| enfants | 3012, 9, 600 | 0,0 | 0,2 | 0,1 | 1,2 | 7,7 | 22,7 |
| enfants | 3012, 9, 1400 | 0,0 | 0,5 | 0,3 | 2,3 | 7,6 | 24,2 |

Gestes : `vide` : clic sans effet ; `menu` : classe sur `<html>`, un menu s'ouvre en haut de page ; `ajout` : un paragraphe ajouté en haut de page ; `carte` : le premier élément de la plus grande grille prend du remplissage ; `theme` : classe sur `<body>`, tout change de couleur ; `police` : classe sur `<body>`, la taille du texte change partout.
