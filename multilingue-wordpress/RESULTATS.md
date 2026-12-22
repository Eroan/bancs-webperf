# Résultats : extensions multilingues WordPress

Produit par `synthese.py` depuis `brut/`. Octets transférés (gzip d'Apache), médiane de trois passages ; requêtes SQL et durée PHP : médiane de cinq requêtes, sans cache d'objets. Ko = 1 000 octets.

| Extension | Page | SQL | PHP (ms) | Feuilles | Scripts | jQuery | Tiers | `Set-Cookie` | Cookies en JS | `lang` servi | `hreflang` | Français dans le HTML servi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| temoin  | accueil | 25 | 12,1 | 1 (4,7 Ko) | 1 (1,8 Ko) | non | aucun | aucun | aucun | en-US | aucun | non |
| temoin  | article | 31 | 16,9 | 2 (5,3 Ko) | 2 (3,2 Ko) | non | aucun | aucun | aucun | en-US | aucun | non |
| polylang 3.9.3 | accueil | 34 | 17,5 | 1 (4,7 Ko) | 1 (1,8 Ko) | non | aucun | pll_language | pll_language | en-US | en, fr | non |
| polylang 3.9.3 | article | 47 | 21,7 | 2 (5,3 Ko) | 2 (3,2 Ko) | non | aucun | pll_language | pll_language | en-US | en, fr | non |
| polylang 3.9.3 | accueil-fr | 28 | 14,7 | 1 (4,7 Ko) | 1 (1,8 Ko) | non | aucun | pll_language | pll_language | fr-FR (après 301 vers /fr/home-fr/) | aucun | non |
| polylang 3.9.3 | article-fr | 45 | 20,4 | 2 (5,3 Ko) | 2 (3,2 Ko) | non | aucun | pll_language | pll_language | fr-FR | en, fr | oui |
| translatepress-multilingual 3.4.3 | accueil | 35 | 19,7 | 2 (7,0 Ko) | 2 (6,0 Ko) | non | aucun | aucun | aucun | en-US | en-US, fr-FR, en, fr | non |
| translatepress-multilingual 3.4.3 | article | 41 | 21,3 | 3 (7,5 Ko) | 3 (7,4 Ko) | non | aucun | aucun | aucun | en-US | en-US, fr-FR, en, fr | non |
| translatepress-multilingual 3.4.3 | accueil-fr | 36 | 22,2 | 2 (7,0 Ko) | 7 (59,5 Ko) | oui | aucun | aucun | aucun | fr-FR | en-US, fr-FR, en, fr | oui |
| translatepress-multilingual 3.4.3 | article-fr | 42 | 25,5 | 3 (7,5 Ko) | 8 (60,8 Ko) | oui | aucun | aucun | aucun | fr-FR | en-US, fr-FR, en, fr | oui |
| gtranslate 5.0.3 | accueil | 25 | 15,1 | 1 (4,7 Ko) | 2 (8,2 Ko) | non | aucun | aucun | aucun | en-US | aucun | non |
| gtranslate 5.0.3 | article | 31 | 18,5 | 2 (5,3 Ko) | 3 (9,6 Ko) | non | aucun | aucun | aucun | en-US | aucun | non |

## Ajout par rapport au témoin, page d'un article

| Extension | Page | Requêtes SQL en plus | Feuilles et scripts en plus |
|---|---|---|---|
| polylang | article | 16 | 0,0 Ko |
| polylang | article-fr | 14 | 0,0 Ko |
| translatepress-multilingual | article | 10 | 6,4 Ko |
| translatepress-multilingual | article-fr | 11 | 59,9 Ko |
| gtranslate | article | 0 | 6,4 Ko |

## Où vont les traductions : lignes ajoutées par table

- **polylang** : `wp_terms` 2 → 33, `wp_term_taxonomy` 2 → 33, `wp_term_relationships` 24 → 148, `wp_posts` 28 → 55, `wp_postmeta` 66 → 134, `wp_options` 137 → 146
- **translatepress-multilingual** : `wp_trp_machine_translation_locks` (table créée) → 0, `wp_trp_original_meta` (table créée) → 15, `wp_trp_original_strings` (table créée) → 33, `wp_trp_gettext_fr_fr` (table créée) → 51, `wp_trp_dictionary_en_us_fr_fr` (table créée) → 33, `wp_trp_gettext_original_meta` (table créée) → 0, `wp_trp_gettext_original_strings` (table créée) → 51, `wp_trp_gettext_en_us` (table créée) → 0, `wp_posts` 28 → 32, `wp_options` 137 → 156
- **gtranslate** : `wp_options` 137 → 139

## TranslatePress : page française jamais visitée, puis revisitée

```text
première visite : banc sql=53 ms=278.0 --
deuxième visite : banc sql=43 ms=28.3 --
```
