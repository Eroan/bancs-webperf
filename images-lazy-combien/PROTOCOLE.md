# Combien d’images sans `loading="lazy"` ?

## Question

Sur une page de catégorie, que coûte un `lazy` sur la photo principale, que coûtent vingt-quatre vignettes chargées d'office, et que voit le visiteur qui défile aussitôt ? Le chargement différé en JavaScript fait-il aussi bien que l'attribut ?

## Montage

- Une feuille de style externe de 15 Ko, une photo principale de 101 Ko, vingt-quatre vignettes sur deux colonnes. Sept cas : tout direct ; tout direct, photo principale en `fetchpriority="high"` ; tout en `lazy` ; photo principale directe et vignettes en `lazy` ; quatre premières vignettes directes en plus ; vignettes en `data-src` et script différé de 6 Ko (marge de 300 px) ; tout en `data-src`.
- Trois premiers passages : page laissée au repos, octets reçus sans défiler. Passages suivants : dès la photo principale arrivée, défilement régulier d'un écran toutes les 600 ms : retard de chaque vignette entre son entrée à l'écran et son arrivée.
- Témoins : photo principale en LCP, vignettes toutes chargées à la fin, type de connexion estimé par Chrome.
- nginx 1.30.9 en HTTP/2, fichiers précompressés en gzip. Débit et latence posés par `tc netem` : 1,6 Mbit/s et 150 ms, 9 Mbit/s et 60 ms. Chrome sans fenêtre, mobile émulé de 390 px, contexte neuf à chaque visite, ordre tiré au sort. Avant chaque visite, le script attend une ligne libre (deux sondes HTTPS de suite sous 1,2 fois la durée au repos).

## Attendus écrits avant la série

Tout en `lazy` : LCP retardé, la photo attendant la mise en page. Tout direct : LCP retardé par le partage de la ligne sans `fetchpriority`, presque pas avec. Défilement : la marge de Chrome (1 250 px et plus) couvre presque tout, le script à 300 px laisse des cases vides.

Une première série attendait l'événement `load` avant de défiler, donc la fin de toutes les images dans les cas sans `lazy`, qui sortaient sans aucun retard. Elle a été jetée ; le défilement part désormais dès la photo principale arrivée dans tous les cas. Une deuxième série a été jetée aussi : l'image d'attente du chargement par script n'avait pas les proportions des photos, ce qui créait un décalage de mise en page propre au banc. L'heure d'arrivée des quatre vignettes visibles d'entrée a été ajoutée à cette occasion.

## Limites

La vitesse de défilement est fixe ; un geste réel est plus irrégulier. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ. Processeur d'un ordinateur, sans bridage : le coût d'analyse sur un téléphone est plus élevé. Un seul serveur, sans CDN.

## Rejouer

`ln -s <dossier d'un banc avec Playwright>/node_modules node_modules ; IMAGE=<photo.jpg> bash run.sh 12 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.

Ce que le rejeu change : un script à petite marge n'affiche plus les vignettes plus tôt que `loading="lazy"`, et charger d'emblée les vignettes visibles ne recule plus le LCP.
