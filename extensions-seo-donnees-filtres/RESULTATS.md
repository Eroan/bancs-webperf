# Résultats

Produit par `synthese.py` depuis `brut/`.

- TÉMOIN wordpress-seo 29.1 sous WordPress 7.2, PHP 8.6.0
- TÉMOIN seo-by-rank-math 1.0.285 sous WordPress 7.2, PHP 8.6.0
- TÉMOIN all-in-one-seo-pack 5.0.7 sous WordPress 7.2, PHP 8.6.0
- TÉMOIN wp-seopress 10.5.2 sous WordPress 7.2, PHP 8.6.0
- TÉMOIN autodescription 5.2.3 sous WordPress 7.2, PHP 8.6.0

## Yoast SEO 29.1

| Passage | Titre | Description | Robots | Canonique | Types du graphe |
|---|---|---|---|---|---|
| page A, avant écriture | Page A - Banc | (absente) | index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1 | http://127.0.0.1:8080/page-a/ | WebPage, BreadcrumbList, WebSite |
| page A, clés écrites par WP-CLI | Titre par clé | Description par clé | index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1 | https://example.org/canonique/ | WebPage, BreadcrumbList, WebSite |
| page A, extension désactivée | Page A – Banc | (absente) | max-image-preview:large | http://127.0.0.1:8080/page-a/ | (aucun) |
| page N, avant écriture | Page N - Banc | (absente) | index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1 | http://127.0.0.1:8080/page-n/ | WebPage, BreadcrumbList, WebSite |
| page N, noindex par clé | Page N - Banc | (absente) | noindex, follow | (absente) | WebPage, BreadcrumbList, WebSite |
| page N, extension désactivée | Page N – Banc | (absente) | max-image-preview:large | http://127.0.0.1:8080/page-n/ | (aucun) |
| page C, filtres sauf robots | Titre par filtre | Description par filtre | index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1 | https://example.org/par-filtre/ | WebPage, BreadcrumbList, WebSite, Thing |
| page C, filtre robots seul | Page C - Banc | (absente) | noindex, follow | (absente) | WebPage, BreadcrumbList, WebSite |

- plan de site des pages, noindex écrit sur la page N : accueil, page-c, sample-page
- plan de site, filtre d'exclusion de la page C : accueil, sample-page
- tables ajoutées : wp_yoast_expiring_store, wp_yoast_indexable, wp_yoast_indexable_hierarchy, wp_yoast_migrations, wp_yoast_primary_term, wp_yoast_seo_links

## Rank Math 1.0.285

| Passage | Titre | Description | Robots | Canonique | Types du graphe |
|---|---|---|---|---|---|
| page A, extension activée, ni connectée ni passée | Page A – Banc | (absente) | max-image-preview:large | http://127.0.0.1:8080/page-a/ | (aucun) |
| page A, avant écriture | Page A - Banc | Contenu de Page A, assez long pour servir de description de repli. | index, follow, max-snippet:-1, max-video-preview:-1, max-image-preview:large | http://127.0.0.1:8080/page-a/ | Person+Organization, WebSite, WebPage, Person, Article |
| page A, clés écrites par WP-CLI | Titre par clé | Description par clé | index, follow, max-snippet:-1, max-video-preview:-1, max-image-preview:large | https://example.org/canonique/ | Person+Organization, WebSite, WebPage, Person, Article |
| page A, extension désactivée | Page A – Banc | (absente) | max-image-preview:large | http://127.0.0.1:8080/page-a/ | (aucun) |
| page N, avant écriture | Page N - Banc | Contenu de Page N, assez long pour servir de description de repli. | index, follow, max-snippet:-1, max-video-preview:-1, max-image-preview:large | http://127.0.0.1:8080/page-n/ | Person+Organization, WebSite, WebPage, Person, Article |
| page N, noindex par clé | Page N - Banc | Contenu de Page N, assez long pour servir de description de repli. | follow, noindex | (absente) | Person+Organization, WebSite, WebPage, Person, Article |
| page N, extension désactivée | Page N – Banc | (absente) | max-image-preview:large | http://127.0.0.1:8080/page-n/ | (aucun) |
| page C, filtres sauf robots | Titre par filtre | Description par filtre | index, follow, max-snippet:-1, max-video-preview:-1, max-image-preview:large | https://example.org/par-filtre/ | Person+Organization, WebSite, WebPage, Person, Article, Thing |
| page C, filtre robots seul | Page C - Banc | Contenu de Page C, assez long pour servir de description de repli. | noindex, follow | (absente) | Person+Organization, WebSite, WebPage, Person, Article |

