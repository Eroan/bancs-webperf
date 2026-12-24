# `@import` : combien il retarde le premier affichage

## Question

Les mêmes règles, livrées par `<link>` ou par `@import`, à un ou deux niveaux, depuis le site ou depuis une autre origine : quel écart au premier affichage ? Précharger les feuilles importées suffit-il ?

## Montage

- 24 Ko de CSS (gzip) en trois tiers. Sept cas : une feuille ; trois `<link>` ; une feuille qui en importe deux ; une chaîne de trois ; la même chaîne préchargée ; un `<link>` vers une autre origine ; un `@import` vers une autre origine.
- nginx 1.30.9 en HTTP/2. L'autre origine est un second serveur, connexion et TLS à ouvrir, même réseau.
- Débit et latence posés par `tc netem` : 1,6 Mbit/s et 150 ms, 9 Mbit/s et 60 ms. Chrome sans fenêtre, mobile émulé, contexte neuf, ordre tiré au sort.
- Témoins : nombre de feuilles reçues par cas, poids total identique.

## Attendus écrits avant la série

Un aller-retour perdu par niveau d'import, trois de plus vers une autre origine. Préchargement : retour au niveau des `<link>`.

## Limites

L'autre origine répond aussi vite que le site. Le relais de ports de Docker Desktop termine la connexion TCP avant Chrome : l'ouverture d'une connexion y coûte moins que sur un vrai réseau. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; bash run.sh 9 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
