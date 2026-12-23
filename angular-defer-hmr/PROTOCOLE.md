# Protocole : `@defer` d'Angular sous rechargement à chaud (HMR)

## Question

La documentation d'Angular 22.3 dit que, rechargement à chaud actif, les fichiers des blocs `@defer` sont tous chargés d'emblée et que les
déclencheurs sont ignorés. Un relevé du 2026-11-07 sur la 22.2.5 voyait les déclencheurs rester actifs. Et en 22.3.4 ?

## Montage

- Application créée par `ng new` (`@angular/cli` 22.3.2, Angular 22.3.4), quatre composants autonomes, un bloc `@defer` par déclencheur :
  `on timer(1500ms)`, `on idle`, `on interaction`, `on hover`, chacun avec un `@placeholder`. Sources dans `app/`.
- `ng serve` trois fois : `--hmr`, `--no-hmr`, sans option (défaut). Chrome stable sans tête, cinq passages.

## Relevés

- Blocs affichés 0,3 s après l'affichage du titre, puis après 2,2 s de plus sans geste, puis après un clic et un survol.
- Fichier qui porte le code de chaque composant (marqueur texte dans son gabarit) : principal, séparé, ou non reçu.
- Avertissement `NG0751` dans la console. Témoin : sans HMR, au moins un fichier séparé.
