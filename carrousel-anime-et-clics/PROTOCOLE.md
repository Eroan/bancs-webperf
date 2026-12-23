# Protocole : un carrousel qui bouge ralentit-il les clics ailleurs dans la page ?

## Questions

Selon la façon d'animer (CSS ou JavaScript, `transform` ou `left`, avec ou sans relecture des largeurs), quelle part du fil principal un carrousel occupe-t-il, et de combien allonge-t-il la réponse à un clic ?

## Montage

- Page de 1 400 textes en grilles, carrousel de cinq photos en mouvement continu (cas d'une transition en cours), bouton de menu : 4 ms de travail puis ouverture d'un bloc, 20 clics par page à intervalle irrégulier.
- Chrome sans fenêtre, mobile émulé, processeur ralenti 4 puis 10 fois ; page neuve par variante, ordre tiré au sort. Deux références : pas de carrousel, carrousel immobile.

## Attendus écrits avant la série

`transform` en CSS : occupation nulle. JavaScript : occupation continue, clic allongé d'une image au plus ; avec relecture des largeurs, davantage.

## Limites

Mouvement continu : un carrousel réel ne bouge que pendant ses transitions, l'effet se limite à ces moments. Sans écran, Chrome ne montre pas le coût de composition. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=photo.jpg bash run.sh 5 && python3 synthese.py`
