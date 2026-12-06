# Protocole : quels agents `Connection::isBot()` de PrestaShop 9.2.1 classe-t-il comme robots ?

Écrit le 2026-12-06, avant la série. Un essai de tri du même jour (treize agents, agent de Lighthouse 9 écrit à la
main) a guidé la liste ; ses résultats ne sont pas publiés.

## Question

PrestaShop n'enregistre ni connexion ni panier pour un client que `Connection::isBot()` classe comme robot. La
fonction compare l'agent (`User-Agent`) à une expression régulière insensible à la casse, sans ancrage : un jeton de
la liste suffit n'importe où dans l'agent. Que répond-elle aux agents par défaut de Lighthouse 13.7.0 (qui n'ont plus
le jeton `Chrome-Lighthouse`), à ceux de Lighthouse 9.6.8 (qui l'ont), aux robots et agents d'IA récents, à GTmetrix,
et à un agent ordinaire qui contient la sous-chaîne `none`, présente dans la liste ?

## Montage

- `vendor/recuperer.sh` récupère `classes/Connection.php` de PrestaShop à l'étiquette `9.2.1` et
  `core/config/constants.js` de Lighthouse aux étiquettes `v13.7.0` et `v9.6.8`, et contrôle leurs empreintes
  (`vendor/SHA256SUMS`). Ces fichiers ne sont pas commités.
- `isbot.php` extrait le corps de `isBot()` du fichier de PrestaShop tel quel et l'appelle sur chaque ligne de
  `agents.tsv` ; les agents de Lighthouse sont lus dans ses fichiers (`MOTOG4_USERAGENT`, `DESKTOP_USERAGENT`).
- Les agents des robots d'IA reprennent la forme documentée par chaque éditeur ; seul le jeton compte pour la fonction.
- `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série, colonne 3 de `agents.tsv`)

| Agent | Attendu | Raison |
|---|---|---|
| Lighthouse 13.7.0, mobile et bureau | visiteur | plus de jeton `Chrome-Lighthouse` |
| Lighthouse 9.6.8, mobile et bureau | robot | `Chrome-Lighthouse` contient `lighthouse` |
| GPTBot, ClaudeBot | robot | jetons de la liste |
| OAI-SearchBot, ChatGPT-User, Claude-User, Claude-SearchBot, Meta-ExternalAgent | visiteur | absents de la liste |
| GTmetrix | visiteur | absent de la liste |
| Agent fabriqué terminé par `/none` | robot | `none` est un jeton de la liste |

## Témoins

- Positif : Googlebot classé robot.
- Négatif : un Chrome 159 ordinaire classé visiteur.
- Agents de Lighthouse non vides (lus dans les fichiers, pas recopiés).

## Limites

- La fonction seule : l'enregistrement de la connexion et du panier par PrestaShop n'est pas rejoué ici.
- Agents d'éditeurs de la forme documentée au 2026-12-06 ; un éditeur peut changer la chaîne sans changer le jeton.
