# Résultats : codes courts cités par des entités, après `wp_kses_post()` puis `do_shortcode()`

Relevé du 2026-12-13, WordPress 7.2, PHP 8.6.0, base 11.4.14-MariaDB-ubu2404 (images Docker `wordpress:php8.6-apache` et `wordpress:cli-php8.6`). Code court `sitemap` enregistré pour l'essai ; `inconnu` ne l'est pas.

Témoins : conformes.

## Analyseur par défaut

| Forme écrite | Entrée | Stocké après `wp_kses_post()` | Rendu après `do_shortcode()` | Verdict |
|---|---|---|---|---|
| crochets nus (témoin : exécuté) | `<code>[sitemap]</code>` | `<code>[sitemap]</code>` | `<code>EXECUTE</code>` | exécuté |
| entité &#91; | `<code>&#91;sitemap&#93;</code>` | `<code>&#91;sitemap&#93;</code>` | `<code>&#91;sitemap&#93;</code>` | cité |
| entité &#091; | `<code>&#091;sitemap&#093;</code>` | `<code>&#91;sitemap&#93;</code>` | `<code>&#91;sitemap&#93;</code>` | cité |
| entité &lbrack; | `<code>&lbrack;sitemap&rbrack;</code>` | `<code>&lbrack;sitemap&rbrack;</code>` | `<code>&lbrack;sitemap&rbrack;</code>` | cité |
| crochets doublés | `<code>[[sitemap]]</code>` | `<code>[[sitemap]]</code>` | `<code>[sitemap]</code>` | cité |
| crochet ouvrant dans une balise (témoin : cité) | `<code><span>[</span>sitemap]</code>` | `<code><span>[</span>sitemap]</code>` | `<code><span>[</span>sitemap]</code>` | cité |
| crochets doublés, code court non enregistré | `<code>[[inconnu]]</code>` | `<code>[[inconnu]]</code>` | `<code>[[inconnu]]</code>` | cité |

## Ancien analyseur, forcé par le filtre `wp_kses_force_legacy_parser`

| Forme écrite | Entrée | Stocké après `wp_kses_post()` | Rendu après `do_shortcode()` | Verdict |
|---|---|---|---|---|
| crochets nus (témoin : exécuté) | `<code>[sitemap]</code>` | `<code>[sitemap]</code>` | `<code>EXECUTE</code>` | exécuté |
| entité &#91; | `<code>&#91;sitemap&#93;</code>` | `<code>&#091;sitemap&#093;</code>` | `<code>&#091;sitemap&#093;</code>` | cité |
| entité &#091; | `<code>&#091;sitemap&#093;</code>` | `<code>&#091;sitemap&#093;</code>` | `<code>&#091;sitemap&#093;</code>` | cité |
| entité &lbrack; | `<code>&lbrack;sitemap&rbrack;</code>` | `<code>&amp;lbrack;sitemap&amp;rbrack;</code>` | `<code>&amp;lbrack;sitemap&amp;rbrack;</code>` | cité |
| crochets doublés | `<code>[[sitemap]]</code>` | `<code>[[sitemap]]</code>` | `<code>[sitemap]</code>` | cité |
| crochet ouvrant dans une balise (témoin : cité) | `<code><span>[</span>sitemap]</code>` | `<code><span>[</span>sitemap]</code>` | `<code><span>[</span>sitemap]</code>` | cité |
| crochets doublés, code court non enregistré | `<code>[[inconnu]]</code>` | `<code>[[inconnu]]</code>` | `<code>[[inconnu]]</code>` | cité |

## Priorité de `do_shortcode`

| Filtre | Priorité |
|---|---|
| `the_content` | 11 |
| `widget_text_content` | 11 |
| `widget_block_content` | 11 |
