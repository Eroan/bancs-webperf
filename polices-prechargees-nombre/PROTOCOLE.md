# Protocole : combien de polices précharger, et où écrire le préchargement

## Questions

1. Que devient le premier affichage (FCP) et le LCP quand on précharge 0, 1, 2, 3 ou 5 polices ?
2. Écrire `<link rel="preload">` avant ou après la feuille de style change-t-il le résultat ?

## Montage

- Page générée : HTML, une feuille de style bloquante, un script `defer`, cinq fichiers de police (même contenu, cinq adresses, cinq graisses) tous utilisés par la page, les deux premiers dans le premier écran, `font-display: swap`. Avec ou sans grande image `fetchpriority="high"`.
- nginx en HTTP/2, réseau simulé par `tc netem` côté serveur : 1,6 Mbit/s et 150 ms, 9 Mbit/s et 60 ms.
- Chrome installé, sans fenêtre, écran de 390 × 844, contexte neuf à chaque passage (cache vide, connexion à ouvrir), ordre tiré au sort.
- Un serveur et un navigateur par réseau et par type de page : la durée est faite du réseau simulé.
- Police (woff2) et image ne sont pas publiées : `POLICE=… IMAGE=…` au lancement. Lien `node_modules` vers une installation de Playwright, posé avant.

- `place-wordpress.sh` : position de la balise dans le `<head>` de trois thèmes, écrite par le filtre du cœur ou par `wp_head` en priorité 9.

## Attendus écrits avant la série complète, après un passage pilote

Avant la feuille : chaque police ajoutée retarde la feuille, donc le premier affichage. Après la feuille : premier affichage presque inchangé, image retardée.
Témoins : protocole, cinq polices demandées une seule fois, élément du LCP.

## Limites

Serveur nginx seul : un CDN qui ordonne les réponses selon la priorité demandée peut donner un autre partage. Le LCP d'une page de texte est celui du texte en police de repli. Un seul navigateur.

## Rejouer

`POLICE=<fichier.woff2> IMAGE=<image.jpg> bash run.sh 7 && python3 synthese.py`
