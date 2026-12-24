# Ce que coûtent flous, ombres et effets de verre pendant le défilement

Question : sur une même page, combien de travail par image chaque effet visuel courant ajoute-t-il pendant un défilement ?

Chrome stable sans fenêtre, écran de 390 × 844 à densité 3. Page de 60 cartes avec photo, sous un en-tête fixe ; un seul effet ajouté à la fois. Un script fait défiler la page de 27 px à chaque image, 240 fois : tous les cas peignent les mêmes images, ce que la trace `devtools.timeline.frame` vérifie. Relevé : temps de processeur de tous les processus de Chrome (`SystemInfo.getProcessInfo`), divisé par le nombre d'images peintes. Deux modes : réglages d'usine (carte graphique du poste), puis `--disable-gpu`, où le processeur peint chaque pixel : ce second mode donne le coût de peinture, que le premier laisse à la carte graphique sans le montrer. Ordre tiré au sort ; un témoin sans effet joué deux fois donne le bruit.

Attentes, écrites après un passage pilote et avant la série :

1. `backdrop-filter` est l'effet le plus cher, et son coût suit la surface floutée : un en-tête, puis des cartes entières.
2. Une ombre portée ne coûte presque rien au défilement : elle est peinte une fois, puis déplacée avec la carte.
3. Un halo en dégradé coûte moins qu'un halo en `filter: blur()`.

Lecture : le témoin joué deux fois s'écarte de 10 % sans carte graphique ; un écart plus petit ne se lit pas. L'attente 3 n'est donc tranchée que dans son sens, pas dans sa taille.

Instruments écartés au pilote : le défilement par geste synthétique (le nombre d'images peintes changeait d'un effet à l'autre), Chrome sur les seuls cœurs économes (macOS endort le navigateur : 30 s pour 1,6 s de processeur) et la cadence sans plafond (les images sont abandonnées, pas peintes).

Limites : le temps d'exécution de la carte graphique n'est pas mesuré ; poste rapide, donc aucune image perdue ici, alors qu'un téléphone d'entrée de gamme peut en perdre. Les écarts se lisent d'un effet à l'autre, pas comme une durée sur mobile. Chrome seul.
