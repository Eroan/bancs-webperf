# Protocole : quelles fonctions PHP un gabarit Smarty 4.5, 4.6 ou 5.9 accepte-t-il sans enregistrement ?

Écrit le 2026-12-22, avec la série publiée. Un premier passage du même script, le même jour, avait donné le résultat
versé ici : les attendus ci-dessous ne sont donc pas des prédictions, mais ce que la série doit reproduire.

## Question

PrestaShop 8 et 9 embarquent Smarty 4. Un thème ou un module écrit pour PrestaShop 1.7 appelle souvent des fonctions PHP
dans ses gabarits (`{if strpos(...)}`, `{$x|mt_rand:10}`). Sous Smarty 4.5.7 et 4.6.1, ces appels passent-ils, avec
quel avis, et l'enregistrement par `registerPlugin()` fait-il taire l'avis ?

## Montage

- `run.sh` télécharge les archives étiquetées (première série : `v4.5.7` et `v4.6.1`) du dépôt `smarty-php/smarty` dans `vendor/` (non
  versionné) et lance `banc.php` une fois par version.
- `banc.php` charge `libs/Smarty.class.php`, rend six gabarits d'une ligne avec `$s = "abc"`, compilation forcée, deux
  fois : fonctions non enregistrées, puis enregistrées par `registerPlugin('modifier', nom, nom)`. Il relève la sortie
  et les avis de PHP ; les avis de PHP 8.4 sur les paramètres implicitement nullables, propres au code de la
  bibliothèque, sont écartés.
- `synthese.py` imprime `RESULTATS.md`.

## Attendus

| Gabarit | Non enregistrée | Enregistrée |
|---|---|---|
| `strpos` et `preg_match` en condition, `mt_rand` et `var_dump` en modificateur | rendu, avec un avis de dépréciation | rendu, sans avis |
| `regex_replace` (modificateur de Smarty) et `scope="global"` | rendu, sans avis | rendu, sans avis |

## Limites

- Bibliothèque seule, hors PrestaShop : la configuration de Smarty par la boutique (fonctions qu'elle enregistre
  elle-même, politique de sécurité) n'est pas rejouée.
- Smarty 5 n'était pas dans la première série ; il y est depuis le 2027-01-02.

## Ajout du 2027-01-02

Versions 4.6.5 (correctifs de sécurité du 2026-12-20) et 5.9.5 ajoutées, série rejouée sous PHP 8.6. Attendus, écrits
avant la série : 4.6.5 comme 4.6.1 ; sous 5.9.5, les quatre gabarits à fonction PHP non enregistrée sont refusés à la
compilation, et rendus sans avis une fois la fonction enregistrée ; `regex_replace` et `scope="global"` rendus.
