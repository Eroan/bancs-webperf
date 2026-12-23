# Protocole : taille, profondeur et largeur du DOM face à une interaction

## Questions

1. À quel nombre d'éléments un clic devient-il lent, selon ce que le clic change ?
2. À nombre d'éléments égal, la profondeur ou le nombre d'enfants d'un même parent pèsent-ils ?

## Montage

- Une page avec six boutons et un bloc de contenu construit en JavaScript : nombre d'éléments, profondeur des feuilles et enfants par parent réglés séparément ; feuille de 1 200 règles à deux classes.
- Contenu rangé en grilles CSS, comme une liste de produits.
- Six gestes : clic sans effet, classe sur `<html>` qui ouvre un menu, ajout d'un paragraphe en haut de page, premier élément de la plus grande grille agrandi, classe sur `<body>` qui change toutes les couleurs, classe sur `<body>` qui change la taille du texte.
- Chrome sans fenêtre, mobile émulé (390 px, densité 2), processeur ralenti quatre fois après la construction ; chaque geste est joué trois fois par page.
- Mesures : durée Event Timing du `click`, temps de recalcul de style et de mise en page lus dans `Performance.getMetrics`. Forme de la page relevée sur la page, pas supposée.

## Attendus écrits avant la série

Coût proportionnel au nombre d'éléments pour le changement de thème et de taille de texte ; agrandissement dans une grille proportionnel au nombre d'enfants ; clic sans effet insensible ; profondeur et largeur : effet faible à nombre d'éléments égal.

## Limites

Contenu fait de textes courts, sans tableau, image ni script tiers. Le ralentissement du processeur ne touche que le fil principal. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; bash run.sh 5 && python3 synthese.py`
