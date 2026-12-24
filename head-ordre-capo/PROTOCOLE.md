# Ordre des balises du `head` : combien vaut la méthode CAPO ?

## Question

L'agence juge le taux d'inversions à améliorer au-delà de 5 % et critique au-delà de 15 %, sans référence publiée. Le taux annonce-t-il un retard mesurable ?

## Montage

- Trente-deux balises : codage, viewport, titre, photo préchargée en priorité haute, un script `async`, un script en ligne, un script synchrone de 12 Ko, trois feuilles de 8 Ko, une police préchargée, trois scripts `defer` de 25 Ko, dix-huit balises froides.
- Huit ordres : CAPO ; CAPO avec la photo préchargée après les feuilles ; le même avec le script `async` aussi après les feuilles ; exactement l'inverse ; ordre courant d'un CMS (métadonnées, titre, styles, scripts, préchargements) ; CAPO avec les feuilles avant le script synchrone ; CAPO avec 30 Ko de JSON-LD à la fin, puis le même bloc tout en haut.
- `genere.py` calcule le taux d'inversions avec les poids de capo.js.
- Témoins : mêmes requêtes dans tous les cas, scripts tous exécutés.
- Deux serveurs : nginx 1.30.9 en HTTP/2, qui envoie à peu près dans l'ordre des demandes ; Caddy 2.11.7 en HTTP/3, qui suit les priorités du navigateur (banc `priorites-serveurs-chrome`). Fichiers précompressés en gzip. Débit et latence posés par `tc netem` : 1,6 Mbit/s et 150 ms, 9 Mbit/s et 60 ms. Chrome sans fenêtre, mobile émulé de 390 px, contexte neuf à chaque visite, ordre tiré au sort. Avant chaque visite, le script attend une ligne libre (deux sondes HTTPS de suite sous 1,2 fois la durée au repos).

## Attendus écrits avant la série

L'ordre seul déplace peu de choses : le préchargeur lit tout le `head` d'un coup quand il tient dans les premiers paquets. Seul le bloc de 30 Ko placé en haut retarde nettement le premier affichage, alors que son taux d'inversions reste sous 5 %.

Le passage pilote (une visite par case, nginx seul) a démenti le premier point : CAPO y sortait derrière l'ordre du CMS, la photo préchargée passant avant les feuilles. Les deux variantes « après les feuilles » et le second serveur ont été ajoutés alors, avant la série, pour isoler cette cause : attendu, retard sur nginx seulement.

## Limites

Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ. Processeur d'un ordinateur, sans bridage : le coût d'analyse sur un téléphone est plus élevé. Un seul serveur, sans CDN.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=<photo.jpg> POLICE=<police.woff2> bash run.sh 9 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
