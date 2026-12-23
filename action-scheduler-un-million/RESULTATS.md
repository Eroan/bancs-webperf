# Résultats : une table d’Action Scheduler d’un million de lignes

Fichier produit par `synthese.py`. WordPress 7.2 ; WooCommerce 11.4.1 ; Action Scheduler 4.2.0 ; PHP 8.4.26 ; MariaDB 11.4.14.

## Témoins

- Pages en 200 : 240 sur 240 ; contenu attendu présent : 240. Passages par case : 20 pages, 20 gestes.
- Valeurs rendues par geste : as_next_scheduled_action, tâche absente : 0 ; as_has_scheduled_action, tâche présente : 1 ; as_next_scheduled_action, nom à un million de lignes terminées : 0 ; planifier une action : 1 ; réserver un lot de 25 : 10/11/12/13/14/15/16/17/18/19/20/21/22/23/24/25/5/6/7/8/9 ; compter les actions par état : 2.

## Volumes

| État | Actions | Lignes de journal | Taille des tables, approchée (Mo) |
|---|---|---|---|
| 1 000 terminées | 1 004 | 3 004 | 1 |
| 100 000 terminées | 100 006 | 300 027 | 100 |
| 1 million terminées | 1 000 006 | 3 000 048 | 1 033 |
| 1 million terminées, 100 000 en retard | 1 100 006 | 3 000 069 | 1 081 |

## Pages

| Page | 1 000 terminées | 100 000 terminées | 1 million terminées | 1 million terminées, 100 000 en retard | Requêtes sur ces tables |
|---|---|---|---|---|---|
| fiche produit : durée | 29 | 29 | 30 | 29 | 8 |
| fiche produit : SQL sur ces tables | 0,4 | 0,4 | 0,4 | 0,4 | |
| écran des actions planifiées : durée | 38 | 50 | 163 | 186 | 65 |
| écran des actions planifiées : SQL sur ces tables | 2,3 | 14,1 | 126,0 | 150,1 | |
| tableau de bord : durée | 41 | 40 | 42 | 40 | 10/9 |
| tableau de bord : SQL sur ces tables | 0,4 | 0,5 | 0,5 | 0,5 | |

## Gestes

| Geste | 1 000 terminées | 100 000 terminées | 1 million terminées | 1 million terminées, 100 000 en retard |
|---|---|---|---|---|
| as_next_scheduled_action, tâche absente | 0,25 | 0,31 | 0,44 | 0,55 |
| as_has_scheduled_action, tâche présente | 0,14 | 0,15 | 0,17 | 0,18 |
| as_next_scheduled_action, nom à un million de lignes terminées | 0,24 | 0,25 | 0,31 | 0,32 |
| planifier une action | 0,22 | 0,19 | 0,31 | 0,33 |
| réserver un lot de 25 | 0,53 | 0,54 | 0,66 | 95,13 |
| compter les actions par état | 0,25 | 6,92 | 71,59 | 80,75 |

Durées en millisecondes, médianes.
