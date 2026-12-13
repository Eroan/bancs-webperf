# Résultats : verdicts de la règle axe « meta-viewport » selon la version

Série du 2026-12-13, Node v26.13.0. Règle `lib/checks/mobile/meta-viewport-scale-evaluate.js` d'axe-core, options par défaut (seuil de 2).

Témoins : conformes (la balise courante passe, un blocage du zoom échoue).

| Contenu de la balise viewport | axe-core v4.13.0 | axe-core v4.14.1 | Verdict changé |
|---|---|---|---|
| `width=device-width, initial-scale=1` | passe | passe | non |
| `initial-scale=1` | passe | passe | non |
| `user-scalable=no` | échoue (user-scalable=no) | échoue (user-scalable=no) | non |
| `user-scalable=0` | échoue (user-scalable) | échoue (user-scalable=0) | non |
| `user-scalable=false` | passe | échoue (user-scalable=false) | oui |
| `user-scalable=yes` | passe | passe | non |
| `user-scalable=1` | passe | passe | non |
| `user-scalable=0.5` | échoue (user-scalable) | échoue (user-scalable=0.5) | non |
| `maximum-scale=1` | échoue (maximum-scale) | échoue (maximum-scale=1) | non |
| `maximum-scale = 1` | échoue (maximum-scale) | échoue (maximum-scale=1) | non |
| `maximum-scale=0.5` | échoue (maximum-scale) | échoue (maximum-scale=0.5) | non |
| `maximum-scale=1.9` | échoue (maximum-scale) | échoue (maximum-scale=1.9) | non |
| `maximum-scale=2` | passe | passe | non |
| `maximum-scale=3` | passe | passe | non |
| `maximum-scale=10` | passe | passe | non |
| `maximum-scale=yes` | échoue (maximum-scale) | échoue (maximum-scale=yes) | non |
| `maximum-scale=no` | passe | échoue (maximum-scale=no) | oui |
| `maximum-scale=device-width` | passe | passe | non |
| `maximum-scale=-1` | passe | passe | non |
| `MAXIMUM-SCALE=1` | échoue (maximum-scale) | échoue (maximum-scale=1) | non |
| `maximum-scale=1, maximum-scale=5` | passe | échoue (maximum-scale=1) | oui |
| `maximum-scale=5, maximum-scale=1` | échoue (maximum-scale) | échoue (maximum-scale=1) | non |
| `(vide)` | passe | passe | non |

Verdicts changés entre v4.13.0 et v4.14.1 : `user-scalable=false` ; `maximum-scale=no` ; `maximum-scale=1, maximum-scale=5`.
