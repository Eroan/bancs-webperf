# Protocole : bloc coûteux dont le cache expire sous plusieurs visiteurs

## Questions

1. Combien de fois un bloc gardé par `get_transient()` est-il recalculé quand il expire sous vingt visiteurs, et combien de temps attendent-ils ?
2. Que donnent un verrou avec attente, une valeur ancienne servie pendant qu'une seule requête recalcule, une tâche planifiée ?

## Montage

- WordPress en FPM (vingt processus, deux cœurs), nginx, MariaDB 11.4 en mémoire, transients en base (aucun cache objet persistant).
- Bloc : 400 ms de temps processeur (mesuré par `getrusage()`, donc plus long quand les processus se disputent les cœurs), gardé 3 s.
- Vingt clients en boucle fermée pendant 12 s, 100 ms entre deux pages, une demande à vide avant la série. Chaque réponse porte l'âge de la valeur servie ; chaque calcul s'inscrit dans un fichier.
- `awp_valeur_tenue()` : fichier `valeur-tenue.php`, publié tel quel. Démarrage à froid : la même fonction, aucune valeur en base, vingt clients pendant 2 s.

## Attendus écrits avant la série

Écriture simple : vingt calculs par expiration et plusieurs secondes d'attente. Les trois autres : un calcul par période de 3 s, soit quatre.
Témoins : page sans le bloc sans aucun calcul, réponses 200.

## Limites

Un seul bloc, une seule charge. La durée d'attente dépend du nombre de cœurs ; le nombre de calculs, du nombre de visiteurs présents à l'expiration.

## Rejouer

`bash run.sh && python3 synthese.py`
