# Décoder une photo sur un appareil lent : JPEG, WebP, AVIF et JPEG XL

Question : à qualité perçue égale, le décodage d'un format récent reprend-il, sur un processeur lent, le temps gagné au téléchargement ?

Photos du jeu Kodak, sans perte, téléchargées par `prepare.py` et non recopiées ici : une image de 1 536 × 1 024 assemblée de quatre photos, et douze photos de 768 × 512. Chaque format est encodé à la qualité dont la note SSIMULACRA2 est la plus proche de 70.

- **Décodage seul** : `createImageBitmap` sur un fichier déjà en mémoire, puis lecture d'un pixel ; formats tirés au sort à chaque tour. Chrome, Firefox et WebKit de Playwright, puis Chrome lancé sur les seuls cœurs économes du poste (`taskpolicy -c background`), qui ralentit tous ses processus : le bridage de DevTools ne touche que le fil principal, alors que les images se décodent ailleurs.
- **Débit d'équilibre** : octets épargnés face au JPEG, divisés par le décodage en plus. Au-delà de ce débit, le JPEG est prêt le premier.
- **Pages** : une photo de premier écran, et une galerie de 24 photos, sur nginx 1.30.9 en HTTP/2 avec `tc netem` (9 Mbit/s et 60 ms, puis 50 Mbit/s et 20 ms), Chrome aux réglages d'usine, contexte neuf, ordre tiré au sort, une requête témoin avant chaque visite.

Attentes, écrites après un passage pilote et avant la série :

1. Le JPEG se décode le plus vite, partout ; AVIF et JPEG XL sont les plus lents sur un processeur lent.
2. Sur un réseau mobile courant, l'écart de décodage reste inférieur au temps de téléchargement gagné par l'AVIF.
3. Sur les pages, à cœurs rapides, le LCP suit le poids du fichier.

Constat contraire à l'attente 1 : l'AVIF se décode plus vite que le WebP à cette taille, sur les quatre relevés ; le plus lent est le JPEG XL sur les cœurs économes et dans WebKit, le WebP dans Chrome sur les cœurs rapides et dans Firefox.

Limites : les cœurs économes d'un Mac récent ne sont pas un téléphone d'entrée de gamme ; ils donnent un rapport entre formats, pas une durée transposable. Le calcul du débit d'équilibre suppose un décodage qui commence une fois le fichier reçu. Pages non jouées sur les cœurs économes : macOS y endort aussi le réseau, et les durées ne se reproduisaient pas.

Les conteneurs de Docker Desktop échangent d'usine des paquets de 65 535 octets : `run.sh` ramène le MTU à 1 500, sans quoi la fenêtre de départ de TCP laisserait passer plusieurs centaines de Ko d'un coup.
