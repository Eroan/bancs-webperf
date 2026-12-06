# Résultats : boucle de requêtes du Mini-Cart sur panier et commande, WooCommerce 11.2.1 contre 11.3.1

Série `serie-2026-12-06T18-26`. Protocole : `PROTOCOLE.md`. Images : wordpress:7.1.5-php8.4-apache wordpress@sha256:7aa67f566e296026d1c318fd052d8d32dca54382cf834a8083c147a5ecc53f23; mariadb:11.8 mariadb@sha256:f16d7a344413e519dff518f27bdb221388f84b0d274c97c4fb5f2cb0dc1b34fa; wordpress:cli-php8.4 wordpress@sha256:c33cbd5fa6508a6515c57d6851edf15c3bf54583d41bb32c79190d2bf269534a.

## WooCommerce 11.2.1

2026-12-06, HeadlessChrome/159.0.8154.59 (sans affichage), 3 passages, pages ouvertes 40 s, navigateur et profil neufs à chaque passage (charge au départ : inactivité médiane 85.4 %). Installation relevée : WooCommerce 11.2.1, pages `cart` et `checkout`, WordPress 7.1.5, Twenty Twenty-Five 1.5, option `woocommerce_hooked_blocks_version` = 11.2.1, `woocommerce_coming_soon` = no.

| Page | Document | Mini-Cart dans le HTML | Requêtes `undefinedwc/…` (statuts) | Intervalle doublé d'une requête à l'autre | Délai de relance doublé à chaque échec | Modules `mini-cart` chargés | `restUrl` posé |
|---|---|---|---|---|---|---|---|
| /cart/ (passage 1) | 200 | oui | 6 (404) | non | oui | 1 | non |
| /checkout/ (passage 1) | 200 | oui | 6 (404) | non | oui | 1 | non |
| /cart/ (passage 2) | 200 | oui | 6 (404) | non | oui | 1 | non |
| /checkout/ (passage 2) | 200 | oui | 6 (404) | non | oui | 1 | non |
| /cart/ (passage 3) | 200 | oui | 6 (404) | non | oui | 1 | non |
| /checkout/ (passage 3) | 200 | oui | 6 (404) | non | oui | 1 | non |

Premier passage, `/cart/` : instants des requêtes `undefinedwc/…` (s depuis la réponse du document) : 0.2, 0.6, 3.3, 6.7, 15.4, 30.8 ; autres requêtes `store/v1` : 0.6 s 207 /wp-json/wc/store/v1/batch.

## WooCommerce 11.3.1

2026-12-06, HeadlessChrome/159.0.8154.59 (sans affichage), 3 passages, pages ouvertes 40 s, navigateur et profil neufs à chaque passage (charge au départ : inactivité médiane 85.4 %). Installation relevée : WooCommerce 11.3.1, pages `cart` et `checkout`, WordPress 7.1.5, Twenty Twenty-Five 1.5, option `woocommerce_hooked_blocks_version` = 11.3.1, `woocommerce_coming_soon` = no.

| Page | Document | Mini-Cart dans le HTML | Requêtes `undefinedwc/…` (statuts) | Intervalle doublé d'une requête à l'autre | Délai de relance doublé à chaque échec | Modules `mini-cart` chargés | `restUrl` posé |
|---|---|---|---|---|---|---|---|
| /cart/ (passage 1) | 200 | oui | 0 (—) | non | non | 0 | non |
| /checkout/ (passage 1) | 200 | oui | 0 (—) | non | non | 0 | non |
| /cart/ (passage 2) | 200 | oui | 0 (—) | non | non | 0 | non |
| /checkout/ (passage 2) | 200 | oui | 0 (—) | non | non | 0 | non |
| /cart/ (passage 3) | 200 | oui | 0 (—) | non | non | 0 | non |
| /checkout/ (passage 3) | 200 | oui | 0 (—) | non | non | 0 | non |

Premier passage, `/cart/` : instants des requêtes `undefinedwc/…` (s depuis la réponse du document) : aucune ; autres requêtes `store/v1` : aucune.

## Verdicts

| Cas | Conforme |
|---|---|
| Témoin tel qu'écrit avant la série : 11.2.1 reproduit la boucle (5 requêtes ou plus en échec, intervalle doublé d'une requête à l'autre), panier et commande | 0/3 |
| Témoin, critère d'intervalle corrigé après la série (PROTOCOLE.md, Écarts) : 5 requêtes ou plus en échec, délai de relance doublé à chaque échec (3, 6, 12, 24 s), panier et commande | 3/3 |
| Témoin : document en 200 et Mini-Cart dans le HTML, les deux versions | 6/6 |
| 11.2.1 : module `mini-cart` chargé sur panier et commande | 3/3 |
| 11.3.1 : aucune requête `undefinedwc/…` | 3/3 |
| 11.3.1 : aucun module `mini-cart` sur panier et commande | 3/3 |
