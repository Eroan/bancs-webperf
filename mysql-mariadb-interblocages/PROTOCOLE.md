# Protocole : interblocages et attentes de verrou

## Questions

1. Combien de transactions échouent en erreur 1213 quand vingt clients décomptent des stocks dans l'ordre de leur panier, puis dans un ordre commun, puis avec une reprise ?
2. Que bloque une ligne en cours de modification, pour qui, et que reste-t-il d'une transaction après l'erreur 1205 ?

## Montage

- MySQL 8.4 et MariaDB 11.4, réglages d'usine, données en mémoire. Dix produits, vingt processus PHP, soixante commandes chacun, trois produits tirés au sort, 1 ms entre deux écritures.
- Reprise : `ROLLBACK`, attente aléatoire croissante, cinq reprises au plus.
- Attentes : deux connexions, la première garde une transaction ouverte, `innodb_lock_wait_timeout` à 2 s pour la seconde.

## Attendus écrits avant la série

Ordre commun : aucun interblocage. Erreur 1205 : seule la requête est annulée, la transaction reste ouverte.
Témoin : stock final égal à trois fois les commandes passées.

## Limites

Concurrence volontairement extrême (dix produits). Les taux d'échec ne se transposent pas ; l'effet de l'ordre, si.

## Rejouer

`bash run.sh && python3 synthese.py`
