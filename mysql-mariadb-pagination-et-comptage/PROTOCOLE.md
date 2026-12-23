# Protocole : pagination profonde et comptage

## Questions

1. Que coûtent dix lignes prises loin dans une liste triée, avec `OFFSET`, avec les identifiants d'abord, avec un repère (dernière ligne vue) ?
2. L'écriture en couple `(cree, id) < (?, ?)` vaut-elle l'écriture développée ?
3. Que coûte le nombre total, selon la façon de compter ?

## Montage

- MySQL 8.4 et MariaDB 11.4, un million d'articles d'environ 500 octets, 900 000 publiés, index `(statut, cree, id)` ; données et buffer pool en mémoire, journal binaire coupé.
- Chaque requête : un tour à vide, puis sept exécutions, médiane du temps vu par PHP. Serveurs mesurés l'un après l'autre.

## Attendus écrits avant la série

`OFFSET` proportionnel à la profondeur, repère constant. Le couple aussi rapide que l'écriture développée (démenti par la série).
Témoins : chaque écriture rend les mêmes dix lignes ; les deux serveurs comptent pareil.

## Limites

Tout est en mémoire : sur un serveur dont la table dépasse la mémoire, les écarts sont plus grands.

## Rejouer

`bash run.sh && bash plans.sh > brut/plans.txt && python3 synthese.py`
