# Résultats : service worker contre cache HTTP, page suivante

Fichier produit par `synthese.py`. chrome 159.0.8154.113, firefox 159.0, webkit 27.2 nginx version: nginx/1.30.9.

## 1,6 Mbit/s et 150 ms

Témoins : 144 visites, médianes de 9 par case ; page contrôlée par son service worker sur 126 sur 126.

| Seconde page | État du service worker | Premier octet (ms) | FCP (ms) | Écart de FCP | LCP (ms) | Écart de LCP | min à max du LCP | Démarrage lu dans la page (ms) | Feuille obtenue en (ms) | Statiques demandés au serveur |
|---|---|---|---|---|---|---|---|---|---|---|
| sans service worker, statiques en `immutable` |  | 337 | 364 | +0 | 364 | +0 | 356 à 376 |  | 0 | 0 |
| service worker sans gestionnaire `fetch` | actif | 337 | 364 | +0 | 364 | +0 | 264 à 380 |  | 1 | 0 |
| service worker sans gestionnaire `fetch` | arrêté | 341 | 368 | +4 | 368 | +4 | 360 à 404 |  | 1 | 0 |
| relais de toutes les requêtes | actif | 341 | 364 | +0 | 372 | +8 | 272 à 384 | 0 | 3 | 0 |
| relais de toutes les requêtes | arrêté | 342 | 368 | +4 | 368 | +4 | 356 à 392 | 4 | 3 | 0 |
| statiques depuis le cache, navigation non interceptée | actif | 339 | 368 | +4 | 368 | +4 | 260 à 376 | 0 | 1 | 0 |
| statiques depuis le cache, navigation non interceptée | arrêté | 340 | 360 | -4 | 372 | +8 | 364 à 376 |  | 3 | 0 |
| HTML réseau d’abord, statiques depuis le cache | actif | 338 | 368 | +4 | 368 | +4 | 260 à 376 | 0 | 1 | 0 |
| HTML réseau d’abord, statiques depuis le cache | arrêté | 342 | 364 | +0 | 364 | +0 | 360 à 376 | 3 | 1 | 0 |
| le même, avec `navigationPreload` | actif | 338 | 368 | +4 | 368 | +4 | 260 à 372 | 0 | 1 | 0 |
| le même, avec `navigationPreload` | arrêté | 339 | 364 | +0 | 364 | +0 | 360 à 372 | 3 | 1 | 0 |
| HTML et statiques depuis le cache | actif | 2 | 28 | -336 | 28 | -336 | 20 à 32 | 0 | 1 | 0 |
| HTML et statiques depuis le cache | arrêté | 6 | 32 | -332 | 32 | -332 | 24 à 40 | 4 | 1 | 0 |
| sans service worker, statiques en `no-cache` |  | 339 | 520 | +156 | 528 | +164 | 516 à 552 |  | 157 | 4 |
| statiques en `no-cache` servis par le service worker | actif | 335 | 364 | +0 | 364 | +0 | 268 à 372 | 0 | 1 | 0 |
| statiques en `no-cache` servis par le service worker | arrêté | 339 | 364 | +0 | 372 | +8 | 364 à 392 |  | 3 | 0 |

## 9 Mbit/s et 60 ms

Témoins : 144 visites, médianes de 9 par case ; page contrôlée par son service worker sur 126 sur 126.

