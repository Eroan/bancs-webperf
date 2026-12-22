# Extensions multilingues WordPress : ce que chacune ajoute à une page publique

Écrit le 2026-12-22, avant les mesures.

## Questions

1. Combien de feuilles et de scripts (octets transférés) une extension multilingue ajoute-t-elle à une page publique,
   dans la langue par défaut et dans la seconde langue ?
2. Combien de requêtes SQL de plus que le témoin, sans cache d'objets ?
3. Un premier GET anonyme reçoit-il un `Set-Cookie`, qui empêche la mise en cache de la page chez beaucoup de caches ?
4. La seconde langue a-t-elle une adresse propre, un attribut `lang` juste et des `hreflang` dans le HTML servi ?
5. Où vont les traductions : articles, tables propres, service distant ?

## Montage

- WordPress 7.2, PHP 8.4, MariaDB 11.4, thème GeneratePress, réglages d'une installation neuve, une seule extension
  active à la fois, sur une base remise à l'état initial entre deux extensions (export et import SQL).
- Contenu : une page d'accueil statique, 20 articles de cinq paragraphes, un menu de trois entrées. Langue par
  défaut : anglais ; seconde langue : français, texte traduit fourni par le banc.
- Extensions gratuites de wordpress.org : Polylang, TranslatePress, GTranslate. WPML et MultilingualPress sont payantes,
  Weglot exige un compte : lues dans leur documentation, non mesurées.
- Sélecteur de langue présent dans chaque cas : élément de menu (Polylang), sélecteur flottant par défaut
  (TranslatePress), widget par défaut (GTranslate).
- Mesure : Chromium headless par Playwright, 412 × 823 px, trois passages par page, Resource Timing pour les octets,
  extension `mu/banc.php` pour les requêtes SQL et la durée de génération en pied de page.

## Limites connues

Petit site : le coût SQL d'une grosse boutique ou de milliers de chaînes n'est pas couvert. Durées de génération sur un
poste de travail, à lire comme un ordre. Les services distants sont mesurés tels que servis le jour du banc.

## Écarts au protocole

- Navigateur : Chromium de Playwright, build 1248 (Chrome 156.0.8078.4).
- Deux passages au lieu d'un : témoin et Polylang sur un site, TranslatePress et GTranslate sur un autre, même image et
  même contenu, faute de place dans la file des bancs du poste. Le témoin n'a donc été mesuré que sur le premier.
- D'autres essais tournaient en même temps sur la machine : les durées PHP ne servent qu'à l'ordre de grandeur, les
  requêtes SQL et les octets n'en dépendent pas.
- TranslatePress : les traductions ont été écrites par le banc dans ses tables (dictionnaire), pas saisies dans son éditeur.
- Polylang, accueil français : `/fr/` redirige (301) vers `/fr/home-fr/`, réglage par défaut avec une page d'accueil statique ; les
  requêtes SQL affichées sur cette ligne sont celles de la page d'arrivée, `Set-Cookie` et `hreflang` ceux de la redirection.
