# Résultats : entrées Yoast (indexables) figées hors production, écarts après bascule et réparation

Séries `brut/serie-2026-12-15T14-52-cible.txt` et `brut/serie-2026-12-15T14-52-reindex.txt`. Protocole : `PROTOCOLE.md`.

## Variante `cible`

Lignes du banc hors relevés :

```
TÉMOIN : WordPress 7.2, Yoast 29.1, 11.4.14-MariaDB-ubu2404
INDEX EN STAGING : Your WordPress environment is running on a non-production site. Indexables can only be created on production environments. Please check your `WP_ENVIRONMENT_TYPE` settings.
reconstruit post 6
reconstruit post 5
reconstruit term 2
RÉPARATION : 3 indexable(s) reconstruit(s)
FIN : variante cible
```

| Phase | Environnement | Objet | État WordPress | Indexable : adresse | Indexable : état | Adresse WordPress | Canonique Yoast | Écart |
|---|---|---|---|---|---|---|---|---|
| A | production | article publié | publish | `http://banc.exemple.test/article-publie/` | publish | `http://banc.exemple.test/article-publie/` | `http://banc.exemple.test/article-publie/` |  |
| A | production | article programmé | future | `http://banc.exemple.test/?p=5` | future | `http://banc.exemple.test/?p=5` | `http://banc.exemple.test/?p=5` |  |
| A | production | rubrique | terme | `http://banc.exemple.test/category/ancienne-rubrique/` | None | `http://banc.exemple.test/category/ancienne-rubrique/` | `http://banc.exemple.test/category/ancienne-rubrique/` |  |
| A | production | logement | publish | `http://banc.exemple.test/ancien-type/logement/` | publish | `http://banc.exemple.test/ancien-type/logement/` | `http://banc.exemple.test/ancien-type/logement/` |  |
| B | staging | article publié | publish | `http://banc.exemple.test/article-publie/` | publish | `http://banc.exemple.test/article-publie/` | `http://banc.exemple.test/article-publie/` |  |
| B | staging | article programmé | publish | `http://banc.exemple.test/?p=5` | future | `http://banc.exemple.test/article-programme/` | `http://banc.exemple.test/?p=5` | ÉCART |
| B | staging | rubrique | terme | `http://banc.exemple.test/category/ancienne-rubrique/` | None | `http://banc.exemple.test/category/nouvelle-rubrique/` | `http://banc.exemple.test/category/ancienne-rubrique/` | ÉCART |
| B | staging | logement | publish | `http://banc.exemple.test/ancien-type/logement/` | publish | `http://banc.exemple.test/nouveau-type/logement/` | `http://banc.exemple.test/ancien-type/logement/` | ÉCART |
| C-sans-geste | production | article publié | publish | `http://banc.exemple.test/article-publie/` | publish | `http://banc.exemple.test/article-publie/` | `http://banc.exemple.test/article-publie/` |  |
| C-sans-geste | production | article programmé | publish | `http://banc.exemple.test/?p=5` | future | `http://banc.exemple.test/article-programme/` | `http://banc.exemple.test/?p=5` | ÉCART |
| C-sans-geste | production | rubrique | terme | `http://banc.exemple.test/category/ancienne-rubrique/` | None | `http://banc.exemple.test/category/nouvelle-rubrique/` | `http://banc.exemple.test/category/ancienne-rubrique/` | ÉCART |
| C-sans-geste | production | logement | publish | `http://banc.exemple.test/ancien-type/logement/` | publish | `http://banc.exemple.test/nouveau-type/logement/` | `http://banc.exemple.test/ancien-type/logement/` | ÉCART |
| C-apres-index | production | article publié | publish | `http://banc.exemple.test/article-publie/` | publish | `http://banc.exemple.test/article-publie/` | `http://banc.exemple.test/article-publie/` |  |
| C-apres-index | production | article programmé | publish | `http://banc.exemple.test/?p=5` | future | `http://banc.exemple.test/article-programme/` | `http://banc.exemple.test/?p=5` | ÉCART |
| C-apres-index | production | rubrique | terme | `http://banc.exemple.test/category/ancienne-rubrique/` | None | `http://banc.exemple.test/category/nouvelle-rubrique/` | `http://banc.exemple.test/category/ancienne-rubrique/` | ÉCART |
| C-apres-index | production | logement | publish | `http://banc.exemple.test/ancien-type/logement/` | publish | `http://banc.exemple.test/nouveau-type/logement/` | `http://banc.exemple.test/ancien-type/logement/` | ÉCART |
| D-cible | production | article publié | publish | `http://banc.exemple.test/article-publie/` | publish | `http://banc.exemple.test/article-publie/` | `http://banc.exemple.test/article-publie/` |  |
| D-cible | production | article programmé | publish | `http://banc.exemple.test/article-programme/` | publish | `http://banc.exemple.test/article-programme/` | `http://banc.exemple.test/article-programme/` |  |
| D-cible | production | rubrique | terme | `http://banc.exemple.test/category/nouvelle-rubrique/` | None | `http://banc.exemple.test/category/nouvelle-rubrique/` | `http://banc.exemple.test/category/nouvelle-rubrique/` |  |
| D-cible | production | logement | publish | `http://banc.exemple.test/nouveau-type/logement/` | publish | `http://banc.exemple.test/nouveau-type/logement/` | `http://banc.exemple.test/nouveau-type/logement/` |  |

| Phase | Écarts attendus | Écarts observés | Canonique = adresse de l'indexable | Conforme |
|---|---|---|---|---|
| A | 0 | 0 | 4/4 | OUI |
| B | 3 | 3 | 4/4 | OUI |
| C-sans-geste | 3 | 3 | 4/4 | OUI |
| C-apres-index | 3 | 3 | 4/4 | OUI |
| D-cible | 0 | 0 | 4/4 | OUI |
Témoin : article programmé publié côté WordPress en phase B : OK

