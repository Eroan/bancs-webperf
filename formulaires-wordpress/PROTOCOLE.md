# Protocole : extensions de formulaires WordPress gratuites, poids des pages et envois dégradés

Écrit le 2026-12-22, avant la série.

## Questions

1. Que chargent Contact Form 7, WPForms Lite, Fluent Forms, Ninja Forms, Formidable Forms, Forminator et SureForms sur la
   page qui porte un formulaire de contact, et sur une page qui n'en porte pas (réglages d'une installation neuve) ?
2. Que voit le visiteur, et que garde le site, quand l'envoi est dégradé : jeton (nonce) périmé comme dans une page restée en
   cache, courriel refusé par le serveur, API REST ou `admin-ajax.php` bloqués, JavaScript absent ?
3. Quel événement le navigateur reçoit-il au succès, et à l'échec ?

## Montage

- Docker, conteneurs préfixés `edl-formulaires-multilingue-constructeurs-`, supprimés à la fin : `wordpress:7.2-php8.4-apache`,
  `mariadb:11.4` en mémoire, `wordpress:cli-php8.4`. Une seule extension active à la fois, GeneratePress en thème.
- Formulaire : nom, adresse de courriel, message. Formulaire par défaut de l'extension quand elle en crée un, sinon son
  modèle « contact » (`creer-formulaire.php`). Page `/contact/` avec son code court, page `/temoin/` sans formulaire.
- `mu/banc.php` : durée de vie du jeton (`nonce_life`), résultat de `wp_mail()` simulé sans envoi réel (`pre_wp_mail`), blocage de REST ou d'`admin-ajax.php`
  pour les visiteurs (403, comme un pare-feu), chacun par une option du banc.
- `banc.mjs` : Playwright, Chromium sans affichage, 412 × 823, contexte neuf par cas. Poids par Resource Timing (`encodedBodySize`,
  gzip d'Apache). Envoi : champs remplis au clavier, bouton du formulaire cliqué, 6 s d'attente ; attente de 4 s avant la saisie
  (extensions à délai minimal). Événements : `dispatchEvent` et `jQuery.event.trigger` enveloppés, seuls les noms hors DOM standard gardés.
- Cas : `normal`, `jeton-perime` (`nonce_life` à 4 s, envoi 10 s après le chargement), `courriel-refuse`, `rest-bloque`,
  `ajax-bloque`, `sans-js`.
- Entrées : nombre de lignes de la table (ou du type de contenu) de chaque extension avant et après.

## Attendus (écrits avant la série)

- Contact Form 7 charge script et feuille partout, les autres surtout sur la page du formulaire.
- Contact Form 7 n'enregistre rien ; WPForms Lite n'enregistre pas d'entrée consultable.
- `jeton-perime` : refus chez celles qui posent un jeton dans la page pour un visiteur, passage chez les autres.
- `rest-bloque` casse Contact Form 7 et SureForms, `ajax-bloque` les autres.
- `courriel-refuse` : seule Contact Form 7 le dit au visiteur.

## Limites

- Version gratuite, réglages par défaut, un seul passage par cas d'envoi (résultat fonctionnel, non une durée) ; poids en trois
  passages. Gravity Forms, Elementor Pro et les versions payantes ne sont pas mesurés.
- Le blocage simulé répond 403 sans page de défi.

## Écarts


- Navigateur : Chromium de Playwright, build 1248 (Chrome 156.0.8078.4).
- wp-cli exécuté dans le conteneur web, pas dans une image `cli` à part.
- Extensions réparties sur plusieurs sites neufs montés à l'identique, une ou deux par site, faute de place dans la file
  des bancs du poste ; d'autres essais tournaient en même temps. Aucune durée n'est donc publiée.
- Première série écartée : le pilote remplissait le champ piège hors écran, comme un robot. Il ignore désormais les champs
  masqués à un visiteur.
- Séries refaites après correction du pilote : WPForms (formulaire créé par script sans son identifiant dans le contenu, envoi
  refusé sans message), Formidable (tables créées seulement à la première visite de l'administration ; puis second envoi au
  texte identique refusé comme doublon : le message porte désormais le cas et l'heure), SureForms (aucun formulaire livré,
  créé par sa propre fonction), Forminator (bouton absent sans JavaScript, le pilote s'arrêtait).
- Fluent Forms : la notification du formulaire de démonstration est livrée inactive. Activée en base par le banc, elle n'a
  envoyé aucun courriel et la cause n'a pas été trouvée : le cas `courriel-refuse` ne dit donc rien pour cette extension.
- Cas ajouté : `normal-ajax` pour Formidable, dont l'envoi en AJAX est coupé par défaut.
- `jeton-perime` raccourcit la durée du nonce de WordPress. Il n'agit pas sur les jetons propres à WPForms et à SureForms,
  dont la durée se lit dans leur code.
