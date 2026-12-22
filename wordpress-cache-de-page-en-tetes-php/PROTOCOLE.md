# Protocole : ce qu'un cache de page WordPress fait des en-têtes et des redirections posés en PHP

**Questions.**
1. Un en-tête posé par WordPress (`send_headers`) est-il encore dans la réponse quand elle sort du cache de page ?
2. Une redirection décidée en PHP (`template_redirect`, selon un cookie) s'applique-t-elle encore ?
3. Dans quel état le formulaire de WP Super Cache est-il après une installation neuve ?
4. Un plan de site XML est-il mis en cache, et le marqueur HTML du plugin le montre-t-il ?
5. Quelles pages un enregistrement d'article invalide-t-il, lu avant la fin de la durée de vie ?
6. Une feuille que WordPress met en ligne (`wp_maybe_inline_styles()`) passe-t-elle encore par `style_loader_src` et `style_loader_tag` ?

**Montage.** WordPress 7.2 (image officielle, PHP 8.4, Apache), MariaDB 11.4, une extension de cache à la fois, dans sa dernière version du répertoire WordPress.org : Cache Enabler, WP Super Cache, Surge. Une extension obligatoire (`mu.php`) pose `X-Banc-Php` et `Cache-Control: no-transform` sur `send_headers` (un cas de Surge ajoute `max-age=0`), redirige vers `/redirige/` si le cookie `banc_redirige` est présent, et écrit l'instant de génération en fin de page.

**Témoins.**
- Sans extension de cache : l'instant de génération change à chaque requête, les en-têtes sont là, la redirection s'applique.
- « Servi par le cache » se juge à l'instant de génération, identique sur deux lectures, jamais au seul marqueur du plugin.
- Requêtes avec un `Accept` de navigateur et un hôte sans port (`curl --connect-to`) : Cache Enabler refuse `*/*`, et range ses réglages par hôte.

**WP Super Cache** est activé par son formulaire (session d'administration), pas par son fichier de configuration : c'est le chemin d'une mise en production. Trois états : réglages d'origine après activation, `wpsc_save_headers` à 1, puis le même avec l'en-tête maison ajouté par le filtre `wpsc_known_headers`.

Le cache de Surge est vidé avant le cas `max-age=0` : sans cela, la page gardée du cas précédent est servie avec l'ancien en-tête.

Aucune durée n'est publiée : la charge de la machine est sans effet sur les verdicts.
