# Lecteurs vidéo intégrés : octets, requêtes et cookies avant toute lecture

## Question

Que transfère l'intégration standard de chaque hébergeur vidéo avant que le visiteur ne lance la lecture, et quels cookies pose-t-elle ?

## Montage

- Page locale (`http://localhost`) qui ne contient que l'iframe de l'hébergeur, 640 × 360, au code d'intégration par défaut (aucune lecture automatique).
- Vidéos de démonstration publiées par les hébergeurs eux-mêmes ou dans leur documentation ; identifiants dans `banc.mjs`.
- Google Chrome installé, piloté par Playwright, contexte neuf à chaque passage, écran 1280 × 800, trois passages par lecteur.
- Octets : corps compressés et en-têtes de chaque réponse (`request.sizes()` de Playwright), iframes d'une autre origine comprises, 8 secondes après `load`. Un premier compteur par CDP, muet sur les iframes d'une autre origine, a été retiré.
- « Flux » : octets des segments et listes de lecture vidéo (motif d'URL dans `banc.mjs`).
- Cookies : ceux que le navigateur détient en fin de passage, tous domaines (`context.cookies()`), noms seulement.

## Limites

Relevé d'un jour, d'un réseau et d'un pays. Le poids dépend de la vidéo (vignette) et du lecteur servi ce jour-là. Chrome sans blocage de cookies tiers. Rien n'est mesuré après le clic. `localStorage` non relevé.

Playwright est cherché dans le dossier courant, ou dans celui que désigne la variable `PW` (barre oblique finale comprise).
