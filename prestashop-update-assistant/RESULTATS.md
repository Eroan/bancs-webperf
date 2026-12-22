# Résultats : mise à jour d'une boutique PrestaShop par Update Assistant 7.6.7

Série `serie-2026-12-22T11-44.txt`, boutique 8.2.6 de démonstration, PHP 8.1, MariaDB 11.4. Protocole : `PROTOCOLE.md`.

## État après chaque étape

| | départ | après la version recommandée | après le canal online | après restauration |
|---|---|---|---|---|
| version, version en base | 8.2.6 | 8.2.9 | 9.2.2 | 8.2.6 |
| version, fichiers | 8.2.6 | 8.2.9 | 9.2.2 | 8.2.6 |
| accueil | 200 | 200 | 200 | 200 |
| produit | 200 | 200 | 200 | 200 |
| maintenance | levée | levée | levée | levée |
| module maison en base | 1 ligne, actif 1 | 1 ligne, actif 0 | 1 ligne, actif 0 | 1 ligne, actif 1 |
| surcharge override/classes/Product.php | gardé | gardé | gardé | gardé |
| retouche dans themes/classic | gardé | perdu | perdu | gardé |
| retouche dans modules/ps_banner | gardé | perdu | perdu | gardé |
| thème à part themes/bancenfant | gardé | gardé | gardé | gardé |
| module maison, fichiers | gardés | gardés | gardés | gardés |

## Commandes

Durées indicatives, machine partagée.

| Commande | Code de sortie | Durée |
|---|---|---|
| `backup:create admin-banc` | 0 | 15 s |
| `update:check-requirements admin-banc` | 0 | 1 s |
| `update:start admin-banc` | 0 | 25 s |
| `update:check-requirements admin-banc --channel=online` | 0 | 1 s |
| `update:check-modules admin-banc --channel=online` | 0 | 1 s |
| `update:start admin-banc --channel=online` | 0 | 17 s |
| `backup:list admin-banc` | 0 | 0 s |
| `backup:restore admin-banc --backup=V8.2.6_20261222-124441-2e2d983d` | 0 | 4 s |

## Ce que le contrôle préalable annonce

- Retouche du gabarit `themes/classic/templates/index.tpl` : signalée.
- Retouche du gabarit `modules/ps_banner/ps_banner.tpl` : non signalée.
- Module maison : « compatibility could not be verified », classé incertain ; ses fichiers et sa ligne en base restent, il passe à l'état désactivé.
