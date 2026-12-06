# Protocole : la boucle de requêtes du Mini-Cart sur les pages panier et commande est-elle corrigée en WooCommerce 11.3 ?

Écrit le 2026-12-06, avant la série. Banc précédent non publié : 2026-10-17, WooCommerce 11.2.1, WordPress 7.1.3,
Twenty Twenty-Five 1.5, Chrome 155 (requêtes à 0,2 s, 0,6 s, 3,3 s, 6,7 s, 15,4 s et 30,8 s sur une page panier laissée
ouverte 40 s), repris dans la fiche du wiki `woocommerce-panier-et-commande-lents-diagnostic`.

## Question

Sur les pages panier et commande, le bloc Mini-Cart de l'en-tête ne pose pas l'état `restUrl` de l'Interactivity API,
mais son module se charge quand même : le magasin `woocommerce` du panier appelle alors
`<page>/undefinedwc/store/v1/cart`, en échec, et relance à intervalle doublé (issue woocommerce#68484). La PR
woocommerce#66951 (jalon 11.3.0) retire le chargement du module sur ces pages et ajoute une garde sur `restUrl`. Sous
WooCommerce 11.3.1 (version courante, 2026-11-19), la boucle a-t-elle disparu, toutes choses égales par ailleurs ?

## Montage

- Docker, conteneurs préfixés `banc-wcmc-` sur un réseau dédié, supprimés à la fin de chaque version :
  `wordpress:7.1.5-php8.4-apache`, `mariadb:11.8`, `wordpress:cli-php8.4` (images déjà présentes sur le poste).
- Pour chaque version (11.2.1 puis 11.3.1, archives de wordpress.org, empreintes dans `vendor/SHA256SUMS-woocommerce`) :
  installation neuve de WordPress (`wp core install`), thème Twenty Twenty-Five livré avec l'image, WooCommerce installé
  depuis l'archive puis activé, `WC_Install::install()` lancé pour créer les pages ; un produit simple publié.
- `banc.mjs` : `chrome-headless-shell` 159.0.8154.59 (Chrome for Testing, `vendor/recuperer-chrome.sh`), navigateur et
  profil neufs à chaque passage ; ouvre `/cart/` puis `/checkout/`, chacune laissée ouverte 40 s ; relève chaque
  réponse dont l'URL contient `store/v1` (instant depuis la navigation, statut, méthode, chemin), les modules et
  préchargements de module dont l'URL contient `mini-cart`, et la présence de `restUrl` dans l'état `woocommerce` de
  l'Interactivity API. 3 passages par version.
- Banc de verdicts : charge relevée au départ, pas gardée. Port remplacé par `<port>` dans le brut. `synthese.py`
  imprime `RESULTATS.md`.

## Attendus (écrits avant la série)

| Version | Requêtes vers `…/undefinedwc/store/v1/cart` en 40 s | Intervalle | Module `mini-cart` sur panier et commande |
|---|---|---|---|
| 11.2.1 | 5 ou plus, en échec | doublé d'une requête à l'autre | chargé |
| 11.3.1 | 0 | sans objet | absent |

## Témoins

- 11.2.1 reproduit la boucle (sans quoi le montage ne place pas le Mini-Cart dans l'en-tête et le verdict de 11.3.1 ne
  vaudrait rien).
- Pages panier et commande servies en 200, en-tête contenant le bloc Mini-Cart (`wc-block-mini-cart` dans le HTML).

## Limites

- Un thème (Twenty Twenty-Five), des pages panier et commande en blocs ; un thème classique qui place le bloc Mini-Cart
  dans son en-tête n'est pas testé.
- Panier vide.

## Écarts

- **Série `serie-2026-12-06T18-15-temoins-en-echec`** (gardée) : témoins en échec, Mini-Cart absent du HTML des deux
  versions, aucune requête `undefinedwc/…` en 11.2.1. Cause lue dans le code de 11.2.1 : le Mini-Cart n'est accroché à
  la navigation de l'en-tête (`BlockHooksTrait`) que si l'option `woocommerce_hooked_blocks_version` existe ; une
  installation neuve la pose par l'action `woocommerce_newly_installed`, déclenchée par `WC_Install::newly_installed()`
  sur `admin_init`, donc à la première visite de l'administration, que l'installation par wp-cli ne fait jamais. Même
  mécanique en 11.3.1.
- **Correction du montage, avant la série suivante** : après `WC_Install::install()`, `run.sh` appelle
  `WC_Install::newly_installed()` (ce que ferait la première visite de l'administration) ; cette action pose aussi le
  mode « bientôt disponible » réservé aux pages de la boutique (`woocommerce_coming_soon` = `yes`), qui masquerait panier
  et commande aux visiteurs : la boutique est donc lancée (`woocommerce_coming_soon` = `no`), comme un site en
  production. Les deux options sont relevées dans `installation-<version>.txt`. `synthese.py` lit les deux formats.
- **Série `serie-2026-12-06T18-26`, critère d'intervalle** : l'attendu « intervalle doublé d'une requête à l'autre »
  ne décrit pas le code de 11.2.1. `refreshCartItems` (`cart.ts`) relance chaque échec après `refreshTimeout`, 3 s au
  départ, puis double cette valeur, partagée entre les appels ; les deux appels en échec du chargement (0,2 et 0,5 s)
  entrelacent donc leurs relances, à 3, 6, 12 puis 24 s de l'échec qui les programme (3,3 ; 6,6 ; 15,4 ; 30,7 s, mêmes
  instants que le banc du 2026-10-17). Le critère écrit avant la série reste dans `RESULTATS.md`, avec son verdict ; un
  critère corrigé après la série (la k-ième requête part 3 × 2^(k-2) s après la (k-2)-ième, à 0,5 s près) est ajouté à
  côté, signalé comme tel. Les verdicts de 11.3.1 ne dépendent pas de ce critère.
