# Protocole : `content-visibility: auto` sur une page longue

## Questions

1. Combien de travail la propriété épargne-t-elle au chargement et au clic, sur 1 500 puis 6 000 éléments environ ?
2. Que coûte-t-elle au défilement : images longues, décalages, ancre qui manque sa cible, avec et sans hauteur réservée ?

## Montage

- Page faite de blocs de cinq cartes (texte de longueur variable, ombres, angles arrondis), posée ou non en `content-visibility: auto`. Hauteur réservée : 700 px pour tous les blocs, estimation volontairement approximative.
- Chrome sans fenêtre, mobile émulé, processeur ralenti quatre fois, page servie en local, contexte neuf, ordre tiré au sort. Relevés : durées de style, de mise en page et de travail du fil principal, dix ouvertures de menu, dix changements de la taille du texte de tous les blocs, un clic sur une ancre placée aux quatre cinquièmes de la page, puis défilement jusqu'en bas.

## Attendus écrits avant la série

Chargement : travail divisé par trois ou plus à 240 blocs. Clic : plus court, car le menu déplace toute la page. Le pilote a démenti ce point (16 ms partout) : le changement de taille du texte, qui remet chaque bloc en forme, a été ajouté avant la série. Sans hauteur réservée : page très courte au départ, ancre et défilement perturbés.

## Limites

Blocs sans image ni script. Défilement par script, plus rapide qu'un doigt. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; bash run.sh 7 && python3 synthese.py`
