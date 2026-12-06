# Résultats : table `name` gardée par défaut par fontTools, poids du woff2

Série `serie-2026-12-06T16-14.jsonl`, fontTools 4.69.1, Python 3.14.4. Protocole : `PROTOCOLE.md`.

## Témoins

- OK : deux sorties identiques octet pour octet pour la même entrée (head.modified figé)
- OK : ancien défaut : aucun identifiant standard au-delà de 6 (7 à 255) ; ceux de 256 et plus, référencés par fvar et STAT, restent dans les deux cas

## Par police

| Police | Défaut (octets) | `--name-IDs=0,1,2,3,4,5,6` (octets) | Écart (octets) | Écart (%) | Licence (13, 14) gardée par défaut | Identifiants gardés par défaut |
|---|---|---|---|---|---|---|
| Oswald | 31472 | 31280 | +192 | +0.6 | oui | 0, 1, 2, 3, 4, 5, 6, 8, 9, 11, 12, 13, 14, 25, 256, 258, 259, 260, 261, 262 |
| Lora | 41032 | 40920 | +112 | +0.3 | oui | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 25, 256, 257, 258, 259, 260, 261, 262 |
| Bitter | 35520 | 35364 | +156 | +0.4 | oui | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 16, 17, 25, 256, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 279, 280, 283, 284, 285 |
| Montserrat | 41732 | 41544 | +188 | +0.5 | oui | 0, 1, 2, 3, 4, 5, 6, 8, 9, 11, 12, 13, 14, 16, 17, 25, 256, 271, 272, 273, 274, 275, 276, 277, 278, 279, 280, 281, 282, 285, 286 |
| Inter | 42328 | 42068 | +260 | +0.6 | oui | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 25, 257, 305, 306, 307, 308, 309, 310, 312, 313, 320, 321 |

Écart de +112 à +260 octets, 0.6 % au plus en valeur absolue.

