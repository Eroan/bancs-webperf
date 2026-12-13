# Protocole : socle JavaScript et charge RSC d'une application Next.js App Router

Questions :

1. Que pèse le JavaScript livré par une page de l'App Router sans aucun composant client, et qu'ajoutent un bouton
   client, une bibliothèque importée côté client plutôt que côté serveur, et un gros objet passé en props ?
2. Que pèsent le HTML et la charge RSC écrite en ligne (`self.__next_f.push`) dans chacun de ces cas ?
3. Quels en-têtes de cache porte une page prérendue servie par `next start` ? Où part le préchargement d'une police
   `next/font` (en-tête `Link`, balise du HTML servi) ? Quel balisage produit `next/image` avec et sans `sizes` ?

## Montage

- `app-next/` : application créée par `create-next-app`, réduite à huit pages. `cacheComponents: true` et
  `partialPrefetching: true`. Version de Next.js fixée dans `app-next/package.json` ; React 19.3.0 gardé d'une série à
  l'autre pour n'attribuer l'écart qu'à Next.js. L'image `app/lib/hero.jpg` est un dégradé généré (2 400 × 1 200).
- `banc.mjs` : `next start` sur un port libre (compression gzip du serveur Next), Chrome stable installé par
  Playwright 1.65.0, sans fenêtre, 1 280 × 800, un contexte neuf par page, 1 s d'attente après `load`.

## Instruments

- **Octets** : Resource Timing et Navigation Timing (`encodedBodySize`, `decodedBodySize`) pour les fichiers `.js` et
  le document ; charge RSC = somme des octets UTF-8 des scripts en ligne qui contiennent `self.__next_f`.
- **En-têtes** : ceux de la réponse du document (`Cache-Control`, `x-nextjs-cache`, `Link`).
- **HTML servi** : relu par `fetch`, sans exécution, pour distinguer une balise présente à l'envoi d'une balise
  insérée par React après coup.
- Témoin : la page `statique` doit rendre `<h1>statique</h1>` avant toute mesure ; `synthese.py` signale toute valeur
  qui varie d'un passage à l'autre.

## Limites

- Aucune durée n'est publiée (pas d'hydratation chronométrée ici) : octets et balisage seulement.
- Les octets transférés dépendent de la compression de `next start` ; derrière un CDN en Brotli, ils sont plus bas.
- Une reconstruction change les noms hachés et peut déplacer un poids de quelques octets.
- Série du 2026-10-17 (Next.js 16.4.2, même application, Chromium 156) : non publiée ici, citée dans la fiche du wiki.

## Rejouer

```bash
npm i && (cd app-next && npm i)
bash run.sh            # reconstruit app-next, puis PASSAGES=3 par défaut
```
