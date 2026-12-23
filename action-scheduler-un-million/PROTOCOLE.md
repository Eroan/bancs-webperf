# Action Scheduler : ce que coûte une table d'un million d'actions

## Question

Une table d'actions terminées qui atteint un million de lignes ralentit-elle le site, l'administration, ou seulement l'exécution des tâches ? Et 100 000 actions en retard ?

## Montage

- WooCommerce 11.4.1 et son Action Scheduler, MariaDB 11.4 sur disque, 512 Mo de mémoire tampon, WP-Cron et lanceur coupés, sans cache objet.
- Quatre états successifs : 1 000, 100 000 puis 1 000 000 d'actions terminées, trois lignes de journal chacune, puis 100 000 actions en attente et en retard de plus. Lignes insérées en SQL (`remplir.php`).
- Pages par HTTP : fiche produit, écran des actions planifiées, tableau de bord. Gestes par l'API : chercher une tâche, en planifier une, réserver un lot de 25, compter par état.
- Témoins : volumes comptés par `COUNT(*)`, pages en 200 avec leur contenu, valeur rendue par chaque geste.

## Attendus écrits avant la série

Recherche d'une tâche ralentie avec le volume, réservation d'un lot aussi ; fiche produit peu touchée.

## Limites

Aucune requête simultanée. Une seule action par lot de noms. La purge n'est pas mesurée ici. Série jouée sur un poste de travail en service.

## Rejouer

`bash run.sh 20 && python3 synthese.py` (archives de `woocommerce-page-produit-galerie-et-stripe/vendor/`)
