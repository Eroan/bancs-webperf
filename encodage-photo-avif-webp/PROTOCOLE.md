# Encoder une photo avant import : quelle qualité pour AVIF et WebP, 4:2:0 ou 4:4:4

## Question

Quelle valeur de qualité donne, pour chaque encodeur en ligne de commande, une photo au niveau « haute qualité » de SSIMULACRA2 (70), et combien pèse-t-elle ? Que coûte le 4:4:4, sur une photo et sur un visuel à texte coloré ?

## Montage

- Huit photos du jeu Kodak (768 × 512, PNG sans perte, r0k.us/graphics/kodak, publiées pour un usage sans restriction), non recopiées ici : `run.py` les télécharge.
- Un visuel synthétique : texte et filets rouges et bleus sur aplats (`run.py`), cas où le sous-échantillonnage de la couleur se voit.
- avifenc 1.4.2 (aom 3.15.3, vitesse par défaut, 6), cwebp 1.6.0 (`-m 6`), sharp (version imprimée), Pillow (version imprimée) pour le JPEG témoin, `ssimulacra2` de Homebrew sur les fichiers redécodés en PNG.
- Un passage : les encodeurs sont déterministes à options égales ; aucune durée n'est mesurée.

## Limites

Photos de 768 × 512 : à plus grande taille, le poids par pixel baisse et le niveau perçu change avec la densité de l'écran. SSIMULACRA2 est une estimation, l'œil tranche sur les visages et les dégradés.
