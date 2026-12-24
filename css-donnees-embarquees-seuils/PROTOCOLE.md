# Icônes et police en base64 dans la feuille : quel seuil ?

## Question

L'agence tolère 2 Ko par donnée embarquée et 10 Ko au total, et juge 50 Ko critique, sans référence publiée. À quel poids la donnée embarquée coûte-t-elle plus qu'un fichier séparé ?

## Montage

- Feuille de 15 Ko, titre et texte. Icônes du premier écran : une de 2 Ko, cinq de 2 Ko, cinq de 10 Ko, cinq de 20 Ko, en `url(data:…)` ou en fichiers. Images PNG incompressibles.
- Police variable de 24 Ko : dans la feuille, en fichier, en fichier préchargé.
- Deux instants : premier affichage, et tout affiché (dernière icône ou police reçue).
- Témoins : nombre d'icônes demandées par cas, police chargée.
- nginx 1.30.9 en HTTP/2, fichiers précompressés en gzip. Débit et latence posés par `tc netem` : 1,6 Mbit/s et 150 ms, 9 Mbit/s et 60 ms. Chrome sans fenêtre, mobile émulé de 390 px, contexte neuf à chaque visite, ordre tiré au sort. Avant chaque visite, le script attend une ligne libre (deux sondes HTTPS de suite sous 1,2 fois la durée au repos).

## Attendus écrits avant la série

Embarquer retarde le premier affichage du temps de transfert et avance l'affichage complet d'un aller-retour. Croisement : quand le transfert dépasse un aller-retour, soit environ 30 Ko à 1,6 Mbit/s et 65 Ko à 9 Mbit/s. La police préchargée fait jeu égal avec la police embarquée sans retarder le texte.

## Limites

Première visite seulement : la perte de cache à chaque modification de la feuille n'est pas mesurée. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ. Processeur d'un ordinateur, sans bridage : le coût d'analyse sur un téléphone est plus élevé. Un seul serveur, sans CDN.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; POLICE=<police.woff2> bash run.sh 9 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit, et une perte emportait un paquet énorme. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `294b1c652882310e29f8ffd929ccad7b95d5ebac`.
