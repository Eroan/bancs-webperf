# Protocole : première image retenue sous Lighthouse sans fenêtre

Écrit le 2026-12-31, avant la série, après deux essais courts dont les chiffres ne sont pas publiés.

**Promesse jugée.** Le ticket GoogleChrome/lighthouse 17148 affirme que, sans fenêtre, Chrome retient parfois la première
image d'une page d'une ou deux secondes entières, et que deux changements suppriment le défaut : Chrome 158 (commit
187751477c, position 1723980, entre la branche 157 en 1717349 et la branche 158 en 1727472) et chrome-launcher 1.2.3,
qui ne coupe plus `RenderDocument`. Le banc vérifie que chacun suffit seul, sur ce Mac.

## Montage

- Lighthouse 13.6.0 dans tous les cas : le calcul du score ne change pas d'un cas à l'autre. Mobile simulé, catégorie
  performance seule, un Chrome neuf par passage, `--headless=new`.
- Facteur 1 : Chrome for Testing 157.0.8103.78, 158.0.8127.107, 159.0.8154.112.
- Facteur 2 : lanceur 1.2.2 (`RenderDocument` coupé) ou 1.2.3 (laissé actif). `un.mjs` lit les drapeaux du lanceur et
  s'arrête s'ils ne sont pas ceux attendus.
- Cinq cas : 157/1.2.2, 157/1.2.3, 158/1.2.2, 158/1.2.3, 159/1.2.3. Ordre des cas tourné à chaque passage.
- Pages réelles (exception assumée à « rien ne sort de la machine ») : accueil de wordpress.org, démo publique du thème
  Shopify Horizon, accueil de developer.chrome.com. 10 passages par cas.
- Pages locales : `/css-200` (texte, feuille servie après 200 ms) et le témoin `/voile-1500` (page masquée par son propre
  script pendant 1 500 ms). 5 passages par cas.

## Critères, fixés avant la série

- **Image retenue** : première peinture de contenu observée 700 ms ou plus après `observedDomContentLoaded`.
- **Signature du ticket** : `observedLoad` inférieur au FCP observé, et FCP observé égal au LCP observé.

## Attendus

| Cas | wordpress.org | Autres pages réelles | `/css-200` | `/voile-1500` (témoin) |
|---|---|---|---|---|
| 157, lanceur 1.2.2 | retenue | parfois retenue | non retenue | « retenue » à chaque passage |
| les quatre autres | jamais retenue | jamais retenue | non retenue | « retenue » à chaque passage |

Le témoin prouve que l'instrument voit une page blanche, et que le critère seul ne distingue pas un défaut du site d'un
défaut de Chrome : seule la comparaison des cas le fait. La synthèse sort en erreur si le témoin échoue, si un cas n'a pas
son compte de passages ou si une version lue diffère de la version demandée.

## Limites

Un seul poste (macOS, sans fenêtre). PageSpeed Insights n'est pas mesuré : son passage à Chromium 158 vient du ticket.
La fréquence du défaut dépend de la page et du poste : elle ne se transpose pas.

## Lecture après la série (écrit le 2026-12-31, critères inchangés)

- wordpress.org porte le verdict : 9 passages sur 10 retenus en 157 avec le lanceur 1.2.2, 0 sur 40 ailleurs.
- Horizon : un seul passage retenu, à la limite exacte du critère (700 ms) et sans la signature (LCP observé 21 ms après
  le FCP). Il ressemble au défaut (FCP observé de 1 273 ms, contre 511 ms au plus dans les 40 passages des autres cas), sans le prouver.
- developer.chrome.com : aucun passage retenu, contre l'attendu « parfois ».
- La signature seule ne distingue rien : `/css-200`, page saine et légère, la porte à chaque passage. Il faut aussi
  l'écart avec `observedDomContentLoaded`, puis la version de Chrome.
- La première série a été refusée par la garde de repos ; celle-ci est la première à avoir tourné.
