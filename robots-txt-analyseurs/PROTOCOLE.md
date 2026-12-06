# Protocole : les analyseurs de robots.txt appliquent-ils la RFC 9309 ?

Écrit le 2026-12-06, avant la série, après un passage d'essai du même jour (non publié) qui a fixé la liste des
analyseurs. Bancs précédents non publiés : 2026-10-17 et 2026-11-23 (Python 3.13.13, 3.13.14, 3.14.4, 3.14.5,
Protego 0.7.0, robots-parser 3.1.1, google/robotstxt 22b355f).

## Question

Pour contrôler robot par robot ce qu'un `robots.txt` autorise, l'outil doit appliquer trois règles de la RFC 9309 :
la règle la plus longue l'emporte (`Allow: /page/` contre `Disallow: /`) ; un robot se rattache au groupe qui porte
exactement son jeton, pas à un jeton contenu dans le sien (`Applebot-Extended` ne relève pas d'un groupe `Applebot`) ;
les groupes qui nomment le même jeton se fusionnent (un robot nommé dans le groupe `*` et dans son groupe propre
reçoit les règles des deux). Quels analyseurs courants le font ?

## Montage

- `temoins/` : quatre fichiers (`plus-longue.txt`, `jeton-exact.txt`, deux ordres de `fusion-*.txt`) ; `cas.tsv` :
  douze questions (fichier, jeton, chemin) avec le verdict de la RFC 9309, écrit avant la série. `Robot-Temoin` est
  un jeton qu'aucun fichier ne nomme.
- `python-analyseurs.py` : `urllib.robotparser` de CPython aux étiquettes 3.13.13, 3.13.14, 3.13.18, 3.14.4,
  3.14.5, 3.14.10 et 3.15.2 (module en Python pur, fichier de chaque étiquette récupéré par
  `vendor/recuperer.sh`, empreintes contrôlées, chargé depuis son fichier par l'interpréteur du poste) ; Protego 0.7.0
  (environnement dédié `vendor/venv`).
- `node-analyseurs.mjs` : robots-parser 3.1.2 (npm).
- `google-analyseur.sh` : analyseur de Google, `google/robotstxt` au commit `22b355f` (dernier commit de la branche
  principale au 2026-12-06), compilé dans une image `debian:trixie` (même Dockerfile que le snippet du wiki
  `robots-txt-verifier-par-robot-google-robotstxt`) ; verdict par code de sortie (0 autorisé, 1 refusé).
- `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

| Analyseur | Règle la plus longue | Jeton exact | Fusion |
|---|---|---|---|
| google/robotstxt 22b355f | oui | oui | oui |
| robots-parser 3.1.2 | oui | oui | oui |
| Protego 0.7.0 | oui | non (sous-chaîne) | oui |
| `urllib.robotparser` 3.13.13 et 3.14.4 | non (première règle) | non | non |
| `urllib.robotparser` 3.13.14, 3.14.5 et suivantes | oui | non | oui |

## Témoins

- Aucun verdict en erreur ni manquant.
- L'analyseur de Google, code de production de Googlebot, rend les douze verdicts de la RFC (instrument de référence).

## Limites

- Trois règles seulement : jokers `*` et `$`, encodage des chemins, fichiers de plus de 500 Kio, codes HTTP du
  fichier (4xx, 5xx) ne sont pas testés.
