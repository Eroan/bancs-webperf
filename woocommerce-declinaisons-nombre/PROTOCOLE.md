# Protocole : fiche produit WooCommerce de 10 à 300 déclinaisons

## Questions

WooCommerce écrit les données de toutes les déclinaisons dans la page jusqu'à 30, puis les demande au serveur (`woocommerce_ajax_variation_threshold`).

1. Que coûte chaque voie en poids de page, en temps serveur et en requêtes, à 10, 30, 100 et 300 déclinaisons, avec et sans Redis ?
2. Que coûte le choix d'une taille puis d'une couleur, dans le navigateur et au serveur ?
3. Le seuil de 30 est-il bien placé ?

## Montage

- WordPress et WooCommerce en conteneurs, thème Storefront, quatre produits taille × couleur, une image par couleur, un tiers des déclinaisons en promotion, stock géré.
- Chaque produit est servi des deux façons, le seuil étant imposé par un en-tête. Fiches et appels en ordre tiré au sort, deux tours d'échauffement jetés, une requête à la fois.
- Chrome sans fenêtre, mobile émulé, processeur ralenti quatre fois : travail du fil principal au chargement, durée synchrone de chaque choix, délai jusqu'à l'événement `found_variation`.

## Attendus écrits avant la série

Dans la page : poids et temps serveur proportionnels au nombre de déclinaisons, surtout sans Redis. Demandées au serveur : page constante, environ 100 ms par choix. Croisement attendu vers 30 à 100.

## Limites

Un seul client à la fois, base voisine et sans latence. Le délai d'un choix demandé au serveur ne contient pas d'aller-retour réseau : l'ajouter. Extensions d'échantillons de couleur non testées. Une page servie par un cache de pages ne paie plus le temps serveur, mais garde son poids. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; bash run.sh 15 && python3 synthese.py`
