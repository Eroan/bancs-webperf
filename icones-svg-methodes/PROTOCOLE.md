# Protocole : quarante icônes, six façons de les poser

## Questions

SVG en ligne, sprite dans la page, sprite en fichier, un fichier par icône (`<img>` ou masque CSS), police réduite : laquelle affiche les icônes le plus tôt, pèse le moins sur une visite de deux pages, et coûte le moins au rendu ? Le classement change-t-il quand chaque icône sert dix fois ?

## Montage

- Quarante icônes tirées à intervalle régulier de la police Phosphor (licence MIT), converties en tracés, donc mêmes dessins pour toutes les méthodes. Page : liste de 40 ou 400 lignes, une icône et quatre mots par ligne.
- nginx 1.30.9 en HTTP/2, fichiers compressés d'avance, icônes en cache un an, HTML en `no-cache` ; réseau bridé par `tc netem` ; mobile émulé, processeur ralenti quatre fois ; deux pages de suite dans le même contexte, ordre tiré au sort.

## Attendus écrits avant la série

Une fois chacune : en ligne et sprite dans la page à égalité, icônes présentes au premier affichage. Dix fois : en ligne plus lourd, compression comprise. Sprite en fichier : icônes en retard d'un aller-retour au moins à la première page, HTML plus léger ensuite.

## Limites

Icônes d'une seule couleur. « Page et icônes reçues » lit la fin de réception, pas la peinture. Un fichier SVG mal nettoyé pèse bien plus. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; ICONES=Phosphor.woff2 bash run.sh 7 && python3 synthese.py` (Python avec fontTools et brotli)
