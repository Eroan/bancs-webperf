# Résultats : en-têtes et redirections posés en PHP derrière un cache de page WordPress

Versions : WordPress 7.2, Cache Enabler 1.8.17, Surge 1.2.2, WP Super Cache 3.1.7. PHP 8.4, Apache, MariaDB 11.4.

## En-têtes et redirection

| Cas | Servi par le cache (2e et 3e lectures) | `X-Banc-Php` 1re / 3e | `Cache-Control` 1re / 3e | Cookie de redirection | Cookie `wordpress_logged_in_` | `Accept: */*` servi par le cache |
|---|---|---|---|---|---|---|
| sans extension de cache | non | present / present | `no-transform` / `no-transform` | 302 vers /redirige/ | régénéré | non |
| Cache Enabler | oui | present / absent | `no-transform` / `absent` | 200, page servie | régénéré | non |
| Surge | oui | present / present | `no-transform` / `no-transform` | 302 vers /redirige/ | régénéré | oui |
| Surge, `Cache-Control: max-age=0, no-transform` | non | present / present | `max-age=0, no-transform` / `max-age=0, no-transform` | 302 vers /redirige/ | régénéré | non |
| WP Super Cache, réglages d'origine | oui | present / absent | `no-transform` / `max-age=3, must-revalidate` | 200, page servie | régénéré | oui |
| WP Super Cache, `wpsc_save_headers` à 1 | oui | present / absent | `no-transform` / `no-transform` | 200, page servie | régénéré | oui |
| le même, en-tête ajouté par le filtre `wpsc_known_headers` | oui | present / present | `no-transform` / `no-transform` | 200, page servie | régénéré | oui |

## Plan de site XML, seconde lecture

| Cas | `X-Banc-Php` | Marqueur du plugin | Type servi | En-têtes du plugin |
|---|---|---|---|---|
| sans extension de cache | present | absent | application/xml; charset=UTF-8 | aucun |
| Cache Enabler | present | absent | application/xml; charset=UTF-8 | aucun |
| Surge | present | absent | application/xml; charset=UTF-8 | {"x-cache": ["hit"]} |
| Surge, `Cache-Control: max-age=0, no-transform` | present | absent | application/xml; charset=UTF-8 | {"x-cache": ["bypass"]} |
| WP Super Cache, réglages d'origine | absent | absent | application/xml; charset=UTF-8 | aucun |
| WP Super Cache, `wpsc_save_headers` à 1 | absent | absent | application/xml; charset=UTF-8 | aucun |
| le même, en-tête ajouté par le filtre `wpsc_known_headers` | present | absent | application/xml; charset=UTF-8 | aucun |

## Formulaire de WP Super Cache, installation neuve

Envoi du formulaire « Easy » : statut 200. Cases et boutons de l'onglet « Advanced », avant puis après cette activation :

| Champ | Valeur | Avant | Après |
|---|---|---|---|
| `wp_cache_enabled` | `1` | non coché | coché |
| `wp_cache_mod_rewrite` | `0` | coché | coché |
| `wp_cache_mod_rewrite` | `1` | non coché | non coché |
| `wp_cache_not_logged_in` | `0` | coché | non coché |
| `wp_cache_not_logged_in` | `1` | non coché | non coché |
| `wp_cache_not_logged_in` | `2` | non coché | coché |
| `wp_cache_no_cache_for_get` | `1` | non coché | non coché |
| `cache_compression` | `1` | non coché | non coché |
| `cache_rebuild_files` | `1` | coché | coché |
| `wpsc_save_headers` | `1` | non coché | non coché |
| `wp_supercache_304` | `1` | non coché | non coché |
| `wp_cache_make_known_anon` | `1` | non coché | non coché |
| `wp_cache_mfunc_enabled` | `1` | non coché | non coché |
| `wp_cache_mobile_enabled` | `1` | non coché | non coché |
| `wp_cache_disable_utf8` | `1` | non coché | non coché |
| `wp_cache_clear_on_post_edit` | `1` | non coché | non coché |
| `wp_cache_front_page_checks` | `1` | non coché | non coché |
| `wp_cache_refresh_single_only` | `1` | non coché | non coché |
| `wp_supercache_cache_list` | `1` | non coché | non coché |
| `wp_cache_mutex_disabled` | `0` | non coché | non coché |
| `wp_super_cache_late_init` | `1` | non coché | non coché |
| `cache_schedule_type` | `interval` | coché | coché |
| `cache_schedule_type` | `time` | non coché | non coché |
| `cache_gc_email_me` | `None` | non coché | non coché |
| `wp_cache_pages[single]` | `1` | non coché | non coché |
| `wp_cache_pages[pages]` | `1` | non coché | non coché |
| `wp_cache_pages[frontpage]` | `1` | non coché | non coché |
| `wp_cache_pages[home]` | `1` | non coché | non coché |
| `wp_cache_pages[archives]` | `1` | non coché | non coché |
| `wp_cache_pages[tag]` | `1` | non coché | non coché |
| `wp_cache_pages[category]` | `1` | non coché | non coché |
| `wp_cache_pages[feed]` | `1` | non coché | non coché |
| `wp_cache_pages[search]` | `1` | non coché | non coché |
| `wp_cache_pages[author]` | `1` | non coché | non coché |
| `wpsc_ignore_tracking_parameters` | `1` | non coché | non coché |

Fichier de configuration après activation :

```
16:$cache_enabled = true;
17:$super_cache_enabled = true;
18:$cache_max_time = 1800;
80:$wp_cache_not_logged_in = 2;
88:$wp_cache_mod_rewrite = 0;
105:$wpsc_save_headers = 0;
```

## Fichiers en cache avant et après l'enregistrement de l'article `un` (réglages d'origine, dans la durée de vie)

| Fichier | Après l'enregistrement |
|---|---|
| `supercache/banc.test/deux/index.html` | conservé |
| `supercache/banc.test/index.html` | supprimé |
| `supercache/banc.test/un/index.html` | supprimé |
| `supercache/banc.test/un/meta-wp-cache-14a14a50e968958a083299f95dabd233.php` | supprimé |
| `supercache/banc.test/un/wp-cache-14a14a50e968958a083299f95dabd233.php` | supprimé |
| `supercache/banc.test/wp-sitemap.xml/meta-wp-cache-a5542fdbbbbd031a0bfc591a56461aca.php` | supprimé |
| `supercache/banc.test/wp-sitemap.xml/wp-cache-a5542fdbbbbd031a0bfc591a56461aca.php` | supprimé |
| `supercache/index.html` | conservé |

## Feuille mise en ligne par le cœur (`wp_maybe_inline_styles()`)

| Cas | `<link>` | Règle en ligne | Filtres appelés |
|---|---|---|---|
| sans path | 1 | 0 | src:1 tag:1 |
| avec path | 0 | 1 | src:0 tag:0 |
| sans path, filtre qui la retire | 0 | 0 | src:1 tag:0 |
| avec path, filtre qui la retire | 0 | 1 | src:0 tag:0 |
