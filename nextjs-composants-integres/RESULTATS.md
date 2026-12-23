# Résultats : next/image, next/script et next/link

Série `serie-p5.json` du 2026-12-23, 5 passages, Next.js 16.5.3, React 19.3.0, Chrome 159.0.8154.113 sans fenêtre.

Témoins : conformes. Relevés identiques d'un passage à l'autre, hors octets des préchargements de liens.

## next/image : HTML servi

| Page | `srcset` | `sizes` | `loading` | `fetchpriority` | Préchargement dans le `<head>` |
|---|---|---|---|---|---|
| `img-defaut` | 1x 2x | absent | lazy | absent | aucun |
| `img-sizes` | 384w 640w 750w 828w 1080w 1200w 1920w 2048w 3840w | (max-width: 768px) 100vw, 50vw | lazy | absent | aucun |
| `img-fill` | 640w 750w 828w 1080w 1200w 1920w 2048w 3840w | 100vw | lazy | absent | aucun |
| `img-fill-sizes` | 384w 640w 750w 828w 1080w 1200w 1920w 2048w 3840w | 50vw | lazy | absent | aucun |
| `img-eager` | 1x 2x | absent | eager | absent | 1, sans `fetchpriority` |
| `img-eager-high` | 1x 2x | absent | eager | high | 1, `fetchpriority=high` |
| `img-high` | 1x 2x | absent | lazy | high | aucun |
| `img-preload` | 1x 2x | absent | absent | absent | 1, sans `fetchpriority` |
| `img-preload-high` | 1x 2x | absent | absent | high | 1, `fetchpriority=high` |

## next/image : fichier demandé (image affichée dans un bloc de 600 px)

| Page | Bureau, 1 280 px, densité 1 | Priorité initiale puis finale | Mobile, 412 px, densité 2,625 | Priorité initiale puis finale |
|---|---|---|---|---|
| `img-defaut` | `w=1200`, 6 013 octets | Low puis High | `w=3840`, 17 118 octets | Low puis High |
| `img-sizes` | `w=640`, 2 427 octets | Low puis High | `w=1200`, 6 013 octets | Low puis High |
| `img-fill` | `w=1920`, 10 832 octets | Low puis High | `w=1200`, 6 013 octets | Low puis High |
| `img-fill-sizes` | `w=640`, 2 427 octets | Low puis High | `w=640`, 2 427 octets | Low puis High |
| `img-eager` | `w=1200`, 6 013 octets | Low puis High | `w=3840`, 17 118 octets | Low puis High |
| `img-eager-high` | `w=1200`, 6 013 octets | High puis High | `w=3840`, 17 118 octets | High puis High |
| `img-high` | `w=1200`, 6 013 octets | High puis High | `w=3840`, 17 118 octets | High puis High |
| `img-preload` | `w=1200`, 6 013 octets | Low puis High | `w=3840`, 17 118 octets | Low puis High |
| `img-preload-high` | `w=1200`, 6 013 octets | High puis High | `w=3840`, 17 118 octets | High puis High |

## next/script (script servi en 300 ms)

| Page | HTML servi | Demandé après `load` | Exécuté après `DOMContentLoaded` | Page déjà hydratée à l'exécution | `load` attend le script |
|---|---|---|---|---|---|
| `script-avant` | préchargement, entrée `self.__next_s` | 0 sur 5 | 5 sur 5 | 0 sur 5 | 5 sur 5 |
| `script-defaut` | préchargement | 0 sur 5 | 5 sur 5 | 5 sur 5 | 0 sur 5 |
| `script-repos` | aucune trace du script | 5 sur 5 | 5 sur 5 | 5 sur 5 | 0 sur 5 |

## next/link : 20 liens visibles vers la même route dynamique

| Construction | Page | Requêtes de préchargement | Octets reçus (en-têtes compris) | Réponses qui portent le contenu de la fiche |
|---|---|---|---|---|
| `partiel` | `liens-defaut` | 5 | 3 921 à 3 936 | 0 |
| `partiel` | `liens-true` | 25 | 30 524 à 30 596 | 20 |
| `partiel` | `liens-false` | 0 | 0 | 0 |
| `ancien` | `liens-defaut` | 24 | 21 723 à 21 761 | 0 |
| `ancien` | `liens-true` | 24 | 28 570 à 28 628 | 20 |
| `ancien` | `liens-false` | 0 | 0 | 0 |

Avec `prefetch={false}`, le survol d'un lien n'a déclenché aucune requête, dans les deux constructions.
