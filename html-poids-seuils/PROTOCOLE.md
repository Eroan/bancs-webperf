# Poids du HTML : à partir de quand retarde-t-il le premier écran ?

## Question

L'agence vise 30 Ko de HTML transféré et juge 100 Ko critique, sans référence publiée. Que coûtent 20, 50, 90 et 190 Ko de plus, selon qu'ils se trouvent dans le `head` (styles en ligne), en fin de page (balises) ou dans un état JSON en fin de page ?

## Montage

- Premier écran identique : titre, photo de 101 Ko en `fetchpriority="high"`, texte, feuille de 10 Ko. Ajout : styles en ligne dans le `head`, balises imbriquées à la manière d'un constructeur de pages, ou `<script type="application/json">`.
- Témoins : poids transféré par cas, photo principale en LCP.
- nginx 1.30.9 en HTTP/2, fichiers précompressés en gzip. Débit et latence posés par `tc netem` : 1,6 Mbit/s et 150 ms, 9 Mbit/s et 60 ms. Chrome sans fenêtre, mobile émulé de 390 px, contexte neuf à chaque visite, ordre tiré au sort. Avant chaque visite, le script attend une ligne libre (deux sondes HTTPS de suite sous 1,2 fois la durée au repos).

## Attendus écrits avant la série

Styles dans le `head` : premier affichage retardé du temps de transfert du surplus (50 Ko : environ 250 ms à 1,6 Mbit/s). Surplus en fin de page : premier affichage inchangé, LCP retardé en partie, la photo partageant la ligne avec la fin du HTML. JSON : comme les balises, avec moins de travail pour le navigateur.

## Limites

Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ. Processeur d'un ordinateur, sans bridage : le coût d'analyse sur un téléphone est plus élevé. Un seul serveur, sans CDN.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=<photo.jpg> bash run.sh 9 && python3 synthese.py`
