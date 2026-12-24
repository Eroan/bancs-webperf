# Résultats : `preconnect` devant un script du même tiers, WebKit

Médianes de 7 visites par cas. nginx version: nginx/1.30.9 webkit 27.2

## Script synchrone juste après l’indice

| Tiers | Réponse du tiers | Premier affichage sans indice (ms) | Avec `preconnect` (ms) | Écart (ms) | Avec `preconnect crossorigin` (ms) | Écart (ms) |
|---|---|---|---|---|---|---|
| HTTP/1.1 en clair | immédiate | 734 | 884 | +150 | 794 | +60 |
| HTTP/1.1 en clair | après 600 ms | 1 372 | 1 358 | -14 | 1 368 | -4 |
| HTTP/1.1 sur TLS | immédiate | 1 062 | 1 539 | +477 | 1 554 | +492 |
| HTTP/1.1 sur TLS | après 600 ms | 1 635 | 2 174 | +539 | 2 168 | +533 |
| HTTP/2 sur TLS | immédiate | 1 055 | 1 081 | +26 | 1 073 | +18 |
| HTTP/2 sur TLS | après 600 ms | 1 626 | 1 635 | +9 | 1 630 | +4 |

## Script demandé 2,5 s après l’indice

| Tiers | Durée de la requête sans indice (ms) | Avec `preconnect` (ms) | Écart (ms) |
|---|---|---|---|
| HTTP/1.1 en clair | 325 | 161 | -164 |
| HTTP/1.1 sur TLS | 495 | 163 | -332 |
| HTTP/2 sur TLS | 498 | 160 | -338 |
