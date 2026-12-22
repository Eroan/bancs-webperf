# Résultats : index des clés existantes d'un espace Workers KV

Série `serie-2026-12-22-20-13.json` du 2026-12-22, 3 passages, workerd 1.20261217.1, Miniflare 5.20261217.1, Node v26.13.0. Charge du poste : 4.8 au départ, 3.8 à la fin.

Témoins : conformes.

| Cas | Relevé |
|---|---|
| 1 000 clés absentes, sans index | 1 000 lectures, toutes vides |
| 1 000 clés absentes, avec index | 1 lecture d'index et 11 lectures de clés (10 faux positifs, 1 avant la fin du premier chargement) |
| 1 000 clés présentes, avec index | 1 000 valeurs justes |
| Clé ajoutée, index non réécrit | rendue absente ; rendue juste après réécriture de l'index et rechargement |
| Clé supprimée, encore dans l'index | 1 lecture, `null` |
| Index supprimé (retour arrière), clé qu'il ignorait | absente avant, rendue juste au rechargement suivant |
| Index absent, tronqué, d'un autre format ou plus vieux que `ageMax` | 50 valeurs justes sur 50, 0 erreur dans chaque cas |
| Index trop ancien sans limite d'âge (témoin) | 0 valeur juste sur 50 |
| 50 requêtes simultanées, isolat neuf | 1 lecture d'index, 0 erreur, 50 valeurs justes |
| Même cas, promesse de chargement partagée entre requêtes | 1 lecture d'index, 0 erreur |
| Empreinte volontairement fautive | construction refusée par la garde |

## Taille, sur 158 000 clés synthétiques

| Forme | Octets | Faux positifs mesurés | Clés existantes retrouvées |
|---|---|---|---|
| Filtre de Bloom, 1 % demandé | 189 325 | 0,998 % | 158 000 |
| Filtre de Bloom, 0,1 % demandé | 283 978 | 0,111 % | 158 000 |
| Liste en JSON | 7 228 731 | 0 | 158 000 |

Décodage sous Node (ordre de grandeur) : filtre moins de 0,1 ms, liste JSON rangée dans un `Set` 15 ms. Mémoire du `Set` : 15 Mo.

## Coût de l'index (calcul, tarif public de 0,50 USD par million de lectures)

Un isolat actif en continu qui recharge l'index chaque minute fait 43 200 lectures par mois de 30 jours, soit 0,0216 USD. L'index est rentable dès qu'un isolat évite plus d'une lecture vide par période de rechargement.
