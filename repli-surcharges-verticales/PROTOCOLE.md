# Protocole : surcharges verticales d'un repli calibré, reprises du bureau ou tirées de la police

Question : une face de repli Android doit-elle reprendre les surcharges verticales validées sur la face de bureau
(surcharge × `size-adjust` du bureau ÷ `size-adjust` Android), ou les tirer de la police servie (métrique de la police ÷
`size-adjust` de la face) ? Laquelle des deux évite un déplacement à l'arrivée de la police ?

## Montage

- Chrome stable installé, sans fenêtre, piloté par Playwright. Polices de Fontsource (licence OFL, versions figées dans
  `package-lock.json`, non redistribuées ici) : Poppins 400 (105, 35 et 10 % de l'UPM, lus par `banc.mjs` dans la page),
  Roboto variable pour la face Android.
- Les valeurs de départ sont celles que l'API No More Font Shift publiait pour Poppins jusqu'au 2026-12-26 : Arial
  `size-adjust` 113 %, `ascent-override` 96 %, `descent-override` 34,2 %, `line-gap-override` 8,85 % ; Roboto 112,54 %,
  97,24 %, 35,78 % et 8,89 %.
- Sept jeux : ces deux faces, la face Android transposée du bureau, les deux faces tirées de la police, et pour chaque
  système `size-adjust` seul (témoin : le banc doit y voir un déplacement).
- Mesure 1 : hauteur d'une ligne à 1 000 px de corps, `line-height: normal`, sur dix lignes.
- Mesure 2 : page de 15 blocs (menu, titres, paragraphes, liste, bouton), Poppins servie après 1,5 s en
  `font-display: swap` ; position et hauteur de chaque bloc avant et après, déplacement du bloc le plus déplacé, CLS,
  nombre de blocs dont le nombre de lignes change. En `line-height: normal` et 1,5 ; 344 à 430 px pour Android, 768 à
  1 440 px pour le bureau ; deux passages.
- Le banc s'arrête si la police rendue avant l'arrivée de Poppins n'est pas le repli voulu (`CSS.getPlatformFontsForNode`).

## Limites

- Roboto est chargée par `url()` sur un Mac : aucun appareil Android, `local('Roboto')` non exercé.
- Une seule police web, une seule graisse, un seul moteur.
- Une largeur où une ligne se coupe autrement bouge pour une raison de chasse, que les surcharges verticales ne règlent
  pas : la synthèse sépare ces largeurs.
- Géométrie seulement, aucune durée : pas de garde de repos de la machine.

## Rejouer

```bash
npm ci
bash run.sh
```
