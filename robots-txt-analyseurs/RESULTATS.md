# Résultats : analyseurs de robots.txt face à trois règles de la RFC 9309

Série `serie-2026-12-06T15-57.jsonl` ; `urllib.robotparser` chargé depuis le fichier de chaque étiquette de CPython sous Python 3.14.4. Protocole : `PROTOCOLE.md`.

## Témoins

- OK : aucun verdict en erreur ni manquant
- OK : analyseur de Google conforme à la RFC 9309 sur les 12 cas (instrument de référence)

## Verdicts (A = ALLOWED, D = DISALLOWED ; en gras, écart à la RFC 9309)

| Fichier | Jeton | Chemin | RFC 9309 | urllib.robotparser 3.13.13 | urllib.robotparser 3.13.14 | urllib.robotparser 3.13.18 | urllib.robotparser 3.14.4 | urllib.robotparser 3.14.5 | urllib.robotparser 3.14.10 | urllib.robotparser 3.15.2 | Protego 0.7.0 | robots-parser 3.1.2 | google/robotstxt 22b355f |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `plus-longue.txt` | `Robot-Temoin` | `/page/` | A | **D** | A | A | **D** | A | A | A | A | A | A |
| `plus-longue.txt` | `Robot-Temoin` | `/autre/` | D | D | D | D | D | D | D | D | D | D | D |
| `jeton-exact.txt` | `Applebot` | `/page/` | D | D | D | D | D | D | D | D | D | D | D |
| `jeton-exact.txt` | `Applebot-Extended` | `/page/` | A | **D** | **D** | **D** | **D** | **D** | **D** | **D** | **D** | A | A |
| `fusion-etoile-d-abord.txt` | `OAI-SearchBot` | `/x/` | D | **A** | D | D | **A** | D | D | D | D | D | D |
| `fusion-etoile-d-abord.txt` | `OAI-SearchBot` | `/y/` | D | D | D | D | D | D | D | D | D | D | D |
| `fusion-etoile-d-abord.txt` | `Robot-Temoin` | `/x/` | D | D | D | D | D | D | D | D | D | D | D |
| `fusion-etoile-d-abord.txt` | `Robot-Temoin` | `/y/` | A | A | A | A | A | A | A | A | A | A | A |
| `fusion-robot-d-abord.txt` | `OAI-SearchBot` | `/x/` | D | **A** | D | D | **A** | D | D | D | D | D | D |
| `fusion-robot-d-abord.txt` | `OAI-SearchBot` | `/y/` | D | D | D | D | D | D | D | D | D | D | D |
| `fusion-robot-d-abord.txt` | `Robot-Temoin` | `/x/` | D | D | D | D | D | D | D | D | D | D | D |
| `fusion-robot-d-abord.txt` | `Robot-Temoin` | `/y/` | A | A | A | A | A | A | A | A | A | A | A |

## Par analyseur

| Analyseur | Règle la plus longue | Jeton exact (`Applebot-Extended`) | Fusion des groupes qui nomment le jeton | Cas conformes |
|---|---|---|---|---|
| urllib.robotparser 3.13.13 | non | non | non | 8/12 |
| urllib.robotparser 3.13.14 | oui | non | oui | 11/12 |
| urllib.robotparser 3.13.18 | oui | non | oui | 11/12 |
| urllib.robotparser 3.14.4 | non | non | non | 8/12 |
| urllib.robotparser 3.14.5 | oui | non | oui | 11/12 |
| urllib.robotparser 3.14.10 | oui | non | oui | 11/12 |
| urllib.robotparser 3.15.2 | oui | non | oui | 11/12 |
| Protego 0.7.0 | oui | non | oui | 11/12 |
| robots-parser 3.1.2 | oui | oui | oui | 12/12 |
| google/robotstxt 22b355f | oui | oui | oui | 12/12 |
