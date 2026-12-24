# Résultats : tampons FastCGI de nginx, fichier temporaire et visiteurs lents

Fichier produit par `synthese.py`. nginx version: nginx/1.30.9 ; PHP 8.4.28 ; page mémoire 4096 octets ; processus PHP 5. mtu 1500, qdisc netem 821c: root refcnt 11 limit 1000 delay 60ms rate 8Mbit seed 14515096208979368353.

## Une page à la fois, client local

Médianes de 200 requêtes, en millisecondes : page complète, puis premier octet entre parenthèses.

| Réglage | 50 Ko, gzip | 50 Ko, sans gzip | 200 Ko, gzip | 200 Ko, sans gzip | 800 Ko, gzip | 800 Ko, sans gzip | Fichier temporaire (50, 200, 800 Ko) |
|---|---|---|---|---|---|---|---|
| usine | 0,87 (0,77) | 0,15 (0,14) | 3,47 (1,13) | 0,21 (0,16) | 13,45 (1,27) | 0,41 (0,21) | non, non, non |
| 256 Ko | 1,37 (1,28) | 0,16 (0,15) | 3,55 (1,07) | 0,20 (0,17) | 13,46 (1,21) | 0,35 (0,22) | non, non, non |
| 1 Mo | 1,38 (1,28) | 0,15 (0,14) | 3,60 (1,08) | 0,19 (0,17) | 13,39 (1,20) | 0,35 (0,22) | non, non, non |
| sans fichier | 0,87 (0,77) | 0,15 (0,13) | 3,48 (1,13) | 0,21 (0,16) | 13,46 (1,27) | 0,41 (0,21) | non, non, non |
| sans tampon | 0,98 (0,19) | 0,18 (0,14) | 4,09 (0,21) | 0,30 (0,15) | 16,22 (0,31) | 0,74 (0,21) | non, non, non |

Octets reçus avec gzip : 21 Ko pour 50, 80 Ko pour 200, 316 Ko pour 800.

## Débit, 40 visiteurs locaux, gzip

| Réglage | 200 Ko : pages par seconde | 800 Ko : pages par seconde |
|---|---|---|
| usine | 368 et 376 | 92 et 88 |
| 256 Ko | 384 et 381 | 91 et 94 |
| 1 Mo | 382 et 382 | 92 et 92 |
| sans fichier | 373 et 375 | 88 et 88 |
| sans tampon | 318 et 319 | 78 et 79 |

Deux séries, ordre inversé.

## Vingt visiteurs lents, un visiteur rapide

### Page de 200 Ko, gzip (80 Ko sur la ligne)

| Réglage | Processus PHP occupé par une page lente (ms, médiane) | 95e centile | Visiteur rapide : médiane (ms) | 95e centile | maximum | Pages lentes servies | dont passées par un fichier temporaire | Mémoire de nginx (Mo) |
|---|---|---|---|---|---|---|---|---|
| usine | 6,4 | 16,1 | 3,6 et 3,5 | 15 et 7 | 26 et 46 | 145 et 145 | 145 et 145 | 58 et 66 |
| 256 Ko | 3,4 | 13,7 | 3,6 et 3,4 | 13 et 9 | 59 et 61 | 145 et 144 | 0 et 0 | 61 et 68 |
| 1 Mo | 3,2 | 14,7 | 3,6 et 3,5 | 9 et 7 | 32 et 48 | 144 et 145 | 0 et 0 | 60 et 66 |
| sans fichier | 0,5 | 6,8 | 869,8 et 867,5 | 1 127 et 1 145 | 1 127 et 1 145 | 155 et 155 | 0 et 0 | 58 et 64 |
| sans tampon | 4,5 | 16,2 | 3,6 et 3,6 | 7 et 14 | 24 et 42 | 140 et 140 | 0 et 0 | 57 et 65 |

### Page de 800 Ko, gzip (316 Ko sur la ligne)

| Réglage | Processus PHP occupé par une page lente (ms, médiane) | 95e centile | Visiteur rapide : médiane (ms) | 95e centile | maximum | Pages lentes servies | dont passées par un fichier temporaire | Mémoire de nginx (Mo) |
|---|---|---|---|---|---|---|---|---|
| usine | 11,5 | 29,2 | 3,5 et 3,4 | 6 et 5 | 88 et 18 | 42 et 41 | 42 et 41 | 57 et 62 |
| 256 Ko | 10,3 | 28,8 | 3,4 et 3,5 | 6 et 6 | 15 et 21 | 41 et 42 | 41 et 42 | 57 et 64 |
| 1 Mo | 8,8 | 25,8 | 3,6 et 3,7 | 7 et 8 | 16 et 36 | 41 et 41 | 0 et 0 | 63 et 65 |
| sans fichier | 1 551,0 | 1 884,1 | 3 618,6 et 3 629,8 | 4 321 et 4 064 | 4 321 et 4 064 | 52 et 51 | 0 et 0 | 64 et 65 |
| sans tampon | 1 165,0 | 1 978,6 | 3 164,5 et 3 463,4 | 4 093 et 3 541 | 4 093 et 3 541 | 50 et 50 | 0 et 0 | 64 et 66 |

### Page de 800 Ko, sans gzip (800 Ko sur la ligne)

| Réglage | Processus PHP occupé par une page lente (ms, médiane) | 95e centile | Visiteur rapide : médiane (ms) | 95e centile | maximum | Pages lentes servies | dont passées par un fichier temporaire | Mémoire de nginx (Mo) |
|---|---|---|---|---|---|---|---|---|
| usine | 2,2 | 3,4 | 3,6 et 3,4 | 6 et 8 | 15 et 15 | 20 et 20 | 20 et 20 | 64 et 63 |
| 256 Ko | 1,1 | 2,4 | 3,6 et 3,8 | 6 et 6 | 16 et 13 | 20 et 20 | 20 et 20 | 67 et 67 |
| 1 Mo | 1,2 | 2,2 | 3,7 et 3,7 | 6 et 7 | 17 et 15 | 20 et 20 | 0 et 0 | 76 et 74 |
| sans fichier | 3 704,9 | 4 343,8 | 13 069,0 et 13 086,0 | 13 069 et 13 086 | 13 069 et 13 086 | 31 et 30 | 0 et 0 | 64 et 62 |
| sans tampon | 3 975,5 | 5 352,9 | 13 720,1 et 12 706,5 | 13 720 et 12 707 | 13 720 et 12 707 | 30 et 31 | 0 et 0 | 64 et 62 |

« et » sépare les deux séries. La durée d’occupation est celle du journal d’accès de FPM : elle s’arrête à la fin du script et ne compte pas la vidange finale vers nginx, que seul le temps du visiteur rapide révèle. Mémoire : somme des processus de travail, relevée une fois pendant la charge.
