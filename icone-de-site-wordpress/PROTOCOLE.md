# Icône de site WordPress : balises imprimées, /favicon.ico, ajout d'un SVG par filtre

## Question

Que publie WordPress 7.2 quand une icône de site est définie, que répond `/favicon.ico` sans fichier à la racine, et quelle icône Chrome demande-t-il quand le filtre `site_icon_meta_tags` ajoute un SVG ?

## Montage

`wordpress:7.2-php8.4-apache`, MariaDB 11.4, icône PNG de 512 × 512 synthétique importée puis rognée par les tailles du cœur (`WP_Site_Icon`), extension obligatoire `mu.php` (le texte publié dans le wiki), Google Chrome installé piloté par Playwright, contexte neuf par état. Lancer `bash run.sh`.

## Limites

Un passage par état, comportement fonctionnel, aucune durée. Chrome seulement : ni Safari ni Firefox.

Playwright est cherché dans le dossier courant, ou dans celui que désigne la variable `PW` (barre oblique finale comprise).
