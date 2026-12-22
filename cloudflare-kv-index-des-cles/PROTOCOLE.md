# Protocole : index des clés existantes d'un espace Workers KV

Une lecture KV d'une clé absente est facturée comme une autre. Le module `index-des-cles.js` garde en mémoire de
l'isolat un filtre de Bloom des clés existantes et répond `null` sans lire KV quand la clé n'y est pas.

Questions, avec la réponse attendue écrite avant le passage :

1. Lectures évitées : 1 000 clés absentes. Témoin sans index : 1 000 lectures. Avec index : 1 lecture d'index, plus les
   lectures faites avant la fin du premier chargement et environ 1 % de faux positifs.
2. Aucune clé existante refusée : 1 000 clés présentes rendent leur valeur.
3. Clé ajoutée sans mise à jour de l'index : rendue absente (risque du procédé) ; rendue après réécriture de l'index et
   rechargement. Clé supprimée encore dans l'index : une lecture, `null`.
   Index supprimé (retour arrière) : une clé qu'il ignorait redevient visible au rechargement suivant.
4. Index absent, tronqué ou plus vieux que `ageMax` : lecture ordinaire, valeurs justes, aucune erreur.
5. 50 requêtes simultanées sur un isolat neuf : une lecture d'index, aucune erreur. Variante où toutes attendent la
   même promesse, rangée au niveau du module : comportement relevé, sans attendu.
6. Taille de l'index et taux de faux positifs mesuré sur 158 000 clés synthétiques, face à la liste en JSON ; durée de
   décodage et mémoire des deux formes.

## Montage

- `banc.mjs` : Miniflare (moteur workerd, KV simulé sur disque), une instance neuve par cas, donc un isolat neuf. Le
  Worker compte ses propres appels à `get`. `rafraichir` à 1 s pour ne pas attendre une minute.
- Clés synthétiques, aucune donnée réelle.
- Durées et mémoire (question 6) : Node, médiane de 15 décodages ; ordre de grandeur, pas une mesure de workerd.

## Limites

- Local, un seul isolat : ni le nombre d'isolats en production, ni leur durée de vie, ni la facturation.
- Le cache de KV par site (60 s par défaut) s'ajoute en production au délai de rechargement ; non reproduit ici.
