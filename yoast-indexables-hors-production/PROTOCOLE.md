# Protocole : entrées Yoast (indexables) figées hors production, écarts après bascule et réparation

Écrit le 2026-12-15, avant la série.

## Question

Yoast SEO enregistre pour chaque contenu, terme et archive une ligne de `wp_yoast_indexable` (adresse, titre,
description, état), qu'il lit pour la balise canonique, `og:url` et le plan de site. Le code de la version 29.1
n'enregistre ces lignes que si `wp_get_environment_type()` vaut `production` (`Indexable_Helper::should_index_indexables()`,
filtre `Yoast\WP\SEO\should_index_indexables`). Sur une préproduction en `staging` copiée de la production :

1. un article programmé publié, une rubrique renommée, le slug de réécriture d'un type de contenu changé
   laissent-ils l'ancienne adresse dans l'indexable et dans la canonique que Yoast sert ?
2. une fois le site passé en `production`, l'écart se résorbe-t-il seul, par `wp yoast index`, ou demande-t-il une
   reconstruction ciblée (`Indexable_Builder::build_for_id_and_type()`) ou `wp yoast index --reindex` ?

## Montage

- Conteneurs jetables au préfixe `yoastidx-` : `mariadb:11.4` (données en `--tmpfs`) et `wordpress:cli-php8.4`
  (WP-CLI 2.12.0), réseau dédié. WordPress à la dernière version publiée, Yoast SEO 29.1 (`wp plugin install
  wordpress-seo --version=29.1`), permaliens `/%postname%/`.
- Mu-plugin `banc-type.php` : type de contenu `banc_logement` dont le slug de réécriture est lu dans l'option
  `banc_slug_type` (défaut `ancien-type`).
- Phase A, `WP_ENVIRONMENT_TYPE` à `production` : rubrique `ancienne-rubrique`, un article publié dans cette rubrique,
  un article programmé (`future`, date à +30 jours), un contenu `banc_logement` publié ; `wp yoast index`.
- Phase B, `WP_ENVIRONMENT_TYPE` à `staging` : l'article programmé est publié, la rubrique passe au slug
  `nouvelle-rubrique`, l'option `banc_slug_type` passe à `nouveau-type` puis `wp rewrite flush`.
- Phase C, retour en `production` sans autre geste, puis `wp yoast index` (sans option).
- Phase D, selon la variante : `cible` (`build_for_id_and_type()` sur chaque écart, l'indexable existant passé en
  troisième argument) ou `reindex` (`wp yoast index --reindex`).
- Relevé à chaque phase, pour chaque objet du banc : `permalink` et `post_status` de l'indexable lus en base,
  adresse de WordPress (`get_permalink()`, `get_term_link()`), canonique de Yoast
  (`YoastSEO()->meta->for_post()` / `for_term()`). Écart = adresse de l'indexable différente de celle de WordPress.
- Une série par variante. Banc de verdicts, sans durée. `synthese.py` imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

| Phase | Écarts (sur 4 objets : article publié, article programmé, rubrique, logement) | Canonique servie |
|---|---|---|
| A, production après `wp yoast index` | 0 (l'article programmé a l'adresse `?p=<id>` des deux côtés) | celle de WordPress |
| B, staging après les trois changements | 3 : article programmé publié (`?p=<id>`, état `future`), rubrique (ancien slug), logement (ancien slug de type) | l'ancienne adresse, pour les trois |
| C, production sans geste | 3 | l'ancienne adresse |
| C, production après `wp yoast index` | 3 (la commande ne traite que les objets sans indexable) | l'ancienne adresse |
| D, variante `cible` | 0 | celle de WordPress |
| D, variante `reindex` | 0 | celle de WordPress |

## Témoins

- Ligne `TÉMOIN` : versions de WordPress, de Yoast et de MariaDB lues avant la phase A.
- `wp yoast index` refusé en phase B (« Indexables can only be created on production environments »).
- Phase A : quatre indexables présents ; le contenu `banc_logement` répond à l'adresse `…/ancien-type/…` de WordPress.
- Phase B : l'article programmé est `publish` côté WordPress (ajouté après la première série du 2026-12-15, gardée en
  `brut/echec-montage-programme-non-publie-*` : `wp post update --post_status=publish --post_date=<maintenant>` laissait
  `post_date_gmt` dans le futur, et WordPress gardait l'article en `future` ; la publication passe désormais par
  `wp_publish_post()`, la fonction qu'appelle WP-Cron à l'échéance).

## Limites

- WP-CLI seul : la canonique est lue par l'API de Yoast, pas dans le HTML servi ; plan de site et `og:url` non relevés
  (même source, `permalink` de l'indexable, d'après le code, non vérifié ici).
- Un éditeur qui enregistre un contenu en production reconstruit son indexable (crochets de sauvegarde) : non exercé.
