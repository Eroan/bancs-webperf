# Résultats : fiche produit de 10 à 300 déclinaisons

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.1 ; PHP 8.4.26 ; MariaDB 11.4.14 ; Redis 8.10.2 ; chrome 159.0.8154.113. Thème Storefront.

## Témoins

- 360 réponses, 0 fausse(s) (code 200, et nombre de déclinaisons attendu dans la page ou déclinaison trouvée) ; 56 parcours dans Chrome, déclinaison trouvée et bouton actif : 56.

## La page, médianes

| Déclinaisons | Leurs données | HTML (Ko) | HTML compressé (Ko) | Serveur sans Redis (ms) | avec Redis (ms) | Requêtes SQL sans Redis | avec Redis | Mémoire PHP (Mo) |
|---|---|---|---|---|---|---|---|---|
| 10 | dans la page | 139 | 21 | 37 | 37 | 92 | 12 | 11 |
| 10 | demandées au serveur | 108 | 19 | 33 | 32 | 92 | 12 | 11 |
| 30 | dans la page | 200 | 22 | 44 | 45 | 87 | 12 | 12 |
| 30 | demandées au serveur | 108 | 19 | 32 | 32 | 85 | 12 | 11 |
| 100 | dans la page | 415 | 26 | 72 | 77 | 87 | 12 | 15 |
| 100 | demandées au serveur | 108 | 19 | 33 | 32 | 85 | 12 | 11 |
| 300 | dans la page | 1031 | 46 | 157 | 171 | 94 | 12 | 22 |
| 300 | demandées au serveur | 109 | 19 | 35 | 32 | 92 | 12 | 11 |

## Le choix d’une déclinaison

| Déclinaisons | Leurs données | Travail du fil principal au chargement (ms) | dont scripts (ms) | Choix de la taille : blocage (ms) | Choix de la couleur : blocage (ms) | Déclinaison trouvée après (ms) | Réponse du serveur sans Redis (ms) | avec Redis (ms) | Poids de la réponse (Ko) |
|---|---|---|---|---|---|---|---|---|---|
| 10 | dans la page | 298 | 94 | 4,1 | 6,9 | 7 |  |  |  |
| 10 | demandées au serveur | 294 | 91 | 3,3 | 7,9 | 38 | 14 | 14 | 2,0 |
| 30 | dans la page | 306 | 96 | 5,0 | 7,3 | 7 |  |  |  |
| 30 | demandées au serveur | 294 | 90 | 2,9 | 7,9 | 39 | 14 | 14 | 2,0 |
| 100 | dans la page | 313 | 100 | 7,4 | 8,6 | 9 |  |  |  |
| 100 | demandées au serveur | 291 | 90 | 3,1 | 7,9 | 40 | 15 | 15 | 2,4 |
| 300 | dans la page | 362 | 120 | 14,0 | 9,0 | 9 |  |  |  |
| 300 | demandées au serveur | 295 | 90 | 3,3 | 8,1 | 39 | 16 | 16 | 2,0 |

Chrome : processeur ralenti quatre fois, serveur local avec Redis, sans latence de réseau ajoutée. Blocage : durée synchrone de l’événement `change`.
