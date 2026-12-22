# Résultats : coût de WebGL et three.js

three 0.188.0, Chromium 156.0.8078.4

| Paquet esbuild | minifié | gzip 9 | Brotli 11 |
|---|---|---|---|
| scene | 547 Ko | 136 Ko | 113 Ko |
| scene-tout | 761 Ko | 193 Ko | 159 Ko |

- Contextes créés : 17 ; perdus : n° 1

| Images en 1 s | canevas visible | hors écran | retour à l'écran |
|---|---|---|---|
| mouvement normal, boucle nue | 60 | 60 | 60 |
| mouvement normal, boucle gardee | 59 | 0 | 60 |
| mouvement réduit, boucle nue | 60 | 60 | 60 |
| mouvement réduit, boucle gardee | 1 | 0 | 0 |

- Images dessinées au total par la boucle gardée en mouvement réduit : 2
- Candidats LCP, canevas seul : aucun ; canevas sur une image détaillée : IMG ; image SVG en aplats, seule : aucun
- Mémoire de three (géométries, textures) : avant 20, 20 ; retires 20, 20 ; disposes 0, 0
- Pixels d'un canevas de 390 × 844 : densité 1 : 0.33 millions ; densité 1.5 : 0.74 millions ; densité 2 : 1.32 millions ; densité 3 : 2.96 millions
