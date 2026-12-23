# Protocole : où placer un script tiers indépendant ?

## Questions

1. Sur la première page d'une visite, puis sur la suivante, où le script sort du cache : `async` dans le `<head>`, avant ou après la feuille de style, `defer`, fin de `<body>`, après `load`, au repos : que coûte chaque place au premier affichage et à l'image principale ?
2. Quand la mesure d'audience part-elle, donc quels visiteurs pressés échappent au comptage ?

## Montage

- Page : feuille bloquante de 14 Ko, image principale de 107,7 Ko en `fetchpriority="high"`, script maison différé de 30 Ko, HTML de 25 Ko environ (transmis). Script tiers factice servi par une autre origine : 100 Ko transmis, 120 ms de travail à l'horloge (non ralenti), puis une requête d'envoi. Seconde page demandée dans le même contexte 300 ms après l'envoi de la première, avec une autre image principale. Deux variantes servent le script depuis le domaine du site.
- nginx 1.30.9 en HTTP/2, réseau bridé côté serveur par `tc netem` et partagé par les deux origines ; mobile émulé, processeur ralenti quatre fois, contexte neuf, ordre tiré au sort.

## Attendus écrits avant la série

`async` dans le `<head>` : LCP retardé sur le réseau lent (débit partagé) ; `low` et fin de `<body>` : moins ; après `load` : LCP intact, envoi le plus tardif. (Ajouté après un passage pilote : première page peu sensible à la place ; page suivante, `async` en cache exécuté avant le premier affichage, donc premier affichage retardé d'une part du travail du script.)

## Limites

Une seule balise, sans cascade d'autres scripts. nginx stable n'applique pas les priorités HTTP/2, et deux origines se partagent la bande passante sans priorité commune. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=photo.jpg bash run.sh 7 && python3 synthese.py`
