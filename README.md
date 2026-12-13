# Bancs webperf

Bancs de mesure reproductibles de l'Agence Web Performance : une question de performance
web par dossier, tranchée par une mesure qu'on peut rejouer. Chaque banc porte son
protocole (écrit avant la mesure), ses scripts exacts, ses données brutes et la synthèse
qui en tire chaque chiffre.

| Banc | Question |
|---|---|
| [`report-interaction/`](report-interaction/) | Reporter les scripts à la première interaction : gain au chargement, mesure d'audience perdue, gestes différés ou perdus (jQuery, GA4, Meta Pixel, WP Rocket Delay JS, chargeur AWP) |
| [`bridage-reseau-cdp/`](bridage-reseau-cdp/) | Bridage réseau du protocole DevTools (`emulateNetworkConditions`, `emulateNetworkConditionsByRule`) : la latence retarde-t-elle le TTFB, s'ajoute-t-elle au temps du serveur ? |
| [`no-vary-search-cache/`](no-vary-search-cache/) | `No-Vary-Search` : réutilisation du cache disque selon le `Cache-Control` du HTML, URL revalidée, syntaxes appliquées par Chrome et Firefox |
| [`lighthouse-13-6/`](lighthouse-13-6/) | Lighthouse 13.5.0 contre 13.6.0 sur un même relevé : écart de FCP, LCP et score, part de chaque changement de Lantern (modèle réseau et HTTP/3, `renderBlocking`, LCP texte, modules), audits `llms-txt`, `robots-txt`, `ard-schema`, ligne de commande en lot |
| [`lighthouse-13-8/`](lighthouse-13-8/) | Lighthouse 13.6.0, 13.7.0 et 13.8.0 : même relevé (LCP image et sous-cadres dans Lantern), durée de collecte, fin de trace et décalage ou LCP tardif manqués, `llms-txt` servi en HTML, `Agentmap` et `Schemamap`, `--extra-headers` dans le rapport, `frame-title-unique` |
| [`reset-typographique/`](reset-typographique/) | Reset typographique CSS : `font-size-adjust: from-font` et bascule de police, réglages OpenType après `pyftsubset`, `text-box` sur le texte courant, jetons en `cqi`, `:heading`, `font-variation-settings` sur `*`, `font-variant-position`, limites de césure, `quotes` (Chrome, Firefox, WebKit) |
| [`images-de-fond-responsives/`](images-de-fond-responsives/) | Image de fond responsive : `image-set()`, media queries et préchargement, image téléchargée selon le DPR, une ou deux images selon la forme du préchargement, taille naturelle, requêtes de conteneur, propriétés personnalisées (Chrome, Firefox, WebKit) |
| [`composant-interactif-frameworks/`](composant-interactif-frameworks/) | Composant interactif (liste filtrable, favoris, tri) en Solid 2.0, Solid 1.9, Alpine 3.17 (rendu client et HTML serveur), React 19, Preact 11, Svelte 5, Vue 3.5 et Vapor (RC) : JavaScript livré, chargement, mémoire, durée des interactions (Chrome, processeur calibré) |
| [`dedoublonnage-declarations-css/`](dedoublonnage-declarations-css/) | Dédoublonner les déclarations CSS (UDJO, CSS Dedup) : gain après minification (Lightning CSS, cssnano, csso, clean-css), gzip et Brotli, sûreté de la cascade, règles appariées et tentatives d'appariement, recalcul de style et styles calculés d'une page Bootstrap (Chrome) |
| [`animations-thread-principal/`](animations-thread-principal/) | Une animation continue-t-elle pendant un blocage du thread principal ? CSS (`transform`, `left`, `@property`), Web Animations API, boucle `requestAnimationFrame`, GSAP 3.15 et Motion 14.14, position relevée image par image (Chrome) |
| [`minification-html-compression/`](minification-html-compression/) | Minification du HTML (projet Minifier Benchmarks, 127 pages réelles) : gain brut, après gzip 6 et Brotli 5 et 11, octets gagnés par page, éléments et texte perdus (icônes et liens vides retirés), part de `removeEmptyElements` et `removeUnusedCSS` |
| [`scripts-document-en-flux/`](scripts-document-en-flux/) | Document HTML envoyé en flux : un script `defer`, `async`, `type="module"` ou module `async` s'exécute-t-il avant la suite du document ? Report des scripts async par WebKit tant que la page n'a pas été peinte (Chrome, Firefox, WebKit) |
| [`jquery-ready-differe/`](jquery-ready-differe/) | jQuery 3 chargé en `defer` : `ready` part-il avant un script différé qui arrive tard ? Correctif `holdReady` posé à la définition de `window.jQuery` (Chrome, Firefox, WebKit) |
| [`docker-desktop-memoire-vmm/`](docker-desktop-memoire-vmm/) | Docker Desktop sous Docker VMM (4.101, Mac Apple Silicon) rend-il à l'hôte la mémoire d'un conteneur terminé ? Allocation en tmpfs et cache de pages d'un volume, mémoire résidente de la VM et `/proc/meminfo`, limites de la mémoire résidente comme instrument |
| [`client-hints-preferences/`](client-hints-preferences/) | Client hints de préférence utilisateur (`Sec-CH-Prefers-*`, `Sec-CH-Forced-Colors`) demandés par `Accept-CH` et `Critical-CH` : lesquels Chrome 159 envoie, valeur littérale, requête relancée |
| [`redirection-cross-origin-tao/`](redirection-cross-origin-tao/) | Redirection venue d'une autre origine et `Timing-Allow-Origin` : `redirectCount` et durée dans Navigation Timing sous Chrome 159, selon l'en-tête et la façon dont la navigation part (URL ouverte, page, `no-referrer`) |
| [`prestashop-isbot/`](prestashop-isbot/) | `Connection::isBot()` de PrestaShop 9.2.1 face aux agents de Lighthouse 13.7.0 et 9.6.8, aux robots et agents d'IA récents, à GTmetrix et au faux positif `none` |
| [`smarty-regex-replace-loading/`](smarty-regex-replace-loading/) | Filtre Smarty `regex_replace` qui pose `loading="lazy"` sur les images d'un bloc HTML : formes de balises, attribut déjà posé, limite d'un `>` dans une valeur (Smarty 5.9.1) |
| [`redis-docker-exposition/`](redis-docker-exposition/) | Image officielle Redis 8.12.1 sous Docker : port publié sans adresse joignable depuis le réseau, réglages en vigueur sans fichier de configuration (`protected-mode`, `bind`, mot de passe, mémoire, sauvegardes) |
| [`redis-object-cache-acl-info/`](redis-object-cache-acl-info/) | Redis Object Cache 3.0.0 et 3.0.2 avec un utilisateur ACL limité à son préfixe et privé de `INFO` : page servie ou erreur 500, cache rempli, commandes refusées (WordPress 7.1.5, Redis 8.12.1) |
| [`valkey-rdb-redis/`](valkey-rdb-redis/) | Valkey 9.2.1 démarré sur le `dump.rdb` de Redis 8.12.1, de Redis 7.2.17 et le sien : format RDB accepté ou refusé |
| [`xpath-interception-console/`](xpath-interception-console/) | Relever depuis la console le XPath qu'un SDK de placement publicitaire évalue : `document.evaluate` intercepté, `XPathEvaluator` et `createExpression` non vus, pose tardive (Chrome 159) |
| [`resource-hints-ecarts/`](resource-hints-ecarts/) | Écarts de resource hints (`preload` sans `as`, police sans `crossorigin`, module en `preload`, script `async` préchargé, `preconnect` et `dns-prefetch` inutiles) : requêtes comptées, avertissements de la console, extrait de contrôle (Chrome 159) |
| [`robots-txt-analyseurs/`](robots-txt-analyseurs/) | Analyseurs de robots.txt face à la RFC 9309 (règle la plus longue, jeton exact, fusion des groupes) : google/robotstxt, robots-parser, Protego, `urllib.robotparser` de Python 3.13.13 à 3.15.2 |
| [`plages-ip-robots-releve/`](plages-ip-robots-releve/) | Relevé daté des plages d'adresses publiées par les opérateurs de robots (OpenAI, Google, Perplexity, Apple, Amazon, Mistral, Anthropic) et contrôle DNS inverse puis direct |
| [`fonttools-table-name-defaut/`](fonttools-table-name-defaut/) | Table `name` gardée par défaut par fontTools 4.69 (identifiants 0 à 255) : octets ajoutés au woff2 d'une recette de sous-ensemble de police variable, face à `--name-IDs=0-6`, horodatage réellement figé |
| [`loaf-attribution-crossorigin-iframe/`](loaf-attribution-crossorigin-iframe/) | Long Animation Frames : fonction et position d'un script tiers sans `crossorigin`, et frame longue d'un iframe d'un autre site ou du même site, lue dans la page parente ou dans l'iframe, sites isolés ou non (Chrome 159) |
| [`chargeur-intersection-composant/`](chargeur-intersection-composant/) | Chargeur AwpIntersectionLoader (script d'un composant chargé à l'approche du viewport) : marge de 200 px, cible de 20 000 px, ordre d'exécution, nonce CSP, cible absente (Chrome 159) |
| [`uptime-kuma-alertes/`](uptime-kuma-alertes/) | Uptime Kuma 2.5.13 face à une page servie en 200 mais tronquée, une page en 500 et des battements de tâche arrêtés ou en échec : quelles sondes alertent (mot-clé de fin de document, code HTTP seul, mot-clé en tête, Push), après combien de temps, une notification par changement d'état |
| [`woocommerce-mini-cart-boucle/`](woocommerce-mini-cart-boucle/) | Boucle de requêtes `…/undefinedwc/store/v1/cart` du Mini-Cart sur les pages panier et commande : WooCommerce 11.2.1 contre 11.3.1 (PR woocommerce#66951), Twenty Twenty-Five, Chrome 159 ; série aux témoins en échec gardée |
| [`woocommerce-blocs-panier-poids/`](woocommerce-blocs-panier-poids/) | Poids JavaScript des pages panier et commande de WooCommerce 11.3.1 en blocs et en codes courts, WordPress 7.1.5 contre 7.2.0 (`wp-notices` et `wp-components`), et scripts des blocs préchargés sur les autres pages quand le panier n'est pas vide (Storefront, Twenty Twenty-Five, Chrome 159) ; série au préchargement compté deux fois gardée |
| [`gtm-variables-et-clics/`](gtm-variables-et-clics/) | Google Tag Manager : une variable JavaScript personnalisée est-elle exécutée à chaque citation ou une fois par événement (balise HTML, déclencheurs, événements internes) ? Coût de démarrage du moteur gtm.js seul et d'un conteneur réel, coût d'un écouteur et de dix déclencheurs de clic dans le traitement du clic (Chrome 159, processeur calibré) |
| [`delegation-evenements/`](delegation-evenements/) | Délégation d'événements : ordre de propagation (capture, cible, remontée, `html` avant `document`), `stopPropagation` et `stopImmediatePropagation`, écouteur ajouté pendant l'envoi, clic annulé par un ancêtre, entrées réelles (bouton du milieu, modificateurs, Entrée et Espace sur un lien, bouton désactivé), événements qui ne remontent pas, shadow DOM, lien SVG (Chrome 159, Firefox 159, WebKit 27.2) |
| [`lcp-instant-iframe-taille-moteurs/`](lcp-instant-iframe-taille-moteurs/) | LCP selon le moteur : instant rapporté (`presentationTime` ou `paintTime`), image située dans une iframe (page parente, `web-vitals`, cadre lui-même), taille comptée et exclusions (plein viewport, fond de `body`, fond CSS, SVG, image coupée ou agrandie, entropie et CORS, paragraphe de plusieurs lignes) (Chrome 159, Firefox 159, WebKit 27.2) |
| [`icone-masque-pseudo-element/`](icone-masque-pseudo-element/) | Icône CSS posée sur `::before` par un carré `currentColor` masqué : taille dans un bouton flex, repli du masque, data-URL, fichier en 404 ou d'une autre origine sans CORS, `summary::marker`, URL relative dans une variable enregistrée ou non par `@property`, couleurs forcées (Chrome 159, Firefox 159, WebKit 27.2) |
| [`layout-force-synchrone-compteur/`](layout-force-synchrone-compteur/) | Mises en page d'une boucle qui mêle écritures et lectures géométriques et de ses deux corrections (compteur `LayoutCount`), attribution par l'API Long Animation Frames (`forcedStyleAndLayoutDuration`, champs exposés), prise en charge hors Chromium (Chrome 159, Firefox 159, WebKit 27.2) |
| [`splash-lcp-contenu-masque/`](splash-lcp-contenu-masque/) | Préchargeur plein écran retiré après `load` : LCP selon que le contenu est recouvert ou masqué (`opacity`, `visibility`, `display`), voile jamais retiré quand le script échoue, relevé des indicateurs de chargement par profondeur (Chrome 159, Firefox 159, WebKit 27.2) |
| [`nextjs-app-router-socle/`](nextjs-app-router-socle/) | Next.js App Router : JavaScript, HTML et charge RSC selon la place de la frontière client (texte seul, bouton, bibliothèque côté serveur ou client, 500 articles en props), en-têtes d'une page prérendue, `next/image` et `next/font` (Next.js 16.5.1, React 19.3.0, Chrome 159) |
| [`nginx-limit-req-robots/`](nginx-limit-req-robots/) | nginx : limitation de débit des robots nommés sur les chemins d'action (`map`, `limit_req` à 10 r/m et `burst=5 nodelay`, 429), requêtes passées et instants, navigateurs et autres chemins intacts (nginx 1.30.9 en conteneur) |

## Principes communs

- Une variable à la fois, variantes alternées, contexte de navigateur neuf à chaque passage.
- Instruments prouvés avant la série : témoin de durée connue, bridage constaté par son effet.
- Processeur bridé par **calibrage** sur l'indice de Lighthouse mesuré dans la page, jamais
  par le ×4 par défaut : sur un poste récent, ×4 donne un mobile haut de gamme.
- Durées en médiane [min, max] sur dix passages au moins ; proportions en « n/N » avec leur critère.
- Machine au repos : chaque lanceur refuse de démarrer sous charge.
- Rien ne sort de la machine : les appels de mesure vers des tiers sont interceptés.
- Code tiers non redistribuable (balises Google, Meta) : jamais dans le dépôt ; un script le
  récupère et compare son empreinte à celle de la série de référence.

## Licence

Code du dépôt : MIT (voir `LICENSE`). Le code tiers récupéré par les scripts garde sa
propre licence et n'est pas redistribué.
