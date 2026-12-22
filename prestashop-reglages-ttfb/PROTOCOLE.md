# Protocole : combien coûtent à PrestaShop le débogage oublié, la compilation forcée des gabarits et OPcache coupé ?

Écrit le 2026-12-22, avant la série.

## Question

Sur une boutique PrestaShop lente côté serveur, quels réglages vérifier d'abord ? On mesure le temps jusqu'au premier
octet (TTFB) de trois pages d'une même boutique en ne changeant qu'un réglage à la fois.

## Montage

- `monter.sh` : image officielle `prestashop/prestashop:8.2.6-8.1-apache` (PHP 8.1, Apache, OPcache chargé) et
  `mariadb:11.4` (`innodb_buffer_pool_size` à 512 Mo), données de démonstration françaises, fichiers dans le conteneur
  (aucun partage avec l'hôte), port lié à 127.0.0.1.
- `mesurer.py` : pour chaque variante, trois passages d'échauffement par page, puis 30 mesures par page, l'une après
  l'autre, par `curl` sans cookie (visiteur neuf), relevé de `time_starttransfer` (premier octet) et de `time_total` (page HTML
  entière : un réglage qui envoie la page par morceaux peut avancer le premier octet sans rien accélérer). Les pages sont prises à tour de rôle.
- Le témoin est mesuré au début et à la fin.
- Départ refusé si le processeur est inactif à moins de 85 % (`top`), avec attente de deux minutes au plus.

| Variante | Changement par rapport au témoin |
|---|---|
| témoin | installation d'origine : cache Smarty actif, jamais de recompilation (`PS_SMARTY_FORCE_COMPILE` = 0), débogage et profilage coupés |
| cache Smarty coupé | `PS_SMARTY_CACHE` = 0 |
| compilation forcée | `PS_SMARTY_FORCE_COMPILE` = 2 (« Forcer la compilation ») |
| mode débogage | `_PS_MODE_DEV_` à `true` |
| profilage | `_PS_DEBUG_PROFILING_` à `true` |
| OPcache coupé | `opcache.enable=0`, Apache rechargé |

## Témoin positif (ajouté le 2026-12-22, avant la première série)

`temoin-banc.php`, servi par le même Apache, dit ce que PHP voit : constantes de débogage et de profilage, cache Smarty,
`force_compile` de l'objet Smarty, OPcache actif. Lu avant et après chaque variante, il doit montrer le réglage de la variante
et lui seul ; la page d'accueil doit contenir les tableaux du profileur dans la variante « profilage » et nulle part ailleurs.
Toute mesure doit répondre 200. Un écart arrête le banc avec un code de sortie non nul.

## Attendus

Débogage, compilation forcée, profilage et OPcache coupé allongent nettement le TTFB ; l'effet du cache Smarty seul
n'est pas prédit (il ne porte que sur les blocs que les modules y mettent).

## Limites

- Catalogue de démonstration (une vingtaine de produits), un seul visiteur à la fois, pas de module tiers : les écarts
  disent l'ordre des vérifications, pas le gain attendu sur une boutique réelle.
- Conteneurs Linux sur macOS : les valeurs absolues ne se comparent pas à celles d'un hébergement.
