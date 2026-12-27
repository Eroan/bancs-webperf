# Protocole : `Connection::isBot()` de PrestaShop 8.2.9, 9.2.2 et de la future 9.3 face aux mêmes agents

Écrit le 2026-12-28, avant la série. Suite du banc `prestashop-isbot` (9.2.1 seule).

## Question

PrestaShop n'enregistre ni connexion ni panier pour un client que `Connection::isBot()` classe comme robot. La 8.2.9 et
la 9.2.2 comparent l'agent à une liste de noms ; la branche `develop` (9.3.0, non publiée) la remplace par des signaux
généraux (pull request 43290, fusionnée le 2026-12-11). Pour les mêmes agents, que répond chaque version ? En
particulier : des téléphones de vrais clients (HTC Desire, Motorola dans une application), l'agent de PageSpeed Insights
publié par Google, les robots d'IA absents de la liste de la 9.2.

## Montage

- `vendor/recuperer.sh` récupère `classes/Connection.php` aux étiquettes `8.2.9` et `9.2.2` et au commit
  `b2385f7778864a776eea3e196f81de7f9150e474` de `develop`, et contrôle leurs empreintes. Fichiers non commités.
- `isbot.php` extrait le corps de `isBot()` de chaque fichier, tel quel, et l'appelle sur chaque ligne de `agents.tsv`,
  l'agent étant posé dans `$_SERVER['HTTP_USER_AGENT']` comme en production.
- `agents.tsv` : nom, agent, puis attendu pour 8.2.9, 9.2.2 et 9.3 (`r` robot, `v` visiteur), écrit avant la série
  d'après la lecture des trois expressions.
- `synthese.py` imprime `RESULTATS.md`.

## Surcharge

`surcharge/Connection.php` rend le panier aux téléphones et applications que les listes prennent pour des robots. Elle est
jouée sur la fonction des versions 8.2.9 et 9.2.2, avec trois cas de plus : WeChat, un robot qui se dit « motorola »
(attendu : robot), aucun agent (attendu : visiteur). Elle n'est pas installée dans une boutique.

## Témoins

- Positif : Googlebot classé robot par les trois versions.
- Négatif : un Chrome 159 ordinaire et un Safari d'iPhone classés visiteurs par les trois.

## Limites

- La fonction seule : ni panier ni connexion rejoués dans une boutique.
- Agents des téléphones et des applications : forme courante, modèle choisi pour contenir le mot testé ; leur part dans
  un trafic réel n'est pas mesurée. Les Chrome récents d'Android remplacent le modèle par « K » dans l'agent.
- La 9.3 n'est pas publiée au jour de la série : son code peut encore changer.