- plan de site des pages, noindex écrit sur la page N : accueil, page-c, sample-page
- plan de site, filtre d'exclusion de la page C, cache de l'extension non vidé : accueil, page-c, sample-page
- plan de site, filtre d'exclusion de la page C : accueil, sample-page
- tables ajoutées : wp_actionscheduler_actions, wp_actionscheduler_claims, wp_actionscheduler_groups, wp_actionscheduler_logs, wp_rank_math_internal_links, wp_rank_math_internal_meta

## AIOSEO 5.0.7

| Passage | Titre | Description | Robots | Canonique | Types du graphe |
|---|---|---|---|---|---|
| page A, avant écriture | Page A - Banc | Contenu de Page A, assez long pour servir de description de repli. | max-image-preview:large | http://127.0.0.1:8080/page-a/ | BreadcrumbList, Organization, WebPage, WebSite |
| page A, clés écrites par WP-CLI | Page A - Banc | Contenu de Page A, assez long pour servir de description de repli. | max-image-preview:large | http://127.0.0.1:8080/page-a/ | BreadcrumbList, Organization, WebPage, WebSite |
| page A, table écrite par le modèle | Titre par table | Description par table | max-image-preview:large | https://example.org/canonique/ | BreadcrumbList, Organization, WebPage, WebSite |
| page A, extension désactivée | Titre par table | Description par table | max-image-preview:large | https://example.org/canonique/ | BreadcrumbList, Organization, WebPage, WebSite |
| page N, avant écriture | Page N - Banc | Contenu de Page N, assez long pour servir de description de repli. | max-image-preview:large | http://127.0.0.1:8080/page-n/ | BreadcrumbList, Organization, WebPage, WebSite |
| page N, noindex par clé | Page N - Banc | Contenu de Page N, assez long pour servir de description de repli. | max-image-preview:large | http://127.0.0.1:8080/page-n/ | BreadcrumbList, Organization, WebPage, WebSite |
| page N, noindex par la table | Page N - Banc | Contenu de Page N, assez long pour servir de description de repli. | noindex, max-image-preview:large | http://127.0.0.1:8080/page-n/ | BreadcrumbList, Organization, WebPage, WebSite |
| page N, extension désactivée | Page N - Banc | Contenu de Page N, assez long pour servir de description de repli. | noindex, max-image-preview:large | http://127.0.0.1:8080/page-n/ | BreadcrumbList, Organization, WebPage, WebSite |
| page C, filtres sauf robots | Titre par filtre | Description par filtre | max-image-preview:large | https://example.org/par-filtre/ | BreadcrumbList, Organization, Thing, WebPage, WebSite |
| page C, filtre robots seul | Page C - Banc | Contenu de Page C, assez long pour servir de description de repli. | noindex, max-image-preview:large | http://127.0.0.1:8080/page-c/ | BreadcrumbList, Organization, WebPage, WebSite |

- plan de site des pages, noindex écrit sur la page N : page-a, page-c, sample-page
- plan de site, filtre d'exclusion de la page C : page-a, sample-page
- tables ajoutées : wp_actionscheduler_actions, wp_actionscheduler_claims, wp_actionscheduler_groups, wp_actionscheduler_logs, wp_aioseo_ai_insights_keyword_reports, wp_aioseo_cache, wp_aioseo_crawl_cleanup_blocked_args, wp_aioseo_crawl_cleanup_logs, wp_aioseo_notifications, wp_aioseo_posts, wp_aioseo_seo_analyzer_results, wp_aioseo_writing_assistant_keywords, wp_aioseo_writing_assistant_posts

