# Résultats : bloc coûteux dont le cache expire sous vingt visiteurs

Série du 2026-12-23, WordPress 7.2, PHP 8.4.28 (FPM, vingt processus, deux cœurs), transients en base. Bloc de 400 ms de processeur gardé 3 s ; vingt visiteurs pendant 12 s, 100 ms entre deux pages.

Témoins : conformes.

| Écriture | Calculs en 12 s | Pages servies | Médiane (ms) | 95e centile (ms) | Plus longue (ms) | Âge maximal de la valeur (s) |
|---|---|---|---|---|---|---|
| témoin : page sans le bloc | 0 | 2 031 | 12 | 21 | 121 | sans objet |
| `get_transient()`, sinon calcul | 41 | 1 387 | 11 | 74 | 4 098 | 3,8 |
| un seul calcule, les autres attendent | 4 | 1 775 | 14 | 21 | 436 | 3,5 |
| un seul calcule après sa réponse, les autres reçoivent l'ancienne valeur | 3 | 2 023 | 13 | 19 | 30 | 3,9 |
| le même principe par la fonction `awp_valeur_tenue()` (verrou `GET_LOCK()`) | 5 | 2 029 | 9 | 19 | 59 | 3,0 |
| une tâche planifiée calcule toutes les 3 s, les pages lisent | 4 | 2 035 | 10 | 19 | 26 | 3,4 |

## Aucune valeur en base, vingt visiteurs en même temps

`awp_valeur_tenue()` : 1 calcul, attente la plus longue 410 ms.
