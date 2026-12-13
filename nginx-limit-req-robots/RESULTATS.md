# Résultats : limitation de débit nginx pour les robots visés (map, limit_req, 429)

Réglages : `rate=10r/m`, `burst=5 nodelay`, `limit_req_status 429`, clé posée par `map` pour les seuls agents visés. Le conteneur est redémarré avant chaque scénario.

## nginx version: nginx/1.30.9 (image `nginx:1.30.9`), série du 2026-12-13

Module realip compilé dans l'image (`nginx -V`) : oui.

| Scénario | Réponses par statut | Instants des réponses 200 (s) |
|---|---|---|
| 30 requêtes de GPTBot en 10 s vers /panier/ | 200 : 7 ; 429 : 23 | 0,0, 0,3, 0,7, 1,0, 1,3, 1,7, 6,3 |
| 30 requêtes d'un navigateur en 10 s vers /panier/ | 200 : 30 | 30 réponses, de 0,0 à 9,7 |
| 30 requêtes de meta-externalagent (minuscules) en 10 s vers /panier/ | 200 : 7 ; 429 : 23 | 0,0, 0,3, 0,7, 1,0, 1,3, 1,7, 6,3 |
| 30 requêtes de GPTBot en 10 s vers /?wc-ajax=get_refreshed_fragments | 200 : 30 | 30 réponses, de 0,0 à 9,7 |
| 30 requêtes de GPTBot en 10 s vers / (page de contenu) | 200 : 30 | 30 réponses, de 0,0 à 9,7 |
| GPTBot, une requête toutes les 0,2 s pendant 61 s vers /panier/ | 200 : 16 ; 429 : 290 | 0,0, 0,2, 0,4, 0,6, 0,8, 1,0, 6,2, 12,2, 18,2, 24,2, 30,2, 36,2, 42,2, 48,4, 54,4, 60,4 |

Rafale continue : 15 requêtes passées dans les 60 premières secondes, 16 à 61 s ; la 16e passe à 60,4 s.

Témoins : conformes (navigateur jamais limité, robot visé limité).
