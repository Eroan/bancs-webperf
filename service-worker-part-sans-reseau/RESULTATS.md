# Résultats : part des ressources servies sans réseau par un Service Worker

Dix ressources par page, serveur à 200 ms, 5 passages par cas, série du 2026-12-23.

Témoins : conformes. Comptes identiques d'un passage à l'autre.

## chrome 159.0.8154.113

| Stratégie | Requêtes reçues par le serveur | Interceptées (`workerStart` non nul) | Servies depuis le cache, dit le worker | `transferSize` nul | `caches.match` | `workerFinalSourceType` | `responseStart − workerStart`, médiane des passages |
|---|---|---|---|---|---|---|---|
| cache d'abord | 0 | 10 | 10 | 10 | 10 | non exposé | 1 ms |
| réseau d'abord, copie gardée en cache | 10 | 10 | 0 | 10 | 10 | non exposé | 203 ms |
| cache puis revalidation | 10 | 10 | 10 | 10 | 10 | non exposé | 1 ms |
| réseau seul | 10 | 10 | 0 | 10 | 0 | non exposé | 203 ms |
| relais simple | 10 | 10 | 0 | 10 | 0 | non exposé | 203 ms |
| mixte : cinq en cache, cinq au réseau | 5 | 10 | 5 | 10 | 5 | non exposé | 203 ms |

## webkit 27.2

| Stratégie | Requêtes reçues par le serveur | Interceptées (`workerStart` non nul) | Servies depuis le cache, dit le worker | `transferSize` nul | `caches.match` | `workerFinalSourceType` | `responseStart − workerStart`, médiane des passages |
|---|---|---|---|---|---|---|---|
| cache d'abord | 0 | 10 | 10 | 0 | 10 | non exposé | -4 ms |
| réseau d'abord, copie gardée en cache | 10 | 10 | 0 | 0 | 10 | non exposé | 205 ms |
| cache puis revalidation | 10 | 10 | 10 | 0 | 10 | non exposé | -4 ms |
| réseau seul | 10 | 10 | 0 | 0 | 0 | non exposé | 204 ms |
| relais simple | 10 | 10 | 0 | 0 | 0 | non exposé | 204 ms |
| mixte : cinq en cache, cinq au réseau | 5 | 10 | 5 | 0 | 5 | non exposé | 203 ms |
