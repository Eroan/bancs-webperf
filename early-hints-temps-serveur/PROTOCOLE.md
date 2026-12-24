# Early Hints : combien gagne un 103 selon le temps de serveur, et que faut-il y annoncer

## Question

Un 103 fait partir la feuille de style, la police ou l'image pendant que le serveur prépare la page. Combien cela rapporte-t-il à 50, 300 et 1 000 ms de temps de serveur ? Faut-il y annoncer l'image principale et la police, ou la seule feuille ?

## Montage

- Une application Node répond après le délai voulu ; elle envoie son 103 tout de suite. nginx 1.30.9 le relaie (`early_hints`) et sert les fichiers, en HTTP/2 sur la même connexion.
- Page de 0,5 Ko, feuille bloquante de 20 Ko (gzip), police du titre de 27 Ko (`font-display: swap`), image principale de 108 Ko en `fetchpriority="high"`.
- Cinq cas : aucune annonce ; `Link` sur la réponse finale seulement ; 103 avec la feuille ; avec la feuille et l'image ; avec la feuille, la police et l'image.
- Débit et latence posés par `tc netem` sur l'interface du conteneur : 1,6 Mbit/s et 150 ms, 9 Mbit/s et 60 ms. Chrome sans fenêtre, mobile émulé (390 px, densité 2), contexte neuf, ordre tiré au sort.
- Témoins : HTTP/2, image en LCP, chaque fichier demandé une seule fois, origine `early-hints` des demandes.

## Attendus écrits avant la série

Gain voisin du temps de serveur, plafonné par la durée de la feuille. Le pilote a montré en plus que l'image annoncée peut retarder le HTML lui-même sur le réseau lent.

## Limites

HTML très court. Safari ignore `preload` en 103. Aucun CDN mesuré : Cloudflare envoie le 103 depuis son cache, plus tôt que l'origine. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=photo.jpg POLICE=police.woff2 bash run.sh 7 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
