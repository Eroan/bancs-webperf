# Protocole : préchargeur plein écran et LCP

Questions :

1. Un préchargeur plein écran (splash) retiré après `load` repousse-t-il le LCP ? Selon qu'il recouvre un contenu déjà
   rendu, ou que le contenu est masqué par `opacity: 0`, `visibility: hidden` ou `display: none` jusqu'à son retrait.
2. Quand le script qui retire le préchargeur échoue, la page reste-t-elle sous le voile ?
3. L'extrait de console qui relève les indicateurs de chargement par classe ou `id` rend-il le préchargeur à la
   profondeur 0, son spinner à 1, et un spinner de bouton plus profond ?

## Montage

`banc.mjs` sert une page par cas : un voile `#splash.preloader` en `position: fixed` avec un spinner, un `main` qui
porte un `h1` (plus grand texte de la page), un bouton à spinner sous cinq niveaux de `div` et un `form`, un SVG dont
la classe contient `loading`. Le voile est retiré 1 500 ms après `load`, et le contenu démasqué au même instant.
Playwright 1.65.0, Chrome stable installé, Firefox et WebKit de Playwright, sans fenêtre, 800 × 600.

## Instruments

- `PerformanceObserver` de type `largest-contentful-paint` : élément de la dernière entrée, et position de son
  `startTime` par rapport à l'instant du retrait (`performance.now()` relevé dans la page). Témoin : le cas
  `recouvert` doit donner une entrée avant la sortie, sans quoi `synthese.py` sort en erreur.
- Cas `script-en-echec` : appel d'une fonction absente juste avant le retrait ; présence de `#splash` 1,5 s après
  l'instant prévu, et erreur de page relevée par le pilote.
- Relevé : l'extrait de console, exécuté tel quel pendant le splash.

## Limites

- Aucune durée n'est publiée : seulement « avant » ou « après » la sortie du préchargeur.
- WebKit de Playwright n'est pas Safari publié.
- Page d'essai minimale : le plus grand élément est un titre ; une image suivrait d'autres règles de taille.

## Rejouer

```bash
npm i && npx playwright install firefox webkit
bash run.sh            # PASSAGES=3 par défaut
```