| Seconde page | État du service worker | Premier octet (ms) | FCP (ms) | Écart de FCP | LCP (ms) | Écart de LCP | min à max du LCP | Démarrage lu dans la page (ms) | Feuille obtenue en (ms) | Statiques demandés au serveur |
|---|---|---|---|---|---|---|---|---|---|---|
| sans service worker, statiques en `immutable` |  | 132 | 164 | +0 | 164 | +0 | 152 à 176 |  | 0 | 0 |
| service worker sans gestionnaire `fetch` | actif | 131 | 156 | -8 | 156 | -8 | 152 à 168 |  | 1 | 0 |
| service worker sans gestionnaire `fetch` | arrêté | 132 | 156 | -8 | 156 | -8 | 152 à 164 |  | 1 | 0 |
| relais de toutes les requêtes | actif | 133 | 156 | -8 | 156 | -8 | 152 à 176 | 0 | 3 | 0 |
| relais de toutes les requêtes | arrêté | 135 | 156 | -8 | 164 | +0 | 152 à 172 | 3 | 2 | 0 |
| statiques depuis le cache, navigation non interceptée | actif | 132 | 160 | -4 | 160 | -4 | 148 à 164 | 0 | 1 | 0 |
| statiques depuis le cache, navigation non interceptée | arrêté | 133 | 152 | -12 | 160 | -4 | 148 à 168 |  | 2 | 0 |
| HTML réseau d’abord, statiques depuis le cache | actif | 133 | 160 | -4 | 160 | -4 | 144 à 160 | 0 | 1 | 0 |
| HTML réseau d’abord, statiques depuis le cache | arrêté | 134 | 164 | +0 | 164 | +0 | 156 à 188 | 3 | 1 | 0 |
| le même, avec `navigationPreload` | actif | 132 | 156 | -8 | 156 | -8 | 156 à 164 | 0 | 1 | 0 |
| le même, avec `navigationPreload` | arrêté | 135 | 160 | -4 | 160 | -4 | 152 à 168 | 3 | 1 | 0 |
| HTML et statiques depuis le cache | actif | 2 | 24 | -140 | 24 | -140 | 20 à 32 | 0 | 1 | 0 |
| HTML et statiques depuis le cache | arrêté | 5 | 32 | -132 | 32 | -132 | 24 à 36 | 3 | 1 | 0 |
| sans service worker, statiques en `no-cache` |  | 134 | 220 | +56 | 232 | +68 | 216 à 240 |  | 67 | 4 |
| statiques en `no-cache` servis par le service worker | actif | 132 | 160 | -4 | 160 | -4 | 148 à 172 | 0 | 1 | 0 |
| statiques en `no-cache` servis par le service worker | arrêté | 132 | 156 | -8 | 168 | +4 | 152 à 184 |  | 3 | 0 |

## Trois moteurs, service worker actif, HTTP/1.1 sur `localhost`

### 1,6 Mbit/s et 150 ms

| Seconde page | Chrome : premier affichage (ms) | Chrome : photo chargée (ms) | Chrome : statiques demandés | Firefox : premier affichage (ms) | Firefox : photo chargée (ms) | Firefox : statiques demandés | WebKit : premier affichage (ms) | WebKit : photo chargée (ms) | WebKit : statiques demandés | WebKit, navigation privée : premier affichage (ms) | WebKit, navigation privée : photo chargée (ms) | WebKit, navigation privée : statiques demandés |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sans service worker, statiques en `immutable` | 204 (+0) | 176 (+0) | 0 | 197 (+0) | 188 (+0) | 0 | 180 (+0) | 179 (+0) | 0 | 183 (+0) | 181 (+0) | 0 |
| relais de toutes les requêtes | 208 (+4) | 177 (+1) | 0 | 193 (-4) | 199 (+11) | 0 | 189 (+9) | 188 (+9) | 0 | 658 (+475) | 1 714 (+1533) | 4 |
| statiques depuis le cache, navigation non interceptée | 204 (+0) | 181 (+5) | 0 | 194 (-3) | 192 (+4) | 0 | 193 (+13) | 189 (+10) | 0 | 196 (+13) | 191 (+10) | 0 |
| HTML et statiques depuis le cache | 32 (-172) | 11 (-165) | 0 | 40 (-157) | 19 (-169) | 0 | 30 (-150) | 15 (-164) | 0 | 30 (-153) | 15 (-166) | 0 |

### 9 Mbit/s et 60 ms

| Seconde page | Chrome : premier affichage (ms) | Chrome : photo chargée (ms) | Chrome : statiques demandés | Firefox : premier affichage (ms) | Firefox : photo chargée (ms) | Firefox : statiques demandés | WebKit : premier affichage (ms) | WebKit : photo chargée (ms) | WebKit : statiques demandés | WebKit, navigation privée : premier affichage (ms) | WebKit, navigation privée : photo chargée (ms) | WebKit, navigation privée : statiques demandés |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sans service worker, statiques en `immutable` | 92 (+0) | 73 (+0) | 0 | 83 (+0) | 74 (+0) | 0 | 81 (+0) | 75 (+0) | 0 | 83 (+0) | 77 (+0) | 0 |
| relais de toutes les requêtes | 96 (+4) | 79 (+6) | 0 | 94 (+11) | 97 (+23) | 0 | 87 (+6) | 79 (+4) | 0 | 228 (+145) | 416 (+339) | 4 |
| statiques depuis le cache, navigation non interceptée | 96 (+4) | 78 (+5) | 0 | 86 (+3) | 74 (+0) | 0 | 82 (+1) | 75 (+0) | 0 | 84 (+1) | 77 (+0) | 0 |
| HTML et statiques depuis le cache | 28 (-64) | 10 (-63) | 0 | 40 (-43) | 18 (-56) | 0 | 30 (-51) | 14 (-61) | 0 | 28 (-55) | 15 (-62) | 0 |

Médianes de 7 visites. Entre parenthèses : écart avec la page sans service worker du même moteur. Profil persistant neuf à chaque visite, sauf « navigation privée » (contexte ordinaire de Playwright).
