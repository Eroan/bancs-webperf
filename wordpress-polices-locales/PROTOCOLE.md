# Protocole : Google Fonts servies par le site sous WordPress

Essai fonctionnel du 2026-12-22, sans mesure de temps. Protocole rédigé après les essais, d'après les scripts exécutés.

## Questions

1. Que pose la bibliothèque de polices de WordPress 7.2 (fichiers, règle `@font-face`, `font-display`, préchargement), sur un thème de blocs et sur un thème classique ?
2. Que retirent et que copient OMGF 6.5.2 et Local Google Fonts 0.25.0, avec leurs réglages d'origine, puis avec `auto_load` pour la seconde ?
3. Combien pèsent les fichiers de la bibliothèque face à ceux de l'API CSS2 de Google ?
4. Où le filtre `wp_preload_resources` écrit-il sa balise ?

## Montage

- `monte.sh` : WordPress 7.2 (PHP 8.4, Apache) et MariaDB 11.4 dans Docker, port local 18473 ; `demonte.sh` retire tout.
- `essai-natif.sh <collection.json>` et `natif.py` : Inter 400 et 700 téléversées par l'API REST (`font-families`, `font-faces`), puis activées dans les styles globaux de Twenty Twenty-Five et de Twenty Twenty-One. Collection : `https://s.w.org/images/fonts/wp-7.2/collections/google-fonts-with-preview.json`.
- `essai-extensions.sh` : une feuille CSS2 (Inter 400 et 700) et une feuille CSS v1 (Poppins 400 et 600) en file d'attente ; un `@import` (Lora) dans un `<style>` et un `preconnect` écrits à la main dans `wp_head`.
- `poids.py` : tailles lues dans `content-length`, agent utilisateur de Chrome.
- `synthese.py` écrit `RESULTATS.md` à partir de `brut/`.

## Témoin

Sans extension, toutes les adresses Google posées par le banc sont dans le HTML.

## Limites

L'interface d'administration n'a pas été pilotée : les appels REST sont écrits d'après elle. Une seule page. Poids du jour : Google change de version ses fichiers.