## SEOPress 10.5.2

| Passage | Titre | Description | Robots | Canonique | Types du graphe |
|---|---|---|---|---|---|
| page A, avant écriture | Page A – Banc | Contenu de Page A, assez long pour servir de description de repli. | index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1 | http://127.0.0.1:8080/page-a/ | (aucun) |
| page A, clés écrites par WP-CLI | Titre par clé | Description par clé | index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1 | https://example.org/canonique/ | (aucun) |
| page A, extension désactivée | Titre par clé | Description par clé | index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1 | https://example.org/canonique/ | (aucun) |
| page N, avant écriture | Page N – Banc | Contenu de Page N, assez long pour servir de description de repli. | index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1 | http://127.0.0.1:8080/page-n/ | (aucun) |
| page N, noindex par clé | Page N – Banc | Contenu de Page N, assez long pour servir de description de repli. | follow, noindex | (absente) | (aucun) |
| page N, extension désactivée | Page N – Banc | Contenu de Page N, assez long pour servir de description de repli. | follow, noindex | (absente) | (aucun) |
| page C, filtres sauf robots | Titre par filtre | Description par filtre | index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1 | https://example.org/par-filtre/ | Thing |
| page C, filtre robots seul | Page C – Banc | Contenu de Page C, assez long pour servir de description de repli. | noindex, max-snippet:-1, max-image-preview:large, max-video-preview:-1 | http://127.0.0.1:8080/page-c/ | (aucun) |

- plan de site des pages, noindex écrit sur la page N : page-c, sample-page
- plan de site, filtre d'exclusion de la page C : sample-page
- tables ajoutées : wp_seopress_content_analysis

## The SEO Framework 5.2.3

| Passage | Titre | Description | Robots | Canonique | Types du graphe |
|---|---|---|---|---|---|
| page A, avant écriture | Page A - Banc | Contenu de Page A, assez long pour servir de description de repli. | max-snippet:-1,max-image-preview:large,max-video-preview:-1 | http://127.0.0.1:8080/page-a/ | WebSite, WebPage |
| page A, clés écrites par WP-CLI | Titre par clé - Banc | Description par clé | max-snippet:-1,max-image-preview:large,max-video-preview:-1 | https://example.org/canonique/ | WebSite, WebPage |
| page A, extension désactivée | Page A – Banc | (absente) | max-image-preview:large | http://127.0.0.1:8080/page-a/ | (aucun) |
| page N, avant écriture | Page N - Banc | Contenu de Page N, assez long pour servir de description de repli. | max-snippet:-1,max-image-preview:large,max-video-preview:-1 | http://127.0.0.1:8080/page-n/ | WebSite, WebPage |
| page N, noindex par clé | Page N - Banc | Contenu de Page N, assez long pour servir de description de repli. | noindex,max-snippet:-1,max-image-preview:large,max-video-preview:-1 | (absente) | WebSite, WebPage |
| page N, extension désactivée | Page N – Banc | (absente) | max-image-preview:large | http://127.0.0.1:8080/page-n/ | (aucun) |
| page C, filtres sauf robots | Titre par filtre - Banc | Description par filtre | max-snippet:-1,max-image-preview:large,max-video-preview:-1 | https://example.org/par-filtre/ | WebSite, WebPage, Thing |
| page C, filtre robots seul | Page C - Banc | Contenu de Page C, assez long pour servir de description de repli. | noindex,max-snippet:-1,max-image-preview:large,max-video-preview:-1 | (absente) | WebSite, WebPage |

- plan de site des pages, noindex écrit sur la page N : accueil, hello-world, page-a, page-c, sample-page
- plan de site, filtre d'exclusion de la page C : accueil, hello-world, page-a, sample-page
- tables ajoutées : aucune

