# Protocole : écarts d'hydratation avec React et Vue

Questions, quand le HTML du serveur diffère de ce que le client rend :

1. Le DOM servi est-il gardé, corrigé ou reconstruit, et sur quelle étendue ?
2. Que voit-on en production (console, `onRecoverableError`) ?
3. Combien de temps l'écart ajoute-t-il à l'hydratation d'une longue page ?

## Montage

- `src/` : la même page dans les deux bibliothèques, rendue côté serveur puis hydratée : un titre, une liste de 1 500
  liens, un bouton à compteur, et un élément `#e` dont le contenu dépend de `typeof window` selon le cas.
- Cas : `temoin` (aucun écart), `texte` (texte différent), `suspense` (même écart dans une frontière `<Suspense>`,
  React), `structure` (balise différente, Vue), `supprime` (`suppressHydrationWarning` pour React,
  `data-allow-mismatch` pour Vue), `attribut` (classe différente).
- `banc.mjs` : bundles esbuild en production et en développement, Chromium par Playwright, processeur bridé quatre fois,
  un contexte neuf par passage, cas entrelacés, 15 passages en production, un en développement.

## Instruments

- **DOM gardé ou recréé** : références aux nœuds prises avant le chargement du script, comparées après l'hydratation.
- **Durée** : de l'appel d'hydratation jusqu'à l'effet du composant racine (React) ou au montage (Vue).
- **Témoin** : le bouton doit répondre au clic dans chaque cas (colonne « Bouton »).

## Limites

- Les durées se comparent d'un cas à l'autre dans une même bibliothèque, pas entre React et Vue : les deux ne découpent
  pas leur travail de la même façon et le point d'arrivée n'est pas le même.
- `onRecoverableError` est fourni au client React : il remplace l'affichage par défaut de l'erreur, d'où une console vide.
- Page synthétique, sans données ni bibliothèque de composants.

## Rejouer

```bash
npm i
CHROME=/chemin/vers/chromium node banc.mjs   # CHROME facultatif
python3 synthese.py
```
