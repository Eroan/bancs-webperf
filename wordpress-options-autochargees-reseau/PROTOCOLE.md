# Protocole : options autochargées lues en local ou par le réseau

## Question

WordPress lit toutes ses options autochargées au début de chaque page, en une requête SQL ou en une clé du cache objet (`alloptions`). Combien coûte cette lecture de 100 Ko à 10 Mo quand la base ou Redis est sur la même machine, puis sur une autre ?

## Montage

- MariaDB et Redis dans le même espace réseau ; le client PHP les joint par `127.0.0.1` (local), puis par le réseau Docker avec 0,5 ms et 1 Gbit/s posés par `tc netem` côté serveur (distant).
- Valeurs : tableaux sérialisés d'environ 1,5 Ko, comme ceux des extensions. Même jeu en base et en Redis.
- Mesuré : la requête de `wp_load_alloptions()` et la construction du tableau ; `GET` d'une clé qui contient tout le tableau, sérialiseur PHP puis igbinary. Sans WordPress autour, ordre tiré au sort.

## Attendus écrits avant la série

Local : quelques millisecondes à 10 Mo. Distant : la durée suit le débit, 8 ms par Mo à 1 Gbit/s, pour la base comme pour Redis.
Témoin : même nombre d'options rendu par les trois sources.

## Limites

Série jouée sur un poste de travail en service, processeur inactif à 70 % au moins avant le départ : les écarts de quelques pour cent ne sont pas à interpréter.
Connexion déjà ouverte : son ouverture n'est pas comptée. Aucune compression : voir `redis-serialisation-compression`. Débit d'un seul client : plusieurs pages simultanées se le partagent.

## Rejouer

`bash run.sh 40 && python3 synthese.py`

## Série rejouée le 24 décembre 2026

La première série passait par des paquets de 65 535 octets, MTU d'usine des conteneurs de Docker Desktop : le démarrage lent de TCP n'y était pas reproduit. `run.sh` ramène le MTU à 1 500 ; les résultats de ce dossier viennent de la série rejouée. La première reste lisible au commit `ecf8bb2e01c257b92963b3897e0113d72ec14190`.
