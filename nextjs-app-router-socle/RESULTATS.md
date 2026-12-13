# Résultats : socle JavaScript et charge RSC d'une application Next.js App Router

Série `serie-p3.json` du 2026-12-13, 3 passage(s), Next.js 16.5.1 (Turbopack), React 19.3.0, marked 18.4.1, Cache Components et Partial Prefetching activés, `next build` puis `next start` ; Chrome 159.0.8154.58 par Playwright 1.65.0.

Témoins : conformes. Chaque valeur est identique d'un passage à l'autre.

## Poids par page (octets, puis Ko de 1 000 octets)

| Page | JS transféré (gzip) | JS décodé | HTML décodé | HTML transféré | Charge RSC en ligne |
|---|---|---|---|---|---|
| `statique` : texte seul, aucun composant client | 137291 o, soit 137,3 Ko (6 fichiers) | 460594 o, soit 460,6 Ko | 5599 o, soit 5,6 Ko | 1815 o, soit 1,8 Ko | 4235 o, soit 4,2 Ko |
| `ilot` : un bouton en composant client | 137670 o, soit 137,7 Ko (7 fichiers) | 460973 o, soit 461,0 Ko | 5980 o, soit 6,0 Ko | 1893 o, soit 1,9 Ko | 4493 o, soit 4,5 Ko |
| `serveur` : Markdown rendu par un composant serveur (`marked`) | 137291 o, soit 137,3 Ko (6 fichiers) | 460594 o, soit 460,6 Ko | 23832 o, soit 23,8 Ko | 2605 o, soit 2,6 Ko | 14996 o, soit 15,0 Ko |
| `client` : même rendu dans un composant client | 154560 o, soit 154,6 Ko (7 fichiers) | 518032 o, soit 518,0 Ko | 19261 o, soit 19,3 Ko | 2586 o, soit 2,6 Ko | 10356 o, soit 10,4 Ko |
| `props-serveur` : 500 articles rendus par un composant serveur | 137291 o, soit 137,3 Ko (6 fichiers) | 460594 o, soit 460,6 Ko | 91435 o, soit 91,4 Ko | 9783 o, soit 9,8 Ko | 58980 o, soit 59,0 Ko |
| `props-client` : 500 articles en props d'un composant client | 137658 o, soit 137,7 Ko (7 fichiers) | 460961 o, soit 461,0 Ko | 175168 o, soit 175,2 Ko | 7372 o, soit 7,4 Ko | 142814 o, soit 142,8 Ko |
| `image` : deux images `next/image` | 143039 o, soit 143,0 Ko (7 fichiers) | 476112 o, soit 476,1 Ko | 9665 o, soit 9,7 Ko | 2938 o, soit 2,9 Ko | 5752 o, soit 5,8 Ko |
| `police` : police `next/font/google` (Geist) | 137291 o, soit 137,3 Ko (6 fichiers) | 460594 o, soit 460,6 Ko | 6119 o, soit 6,1 Ko | 1997 o, soit 2,0 Ko | 4633 o, soit 4,6 Ko |

## Écarts calculés

- Socle (page `statique`) : 137,3 Ko gzip, 460,6 Ko décodés.
- `marked` dans un composant client plutôt que serveur : 17,3 Ko gzip de plus (57,4 Ko décodés).
- Un bouton en composant client : 379 octets gzip de plus que le socle.
- 500 articles en props : charge RSC de 142,8 Ko contre 59,0 Ko rendus côté serveur ; HTML transféré 7,4 Ko contre 9,8 Ko.

## En-têtes de la réponse HTML et balisage

| Page | Cache-Control | x-nextjs-cache | Link | Préchargements du `<head>` après chargement | Police préchargée en balise dans le HTML servi |
|---|---|---|---|---|---|
| `statique` | s-maxage=31536000 | HIT | absent | script fetchpriority=low | non |
| `ilot` | s-maxage=31536000 | HIT | absent | script fetchpriority=low | non |
| `serveur` | s-maxage=31536000 | HIT | absent | script fetchpriority=low | non |
| `client` | s-maxage=31536000 | HIT | absent | script fetchpriority=low | non |
| `props-serveur` | s-maxage=31536000 | HIT | absent | script fetchpriority=low | non |
| `props-client` | s-maxage=31536000 | HIT | absent | script fetchpriority=low | non |
| `image` | s-maxage=31536000 | HIT | absent | image imagesrcset ; script fetchpriority=low | non |
| `police` | s-maxage=31536000 | HIT | <…>; rel=preload; as="font"; crossorigin=""; type="font/woff2" | script fetchpriority=low ; font | non |

## next/image (page `image`)

- « Visuel principal » : `sizes` (max-width: 768px) 100vw, 50vw ; `srcset` 384w 640w 750w 828w 1080w 1200w 1920w 2048w 3840w ; `loading` absent ; `fetchpriority` absent.
- « Visuel secondaire » : `sizes` absent ; `srcset` 1x 2x ; `loading` lazy ; `fetchpriority` absent.
- Préchargement de l'image en balise dans le HTML servi : oui.

## next/font (page `police`)

- `@font-face { font-family: "Geist Fallback";  ascent-override: 95.94%; descent-override: 28.16%; line-gap-override: 0%; size-adjust: 104.76%; }`
