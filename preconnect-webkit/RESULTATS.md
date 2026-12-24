# Résultats : `preconnect` devant un script du même tiers, WebKit

Médianes de 9 visites par cas. nginx version: nginx/1.30.9 webkit 27.2

## Script synchrone juste après l’indice

| Tiers | Réponse du tiers | Premier affichage sans indice (ms) | Avec `preconnect` (ms) | Écart (ms) | Avec `preconnect crossorigin` (ms) | Écart (ms) |
|---|---|---|---|---|---|---|
| HTTP/1.1 en clair | immédiate | 669 | 909 | +240 | 911 | +242 |
| HTTP/1.1 en clair | après 600 ms | 1 283 | 1 345 | +62 | 1 350 | +67 |
| HTTP/1.1 sur TLS | immédiate | 1 293 | 1 614 | +321 | 1 630 | +337 |
| HTTP/1.1 sur TLS | après 600 ms | 1 868 | 2 216 | +348 | 2 227 | +359 |
| HTTP/2 sur TLS | immédiate | 1 291 | 1 300 | +9 | 1 286 | -5 |
| HTTP/2 sur TLS | après 600 ms | 1 866 | 1 856 | -10 | 1 873 | +7 |

## Script demandé 2,5 s après l’indice

| Tiers | Durée de la requête sans indice (ms) | Avec `preconnect` (ms) | Écart (ms) |
|---|---|---|---|
| HTTP/1.1 en clair | 318 | 161 | -157 |
| HTTP/1.1 sur TLS | 488 | 163 | -325 |
| HTTP/2 sur TLS | 499 | 161 | -338 |
