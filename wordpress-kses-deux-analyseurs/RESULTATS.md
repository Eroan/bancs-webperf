# Résultats : `wp_kses()` sous les deux analyseurs de WordPress 7.2

Relevé du 2026-12-14, WordPress 7.2, PHP 8.6.0, base 11.4.14-MariaDB-ubu2404 (images Docker `wordpress:php8.6-apache` et `wordpress:cli-php8.6`). `wp_kses( $entree, $allowedposttags )` appelé dans un WordPress installé, par `wp eval-file`. Valeur du filtre `wp_kses_force_legacy_parser` sans intervention : faux ; fonction `wp_sanitize_html_kses()` présente.

Témoins : conformes.

Un saut de ligne de l'entrée ou de la sortie est noté ⏎.

| Cas | Entrée | Analyseur par défaut | Ancien analyseur (filtre `wp_kses_force_legacy_parser`) | Sorties identiques |
|---|---|---|---|---|
| témoin : paragraphe autorisé | `<p>Bonjour</p>` | `<p>Bonjour</p>` | `<p>Bonjour</p>` | oui |
| témoin : balise script non autorisée | `Clic <script>alert(1)</script>!` | `Clic !` | `Clic alert(1)!` | non |
| entités numériques de crochets | `<p>&#91;sitemap&#93;</p>` | `<p>&#91;sitemap&#93;</p>` | `<p>&#091;sitemap&#093;</p>` | non |
| esperluette nue suivie de sect | `<code>/?preview=true&section=a</code>` | `<code>/?preview=true&sect;ion=a</code>` | `<code>/?preview=true&amp;section=a</code>` | non |
| noscript entre deux paragraphes | `<p>A</p><noscript><img src="x.png"></noscript><p>B</p>` | `<p>A</p>` | `<p>A</p><img src="x.png"><p>B</p>` | non |
| chevrons nus dans le texte | `moins de <500 € et >5 ans` | `moins de &lt;500 € et &gt;5 ans` | `moins de 5 ans` | non |
| SVG en ligne, non autorisé | `<p>A</p><svg width="10" height="10"><circle r="4"/></svg><p>B</p>` | `<p>A</p><p>B</p>` | `<p>A</p><p>B</p>` | oui |
| commentaires de blocs | `<!-- wp:paragraph {"align":"center"} -->⏎<p class="has-text-align-center">A</p>⏎<!-- /wp:paragraph -->` | `<!-- wp:paragraph {"align":"center"} -->⏎<p class="has-text-align-center">A</p>⏎<!-- /wp:paragraph -->` | `<!-- wp:paragraph {"align":"center"} -->⏎<p class="has-text-align-center">A</p>⏎<!-- /wp:paragraph -->` | oui |
| balises en capitales, attribut sans guillemets, barre finale | `<P CLASS=a>A<BR/></P>` | `<p class="a">A<br></p>` | `<P class="a">A<BR /></P>` | non |
| entrée tronquée | `<p>A</p><butto` | `<p>A</p>` | `<p>A</p>&lt;butto` | non |
| commentaire HTML malformé | `<p>A</p><!--> B --><p>C</p>` | `<p>A</p> B --&gt;<p>C</p>` | `<p>A</p><!--&gt; B --><p>C</p>` | non |
| style non autorisé | `<p>A</p><style>p{color:red}</style><p>B</p>` | `<p>A</p><p>B</p>` | `<p>A</p>p{color:red}<p>B</p>` | non |

Cas joués : 12 ; sorties identiques sous les deux analyseurs : 3 ; différentes : 9.
