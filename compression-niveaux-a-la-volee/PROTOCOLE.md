# Protocole : niveaux de compression à la volée

## Questions

1. Quelle taille et quel temps processeur, par niveau de gzip, Brotli et Zstandard, sur des fichiers web réels ?
2. À partir de quel niveau le gain de taille ne vaut-il plus le temps ajouté à chaque page ?

## Montage

- Quatre fichiers : la page boutique d'un WooCommerce (HTML, produite par `versions-php-woocommerce`), jQuery, l'éditeur de blocs et la feuille des blocs de WordPress 7.2.
- Bibliothèques zlib, Brotli et Zstandard de Node 24, un cœur, un seul bloc, médiane de 5 à 400 passages. Fenêtre Brotli de 512 Ko, celle du module nginx par défaut.

## Attendus écrits avant la série

Gain de taille faible au-delà de gzip 6 et de Brotli 5 ; niveaux 10 et 11 de Brotli réservés aux fichiers préparés d'avance.
Témoin : chaque fichier décompressé à l'identique.

## Limites

Un serveur compresse par morceaux et parfois avec une autre variante de zlib : l'ordre des niveaux se transpose, pas la milliseconde.

## Rejouer

`bash run.sh && python3 synthese.py`
