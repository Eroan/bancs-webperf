# Protocole : WooCommerce à 100 000 commandes, HPOS contre stockage en articles

## Questions

1. De 1 000 à 100 000 commandes, que deviennent la liste d'administration, la recherche, l'espace client et la création d'une commande, dans chaque mode de stockage ?
2. Quelle place prennent les commandes dans la base ?

## Montage

- Deux bases distinctes sur le même serveur MariaDB 11.4 (mémoire tampon de 2 Go, tables sur disque), une par mode, synchronisation coupée : `hpos` et `posts`. Même générateur et même graine.
- 1 000 commandes créées par l'API de WooCommerce, puis recopiées 99 fois en SQL dans toutes leurs tables, noms et adresses propres à chaque copie.
- Pages demandées en HTTP à WordPress (Apache, PHP 8.4, OPcache) ; durée et nombre de requêtes SQL lus en fin de page ; première visite jetée, ordre des modes alterné. Aucun cache objet.
- Témoins : lignes comptées par table, tables de l'autre mode vides, commandes affichées sur chaque page.

## Attendus écrits avant la série

Liste et recherche : écart faible à 1 000 commandes, net à 100 000 en faveur de HPOS. Création : peu sensible au volume.

## Limites

Première série écartée : la recopie n'avait pas renommé l'index d'adresse `_billing_address_index` de `wc_orders_meta`, que lit la recherche HPOS ; les deux modes n'affichaient pas les mêmes commandes, ce que montre le témoin « Commandes affichées ». Série rejouée en entier. Recopie SQL : les tables d'analyse de WooCommerce (`wc_order_stats` et voisines) ne sont pas remplies. Base et site sur la même machine, sans autre trafic. Les 100 copies d'une commande partagent le même client.

## Rejouer

`bash run.sh 15 && python3 synthese.py` (environ 6 Go de disque libre)
