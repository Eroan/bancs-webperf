# Protocole : ce que produisent next/image, next/script et next/link

## Question

Pour chaque réglage documenté des composants intégrés de Next.js (App Router), que contient le HTML servi, quelle
ressource le navigateur demande-t-il, avec quelle priorité, et combien de requêtes un écran de liens déclenche-t-il ?

## Montage

- `app-next/` : une page par réglage, `next build` puis `next start`. Deux constructions : `partiel` (Cache Components et
  Partial Prefetching activés) et `ancien` (ni l'un ni l'autre). Seule différence de code : la fonction `lire()` des fiches
  produit porte `"use cache"` dans la première.
- Un relais local sert l'application et retarde de 300 ms les réponses de `/_next/image` et des scripts `/ext-*.js`
  (sans ce délai, une image locale se termine avant la mise en page et sa priorité finale ne se lit pas).
- Chrome stable par Playwright, sans fenêtre, contexte neuf par chargement. Images : 1 280 × 800 en densité 1, puis
  412 × 915 en densité 2,625 avec `isMobile`. Image dans un bloc de 600 × 300 px, visible au premier écran.
- Liens : 20 liens visibles vers 20 adresses de la même route `/produit/[id]`.
- Une passe d'échauffement non enregistrée (l'optimiseur encode chaque variante à la première demande).

## Attendus, écrits avant la série (documentation Next.js 16.5)

| Cas | Attendu |
|---|---|
| `img-defaut` | `srcset` en `1x`/`2x`, `loading="lazy"`, aucun préchargement |
| `img-sizes` | `srcset` en largeurs, `sizes` recopié |
| `img-fill` | `sizes` valant tout l'écran, `srcset` limité à `deviceSizes` |
| `img-high` | `fetchpriority="high"` sans retrait de `loading="lazy"` |
| `img-preload` | `<link rel="preload" as="image">` sans `fetchpriority` |
| `img-preload-high` | `fetchpriority="high"` sur le lien et sur l'image |
| `script-avant` | dans le HTML servi, exécuté avant `DOMContentLoaded` (démenti par le pilote, voir ci-dessous) |
| `script-defaut` | exécuté après l'hydratation |
| `script-repos` | demandé après `load` |
| `liens-false` | aucune requête de préchargement |
| `liens-true` | le contenu des fiches est dans les réponses préchargées |
| `liens-defaut`, `partiel` | moins de requêtes que de liens (coquille partagée) |

Témoins : `liens-false` à 0 requête, `script-repos` demandé après `load`, `img-defaut` sans préchargement. Un témoin en
échec arrête la publication. Aucune durée n'est publiée comme performance : les instants ne servent qu'à l'ordre.

## Écart relevé au passage pilote, avant la série

`script-avant` : le HTML servi porte un préchargement et une entrée `self.__next_s`, pas de balise `<script src>`. Le script
est chargé par le code de Next.js, après `DOMContentLoaded`. La série relève donc en plus l'instant où le DOM de la page
porte les clés internes de React (hydratation), pour dire si le script passe avant elle et si elle l'attend.
