# `sizes` faux : poids et LCP d'une grille de photos

## Question

`srcset` est là, mais `sizes` manque ou annonce la largeur de l'écran alors que la photo occupe une colonne. Combien d'octets et de millisecondes ? `sizes="auto"`, que WordPress ajoute aux images en chargement différé, rattrape-t-il l'erreur ?

## Montage

- Douze photos en six largeurs (300 à 2 048 px, JPEG qualité 75), deux colonnes sous 768 px, quatre au-delà dans 1 200 px. Les quatre premières sans `loading`, la première en `fetchpriority="high"`, les huit suivantes en `loading="lazy"`.
- Quatre cas : `sizes` juste ; absent ; valeur par défaut de WordPress pour une image de 2 048 px ; la même avec `auto` sur les images différées.
- Mobile de 390 px, densité 3, à 1,6 Mbit/s et 150 ms ; ordinateur de 1 440 px, densité 1, à 9 Mbit/s et 60 ms (`tc netem`). nginx 1.30.9 en HTTP/2. Chrome sans fenêtre, contexte neuf, ordre tiré au sort ; défilement jusqu'en bas après le relevé du LCP.
- Témoins : fichier choisi par le navigateur pour chaque image, douze demandes.

## Attendus écrits avant la série

`sizes` absent équivaut à `100vw`. `auto` corrige les images différées et laisse les premières fausses.

## Limites

Une seule photo, recopiée douze fois sous des noms différents ; elle n'est pas publiée. Pas d'AVIF ni de WebP. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; GRANDE=photo.jpg bash run.sh 7 && python3 synthese.py` (photo de 2 560 px de large, macOS pour `sips`)

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
