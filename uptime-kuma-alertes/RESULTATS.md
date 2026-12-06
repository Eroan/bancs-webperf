# Résultats : pannes signalées par Uptime Kuma 2.5.13 (page tronquée, 500, battements)

Série `serie-2026-12-06T17-02`, image `louislam/uptime-kuma:2.5.13` (`sha256:d4cc60d8f4f2b103425ae4206ddbb2f2cc8f01b3280c7b9f9b4f1a5dc9eb279e`), 2 passages, conteneur neuf à chaque passage (charge au départ : inactivité médiane 94.2 %). Sondes M1 à M3 à 20 s, 1 nouvelle tentative à 20 s ; M4 Push à 30 s, 0 tentative. Protocole : `PROTOCOLE.md`.

## Témoins

- OK : quatre sondes créées, compte et notification en place
- OK : page demandée par M1, M2 et M3 dans chaque phase

## Verdicts

| Cas | Conforme |
|---|---|
| `ok` : aucune notification | 2/2 |
| `tronque` : M1 en panne, une notification | 2/2 |
| `tronque` : M2 et M3 muets | 2/2 |
| `tronque` : M4 « No heartbeat » 30 à 35 s après le dernier battement | 2/2 |
| `ok2` : retour de M1 et de M4, M2 et M3 muets | 2/2 |
| `status=down&msg=…` : M4 en panne en moins de 5 s, message repris | 2/2 |
| `erreur` (500) : M1, M2 et M3 en panne, une notification chacune | 2/2 |
| `ok3` : retour de M1, M2 et M3, une notification chacune | 2/2 |
| `ok3` : M4 de retour, puis « No heartbeat » 30 à 35 s après le dernier battement | 2/2 |

## Notifications reçues, passage-1

| Phase | Sonde | État | Délai depuis le début de la phase (s) | Depuis le dernier battement (s) | Message |
|---|---|---|---|---|---|
| tronque | M4 push | panne | 21 | 31 | [M4 push] [🔴 Down] No heartbeat in the time window |
| tronque | M1 mot-cle fin de document | panne | 39 |  | [M1 mot-cle fin de document] [🔴 Down] 200 - OK, but keyword is not in [Banc supervision    Banc supervision  x |
| ok2 | M4 push | retour | 0 | 100 | [M4 push] [✅ Up] OK |
| ok2 | M1 mot-cle fin de document | retour | 9 |  | [M1 mot-cle fin de document] [✅ Up] 200 - OK, keyword is found |
| push-down | M4 push | panne | 0 | 10 | [M4 push] [🔴 Down] sauvegarde en echec code 1 |
| erreur | M1 mot-cle fin de document | panne | 29 |  | [M1 mot-cle fin de document] [🔴 Down] Request failed with status code 500 |
| erreur | M2 code HTTP seul | panne | 29 |  | [M2 code HTTP seul] [🔴 Down] Request failed with status code 500 |
| erreur | M3 mot-cle en tete | panne | 29 |  | [M3 mot-cle en tete] [🔴 Down] Request failed with status code 500 |
| ok3 | M4 push | retour | 0 | 70 | [M4 push] [✅ Up] OK |
| ok3 | M2 code HTTP seul | retour | 9 |  | [M2 code HTTP seul] [✅ Up] 200 - OK |
| ok3 | M1 mot-cle fin de document | retour | 9 |  | [M1 mot-cle fin de document] [✅ Up] 200 - OK, keyword is found |
| ok3 | M3 mot-cle en tete | retour | 9 |  | [M3 mot-cle en tete] [✅ Up] 200 - OK, keyword is found |
| ok3 | M4 push | panne | 31 | 31 | [M4 push] [🔴 Down] No heartbeat in the time window |

## Notifications reçues, passage-2

| Phase | Sonde | État | Délai depuis le début de la phase (s) | Depuis le dernier battement (s) | Message |
|---|---|---|---|---|---|
| tronque | M4 push | panne | 21 | 31 | [M4 push] [🔴 Down] No heartbeat in the time window |
| tronque | M1 mot-cle fin de document | panne | 39 |  | [M1 mot-cle fin de document] [🔴 Down] 200 - OK, but keyword is not in [Banc supervision    Banc supervision  x |
| ok2 | M4 push | retour | 0 | 100 | [M4 push] [✅ Up] OK |
| ok2 | M1 mot-cle fin de document | retour | 9 |  | [M1 mot-cle fin de document] [✅ Up] 200 - OK, keyword is found |
| push-down | M4 push | panne | 0 | 10 | [M4 push] [🔴 Down] sauvegarde en echec code 1 |
| erreur | M3 mot-cle en tete | panne | 29 |  | [M3 mot-cle en tete] [🔴 Down] Request failed with status code 500 |
| erreur | M1 mot-cle fin de document | panne | 29 |  | [M1 mot-cle fin de document] [🔴 Down] Request failed with status code 500 |
| erreur | M2 code HTTP seul | panne | 29 |  | [M2 code HTTP seul] [🔴 Down] Request failed with status code 500 |
| ok3 | M4 push | retour | 0 | 70 | [M4 push] [✅ Up] OK |
| ok3 | M1 mot-cle fin de document | retour | 9 |  | [M1 mot-cle fin de document] [✅ Up] 200 - OK, keyword is found |
| ok3 | M2 code HTTP seul | retour | 9 |  | [M2 code HTTP seul] [✅ Up] 200 - OK |
| ok3 | M3 mot-cle en tete | retour | 9 |  | [M3 mot-cle en tete] [✅ Up] 200 - OK, keyword is found |
| ok3 | M4 push | panne | 31 | 31 | [M4 push] [🔴 Down] No heartbeat in the time window |
