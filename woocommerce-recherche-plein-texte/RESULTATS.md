# Résultats : index plein texte de WooCommerce pour la recherche de commandes

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.0 ; PHP 8.4.29 ; MariaDB 11.4.14.

## Témoins

- 100 000 commandes au départ ; réponses en 200 : 288 sur 288 ; 12 mesures par case.
- Options après activation (index demandé, index des adresses, index des lignes) : yes yes yes.

## Recherche

| Recherche | Texte saisi | Sans index (ms) | min à max | Avec index (ms) | min à max | Commandes trouvées sans index | avec index |
|---|---|---|---|---|---|---|---|
| nom complet | `Durandc57Z7` | 261,2 | 248,6 à 309,1 | 52,3 | 51,5 à 72,1 | 8 | 8 |
| début du nom | `Durandc57` | 295,6 | 284,2 à 361,4 | 57,2 | 56,1 à 62,3 | 100 | 100 |
| fin du nom | `c57Z7` | 298,9 | 289,3 à 330,9 | 46,8 | 45,6 à 63,4 | 70 | 0 |
| prénom et nom | `Prenom89 Bernardc57Z89` | 252,6 | 245,1 à 292,5 | 59,0 | 56,4 à 80,5 | 1 | 500 |
| prénom et nom entre guillemets | `"Prenom89 Bernardc57Z89"` | 249,2 | 235,6 à 281,4 | 47,3 | 45,6 à 72,3 | 0 | 0 |
| adresse électronique | `client7.57@example.test` | 273,2 | 250,2 à 342,4 | 142,9 | 126,0 à 155,0 | 5 | 5 |
| adresse électronique, filtre dédié | `client7.57@example.test` | 54,8 | 50,3 à 95,9 | 51,4 | 49,5 à 56,9 | 5 | 5 |
| fin du téléphone | `055555` | 329,2 | 314,1 à 386,5 | 46,6 | 45,8 à 63,3 | 300 | 0 |
| produit | `Produit 7` | 163,2 | 152,9 à 176,8 | 670,2 | 656,1 à 740,9 | 9 200 | 100 014 à 100 025 |
| produit entre guillemets | `"Produit 7"` | 143,1 | 134,5 à 156,5 | 658,6 | 651,4 à 932,4 | 0 | 9 200 |
| nom, tous les champs | `Durandc57Z7` | 216,6 | 210,5 à 251,1 | 104,3 | 101,4 à 118,9 | 8 | 8 |

## Coût de l’index

- Création : 2 s, démarrage de WP-CLI compris.
- Place : fichiers des deux tables de 45,0 à 55,0 Mio ; fichiers propres à l’index : 13,2 Mio.
- Création d’une commande : 45,1 ms sans index (41,1 à 66,5), 44,0 ms avec (39,8 à 61,5).