## Variante `reindex`

Lignes du banc hors relevés :

```
TÉMOIN : WordPress 7.2, Yoast 29.1, 11.4.14-MariaDB-ubu2404
INDEX EN STAGING : Your WordPress environment is running on a non-production site. Indexables can only be created on production environments. Please check your `WP_ENVIRONMENT_TYPE` settings.
FIN : variante reindex
```

| Phase | Environnement | Objet | État WordPress | Indexable : adresse | Indexable : état | Adresse WordPress | Canonique Yoast | Écart |
|---|---|---|---|---|---|---|---|---|
| A | production | article publié | publish | `http://banc.exemple.test/article-publie/` | publish | `http://banc.exemple.test/article-publie/` | `http://banc.exemple.test/article-publie/` |  |
| A | production | article programmé | future | `http://banc.exemple.test/?p=5` | future | `http://banc.exemple.test/?p=5` | `http://banc.exemple.test/?p=5` |  |
| A | production | rubrique | terme | `http://banc.exemple.test/category/ancienne-rubrique/` | None | `http://banc.exemple.test/category/ancienne-rubrique/` | `http://banc.exemple.test/category/ancienne-rubrique/` |  |
| A | production | logement | publish | `http://banc.exemple.test/ancien-type/logement/` | publish | `http://banc.exemple.test/ancien-type/logement/` | `http://banc.exemple.test/ancien-type/logement/` |  |
| B | staging | article publié | publish | `http://banc.exemple.test/article-publie/` | publish | `http://banc.exemple.test/article-publie/` | `http://banc.exemple.test/article-publie/` |  |
| B | staging | article programmé | publish | `http://banc.exemple.test/?p=5` | future | `http://banc.exemple.test/article-programme/` | `http://banc.exemple.test/?p=5` | ÉCART |
| B | staging | rubrique | terme | `http://banc.exemple.test/category/ancienne-rubrique/` | None | `http://banc.exemple.test/category/nouvelle-rubrique/` | `http://banc.exemple.test/category/ancienne-rubrique/` | ÉCART |
| B | staging | logement | publish | `http://banc.exemple.test/ancien-type/logement/` | publish | `http://banc.exemple.test/nouveau-type/logement/` | `http://banc.exemple.test/ancien-type/logement/` | ÉCART |
| C-sans-geste | production | article publié | publish | `http://banc.exemple.test/article-publie/` | publish | `http://banc.exemple.test/article-publie/` | `http://banc.exemple.test/article-publie/` |  |
| C-sans-geste | production | article programmé | publish | `http://banc.exemple.test/?p=5` | future | `http://banc.exemple.test/article-programme/` | `http://banc.exemple.test/?p=5` | ÉCART |
| C-sans-geste | production | rubrique | terme | `http://banc.exemple.test/category/ancienne-rubrique/` | None | `http://banc.exemple.test/category/nouvelle-rubrique/` | `http://banc.exemple.test/category/ancienne-rubrique/` | ÉCART |
| C-sans-geste | production | logement | publish | `http://banc.exemple.test/ancien-type/logement/` | publish | `http://banc.exemple.test/nouveau-type/logement/` | `http://banc.exemple.test/ancien-type/logement/` | ÉCART |
| C-apres-index | production | article publié | publish | `http://banc.exemple.test/article-publie/` | publish | `http://banc.exemple.test/article-publie/` | `http://banc.exemple.test/article-publie/` |  |
| C-apres-index | production | article programmé | publish | `http://banc.exemple.test/?p=5` | future | `http://banc.exemple.test/article-programme/` | `http://banc.exemple.test/?p=5` | ÉCART |
| C-apres-index | production | rubrique | terme | `http://banc.exemple.test/category/ancienne-rubrique/` | None | `http://banc.exemple.test/category/nouvelle-rubrique/` | `http://banc.exemple.test/category/ancienne-rubrique/` | ÉCART |
| C-apres-index | production | logement | publish | `http://banc.exemple.test/ancien-type/logement/` | publish | `http://banc.exemple.test/nouveau-type/logement/` | `http://banc.exemple.test/ancien-type/logement/` | ÉCART |
| D-reindex | production | article publié | publish | `http://banc.exemple.test/article-publie/` | publish | `http://banc.exemple.test/article-publie/` | `http://banc.exemple.test/article-publie/` |  |
| D-reindex | production | article programmé | publish | `http://banc.exemple.test/article-programme/` | publish | `http://banc.exemple.test/article-programme/` | `http://banc.exemple.test/article-programme/` |  |
| D-reindex | production | rubrique | terme | `http://banc.exemple.test/category/nouvelle-rubrique/` | None | `http://banc.exemple.test/category/nouvelle-rubrique/` | `http://banc.exemple.test/category/nouvelle-rubrique/` |  |
| D-reindex | production | logement | publish | `http://banc.exemple.test/nouveau-type/logement/` | publish | `http://banc.exemple.test/nouveau-type/logement/` | `http://banc.exemple.test/nouveau-type/logement/` |  |

| Phase | Écarts attendus | Écarts observés | Canonique = adresse de l'indexable | Conforme |
|---|---|---|---|---|
| A | 0 | 0 | 4/4 | OUI |
| B | 3 | 3 | 4/4 | OUI |
| C-sans-geste | 3 | 3 | 4/4 | OUI |
| C-apres-index | 3 | 3 | 4/4 | OUI |
| D-reindex | 0 | 0 | 4/4 | OUI |
Témoin : article programmé publié côté WordPress en phase B : OK

