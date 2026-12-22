# Résultats : cache de page nginx pour WordPress

Passage du 22 décembre 2026, nginx 1.26.3 et PHP-FPM 8.4 (Debian 13), sortie brute dans `brut/sortie.txt`. Toutes les
lignes sont conformes à l'attendu, sauf l'en-tête du `POST` (voir plus bas).

## Ce qui est mis en cache

| Demande | `X-Cache` | PHP exécuté |
|---|---|---|
| page, premier puis second passage | MISS, HIT | au premier seulement |
| `?utm_source=a&gclid=b` | HIT, entrée de la page nue | non |
| `?couleur=bleu&utm_source=a` | BYPASS | oui |
| cookie `wordpress_logged_in_…` ou panier WooCommerce | BYPASS | oui |
| cookie sans rapport (`_ga`) | HIT | non |
| `POST` | aucun en-tête (valeur vide ; attendu : BYPASS) | oui |
| `/wp-login.php`, `/panier/` | BYPASS | oui |
| réponse avec `Set-Cookie`, avec `Cache-Control: … private`, ou 404 | MISS aux deux passages | oui, à chaque fois |

## `HEAD` puis `GET`

| Clé | `HEAD` | `GET` suivant |
|---|---|---|
| avec `$request_method` | MISS | MISS, page complète |
| sans `$request_method` | MISS | **HIT, corps vide** |

## Verrou, purge, panne

- 5 requêtes simultanées sur une page de 0,5 s absente du cache : une seule exécution de PHP, servie aux 5.
- Purge d'une page : fichier `4/dd/35733442cc2e27a2337f50474e21edd4` pour la clé `httpGET127.0.0.1/page/` ; MISS après
  suppression. Purge complète par `find … -type f -delete` : MISS.
- Entrée périmée : PHP répond 500, la page est servie (STALE, code 200) ; PHP en marche, STALE puis HIT rafraîchi ; PHP
  arrêté, STALE. Une page jamais vue, PHP arrêté : 502.
