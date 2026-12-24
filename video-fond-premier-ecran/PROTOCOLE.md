# Vidéo de fond au premier écran : ce qu'elle retarde, et comment la poser

## Question

Une vidéo de fond automatique remplace l'image du premier écran. Que devient le LCP, avec ou sans `poster`, `poster` préchargé, ou vidéo ajoutée après `load` ? Retarde-t-elle le reste de la page ?

## Montage

- Vidéo de 10 s, 1 280 × 720, H.264 à 1,6 Mbit/s (environ 1,9 Mo), tirée d'une photo par `video.sh` ; `poster` = sa première image (47 Ko). Page : feuille de 14 Ko, script différé de 60 Ko, trois images de contenu.
- Sept cas : image fixe ; vidéo automatique avec `poster` ; la même, `poster` préchargé ; sans `poster` ; image puis vidéo ajoutée après `load` ; la même révélée en fondu ; balise `<video>` avec `poster` préchargé dont le fichier n'est donné qu'après `load`.
- nginx 1.30.9 en HTTP/2, `tc netem` : 1,6 Mbit/s et 150 ms, 9 Mbit/s et 60 ms. Chrome sans fenêtre, mobile émulé (390 px, densité 2), contexte neuf, ordre tiré au sort. Quatre secondes de lecture observées.
- Avant chaque visite, une sonde attend que la ligne soit libre. Une première série a été jetée : la vidéo de la visite précédente restait dans la file de `netem` et retardait la page suivante de plusieurs secondes sur le réseau lent.
- Témoins : vidéo réellement lue, élément et surface retenus par le LCP, priorités.

## Attendus écrits avant la série

Avec `poster`, LCP proche de l'image fixe ; sans, LCP à la première image de la vidéo ; contenu suivant retardé quand la vidéo part pendant le chargement. Le pilote a montré qu'une vidéo ajoutée après `load` devient l'élément LCP : les deux derniers cas ont été ajoutés avant la série.

## Limites

Une seule vidéo, de même débit que le réseau lent. Décodage matériel du poste, donc coût processeur d'un téléphone non mesuré. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; GRANDE=photo.jpg bash run.sh 6 && python3 synthese.py` (`ffmpeg` sur le poste)

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.

Ce que le rejeu change : donner le fichier vidéo après `load` ne fait plus commencer la lecture plus tôt.
