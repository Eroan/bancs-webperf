# Protocole : l'index plein texte de WooCommerce pour la recherche de commandes

## Questions

1. À 100 000 commandes (HPOS), que gagne la recherche de l'administration avec l'option `woocommerce_hpos_fts_index_enabled` ?
2. Trouve-t-elle les mêmes commandes ? D'après le code, la recherche ordinaire compare un texte entier (`LIKE '%…%'`), la recherche plein texte des débuts de mots, sans exiger tous les mots.
3. Que coûtent l'index et chaque commande créée ensuite ?

## Montage

- Même générateur que le banc `woocommerce-commandes-100000` (1 000 commandes par l'API, recopiées 99 fois en SQL), HPOS seul, WooCommerce 11.4.0 ; noms et adresses électroniques identiques dans la table des adresses et dans l'index `_billing_address_index` ; un numéro de téléphone par commande d'origine.
- Onze recherches de l'écran des commandes, demandées en HTTP ; durée lue en fin de page, nombre de commandes lu dans la pagination ; première visite jetée ; état sans index, puis avec.

## Attendus écrits avant la série

Nom complet ou début de nom : bien plus rapide, mêmes résultats. Fin de nom, fin de téléphone : rien trouvé avec l'index. Prénom et nom : plus de résultats avec l'index, qui cherche l'un ou l'autre. (Ajouté après une première série : entre guillemets, le code fait de la saisie une phrase exacte ; mêmes résultats attendus que sans index.)

## Limites

Recopie SQL ; base et site sur la même machine, sans autre trafic, aucun cache objet. Chaque passage crée une commande de plus, d'où un compte qui avance dans les recherches qui ramènent tout. Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ.

## Rejouer

`bash run.sh 12 && python3 synthese.py` (environ 3 Go de disque libre)
