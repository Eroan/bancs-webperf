# Extensions SEO de WordPress : où sont les données, quels filtres agissent

Question : pour Yoast SEO, Rank Math, All in One SEO, SEOPress et The SEO Framework, une valeur écrite directement par WP-CLI dans la clé lue dans le code change-t-elle la page, et le filtre lu dans le code change-t-il la sortie ?

- Un site WordPress neuf par extension (image `wordpress:cli-php8.6`, `wp server`, MariaDB 11.4 en mémoire), extension en version épinglée, réglages par défaut, aucun assistant de configuration suivi.
- Pages A (titre, description, canonique écrits), N (noindex écrit), C (témoin des filtres). Chaque page est lue avant, après, avec les filtres de `b/filtres.php`, puis extension désactivée.
- AIOSEO : les métas `_aioseo_*` d’abord, la table `aioseo_posts` ensuite, par le modèle de l’extension.
- `synthese.py` relit le HTML brut et écrit `RESULTATS.md`.

- Le filtre robots passe seul, dans un second passage : un noindex retire la canonique et sort la page du plan de site, ce qui masquerait les autres filtres.
- Rank Math : page lue une fois juste après activation, puis l’option `rank_math_registration_skip` est posée (équivalent du bouton « passer » de l’assistant) ; son plan de site est lu avant et après vidage de son cache.
- SEOPress : le graphe unique est allumé par `seopress_schemas_graph_enabled` pour le passage des filtres.

Limites : version gratuite seulement, page simple seulement (ni rubrique, ni produit), aucune mesure de durée.
Rejouer : `bash run.sh`.
