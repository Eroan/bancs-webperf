# WebGL et three.js : poids, contextes, boucle de rendu, LCP

Chromium sans fenêtre (rendu logiciel SwiftShader) : aucune durée de rendu publiée, seulement des comptes, des poids et des verdicts.

Attendus écrits avant le passage :

1. une scène minimale (cube, matériau standard, lumière) empaquetée par esbuild pèse plus de 100 Ko en gzip, et l'import nommé n'enlève qu'une petite part face à `import * as THREE` ;
2. au 17e contexte WebGL d'une page, Chrome perd le plus ancien ;
3. une boucle `requestAnimationFrame` continue quand le canevas est hors de l'écran ; elle s'arrête avec la garde publiée (`garde-canevas.js`) et reprend au retour ;
4. la garde dessine une seule image sous `prefers-reduced-motion` ;
5. un `<canvas>` seul ne produit aucun candidat LCP ; une image d'attente placée dessous en produit un ;
6. retirer un objet de la scène sans `dispose()` laisse géométrie et texture en mémoire (`renderer.info.memory`) ;
7. nombre de pixels d'un canevas plein écran 390 × 844 aux densités 1, 2 et 3.
