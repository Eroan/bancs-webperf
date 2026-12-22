# Protocole : poids des bibliothèques d'interface courantes

## Question

Que pèse, sur le réseau, chaque bibliothèque qu'une page charge pour une liste déroulante, une visionneuse d'images, une animation Lottie ou une animation au défilement ?

## Méthode

- Version figée dans `releve.py`, archive prise au registre npm par `npm pack` ; le fichier de WooCommerce vient du dépôt de WordPress.org.
- Seuls les fichiers qu'une page charge sont pesés (script et feuille minifiés quand l'éditeur les livre) : octets, puis gzip de niveau 9.
- Ko de 1 000 octets. Aucun fichier tiers n'est gardé dans le dépôt.

## Limites

Brotli réduit davantage. Le poids ne dit rien du temps d'exécution. jQuery n'est pas compté dans les bibliothèques qui l'exigent : il a sa propre ligne.
