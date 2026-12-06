# Protocole : que coûte la table `name` que fontTools garde désormais par défaut ?

Écrit le 2026-12-06, avant la série. Mesure précédente non publiée : 2026-11-29, mêmes polices (empreintes
identiques), fontTools 4.69.1 : écarts de −76 à +176 octets.

## Question

Depuis fontTools 4.69.0, `pyftsubset` garde par défaut tous les identifiants standard de la table `name` (0 à 255) au
lieu des seuls 0 à 6 : copyright, licence (identifiants 13 et 14), concepteur et fonderie restent dans le fichier.
Sur la recette de sous-ensemble de la fiche du wiki `police-variable-generer-un-fichier-optimal-fonttools`, combien
d'octets ce défaut ajoute-t-il au woff2, face à `--name-IDs=0,1,2,3,4,5,6` ?

## Montage

- `vendor/recuperer.sh` : Oswald, Lora, Bitter, Montserrat (`[wght]`) et Inter (`[opsz,wght]`) de Google Fonts,
  dépôt `google/fonts` au commit `4662aa0`, empreintes contrôlées (polices OFL, non commitées).
- `banc.py` (fontTools 4.69.1 et brotli dans `vendor/venv`) : instance `wght` 300 à 800 dans les limites de chaque
  police, `opsz` figé à 14 quand l'axe existe, plage occidentale large, fonctionnalités `kern, liga, clig, calt,
  rlig, frac, ccmp, locl, rvrn, mark`, sortie woff2, `head.modified` figé à 0 ; une fois avec le défaut, une fois avec
  `name_IDs = [0, 1, 2, 3, 4, 5, 6]`. Taille et identifiants gardés imprimés.
- `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

- Mêmes tailles qu'au 2026-11-29 (mêmes polices, même version) : écarts de −76 à +176 octets, 0,5 % au plus.
- Identifiants 13 et 14 (licence) gardés par défaut pour chaque police ; l'ancien défaut ne garde que 0 à 6.

## Témoins

- Reproductibilité : deux sous-ensembles de la même entrée donnent les mêmes octets (sans quoi un écart de quelques
  dizaines d'octets serait du bruit).
- Ancien défaut : aucun identifiant standard au-delà de 6 (7 à 255).

## Limites

- Cinq polices, une recette ; un écart négatif vient de la compression (Brotli) du fichier entier, pas de la table
  seule.

## Écart au protocole (2026-12-06)

Première série (`brut/serie-2026-12-06T16-13-temoins-en-echec.jsonl`) : les deux témoins ont échoué.
- Reproductibilité : `head.modified` était bien mis à 0, mais fontTools le réécrit à l'heure courante en enregistrant
  le fichier (`TTFont.recalcTimestamp`, vrai par défaut) ; seule la table `head` différait entre deux sorties, et la
  compression du woff2 propageait la différence (Lora : 41 000 à 41 068 octets pour quatre sorties de la même
  entrée, essai hors série). Le relevé du 2026-11-29, fait avec la même recette, portait donc ce bruit. Correctif :
  `recalcTimestamp = False` avant l'enregistrement.
- Témoin de l'ancien défaut mal écrit : les identifiants 256 et plus, référencés par les tables `fvar` et `STAT`,
  restent gardés quel que soit `--name-IDs`. Le témoin porte désormais sur les identifiants 7 à 255.
Série suivante lancée après ces deux corrections, attendus inchangés.
