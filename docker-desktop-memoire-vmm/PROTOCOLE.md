# Protocole : Docker Desktop sous Docker VMM rend-il à l'hôte la mémoire d'un conteneur terminé ?

Écrit le 2026-12-02, après un passage pilote par variante et avant la série.
Point de départ : l'annonce de disponibilité générale de Docker VMM (billet Docker du 2026-12-01, Docker Desktop 4.101),
qui affirme que la mémoire occupée par les conteneurs est rendue à l'hôte quand ils se terminent, et la page de
documentation « Virtual Machine Manager », qui écrit que Docker VMM « rend la mémoire inactive à l'hôte quand les
conteneurs ne sont pas actifs ». Ni l'un ni l'autre ne dit en combien de temps, ni ce qu'il advient du cache de pages.

## Question

Sur un Mac Apple Silicon, combien de mémoire le processus de la VM de Docker Desktop (Docker VMM, processus
`com.docker.sailor`) occupe-t-il sur l'hôte avant, pendant et dans les 120 s qui suivent un conteneur qui a occupé
4 Gio, selon que cette mémoire est une allocation (tmpfs) ou du cache de pages (lecture d'un fichier de volume) ?

## Variantes

| Variante | Charge du conteneur `alpine:3.24` |
|---|---|
| `tmpfs` | `dd` de 4 096 Mio dans un tmpfs de 5 Gio monté par `--tmpfs`, 5 s d'attente, sortie (mémoire partagée du noyau de la VM, libérée à la destruction du conteneur) |
| `cache-volume` | `cat` d'un fichier de 4 Gio (données aléatoires) d'un volume nommé préparé une fois, 5 s d'attente, sortie (cache de pages du noyau de la VM, que la sortie du conteneur ne libère pas) |

## Mesure

`passage.sh` : RSS du processus `com.docker.sailor` (`ps -o rss`) chaque seconde, 5 relevés avant le lancement, pendant
toute la vie du conteneur, puis 120 relevés après sa sortie (`brut/<variante>-<n>.tsv` : temps depuis le début,
phase, RSS en Kio). Second instrument, côté VM : `/proc/meminfo` (MemFree, MemAvailable, Cached, Shmem) lu par un
conteneur avant le passage, à la fin de la charge (dans le conteneur de charge) et après les 120 s
(`brut/<variante>-<n>.meminfo`).

Série (`lancer.sh`) : 10 passages par variante, ordre alterné à chaque passage, garde de repos avant chaque passage
(inactivité médiane du processeur ≥ 85 %, `top`). Machine et versions dans `brut/machine.txt`.

Chiffres publiés (`synthese.py` → `RESULTATS.md`), en médiane [min, max] sur 10 passages :
- RSS avant (moyenne des 5 relevés), pic pendant la charge, RSS à 30, 60 et 120 s après la sortie ;
- délai de retour : premier relevé après la sortie où le RSS repasse sous « RSS avant + 256 Mio » ;
- n/10 passages revenus sous ce seuil dans les 120 s ;
- côté VM : Cached et Shmem à la fin de la charge et après 120 s.

## Témoins

- Positif (l'instrument voit la mémoire de la VM) : variante `tmpfs`, pic pendant la charge supérieur d'au moins 3 Gio
  au RSS avant. Pilote : +3,2 Gio. Un passage sous ce seuil invalide la variante pour ce passage (compté à part).
- Côté VM, la charge a bien eu lieu : `tmpfs`, Shmem ≥ 4 000 000 Kio à la fin de la charge ; `cache-volume`, sortie 0
  du `cat` (le script échoue sinon).

## Pilote (2026-12-02, un passage par variante, 90 s après)

`tmpfs` : RSS 2,63 Gio avant (juste après la préparation du volume), 5,83 Gio au pic, 2,0 Gio à 20 s, 1,24 Gio à
100 s. `cache-volume` : 1,24 Gio avant, 1,35 Gio pendant, 0,52 Gio à 30 s. Lecture du pilote : la lecture du fichier
de volume ne fait presque pas monter le RSS de la VM ; d'où le second instrument côté VM, ajouté pour la série.

## Limites

- Un seul poste (Mac Studio M4 Max, 36 Gio), une seule version (Docker Desktop 4.101.0), Docker VMM seul : aucune
  comparaison avec le moteur Apple Virtualization framework, que le réglage de l'utilisateur ne permet pas de
  basculer d'un script.
- Le RSS ne compte pas la mémoire compressée ni le cache de fichiers de macOS : la lecture du fichier de volume peut
  être servie par le cache de l'hôte (`Docker.raw`) sans passer par la mémoire résidente du processus.

## Écart au protocole : série 2 (2026-12-02)

La série 1 (`lancer.sh`, `brut/serie.log`) s'est arrêtée après 6 passages par variante : la garde de repos a refusé de
continuer pendant une sauvegarde Time Machine (`backupd` à environ 140 % de processeur ; `Docker.raw` est exclu de la
sauvegarde, `tmutil isexcluded`). Dans la variante `tmpfs`, 3 passages sur 6 ont échoué au témoin positif (pic de
+1,69 à +2,71 Gio pour 4 Gio écrits, alors que la VM relevait 4,00 Gio de Shmem). Hypothèse retenue : les pages remplies
de zéros (`/dev/zero`) sont compressées par macOS, et la mémoire compressée n'entre pas dans le RSS.

Série 2 (`lancer-serie2.sh`) : variante `tmpfs-alea`, identique à `tmpfs` mais remplie depuis `/dev/urandom`
(données incompressibles), 10 passages ; `cache-volume` complétée de 4 passages (07 à 10), alternés avec les 4 premiers
passages de `tmpfs-alea`. Les passages `tmpfs` de la série 1 restent dans `brut/` et dans la synthèse, présentés à part.
Machine et versions de la série 2 dans `brut/machine-serie2.txt`.

Première tentative de série 2 arrêtée avant tout passage : le Resource Saver avait arrêté la VM pendant l'attente de la
garde (journal `com.docker.backend.log`, « backend.idle stopping VM » à 14:14 UTC), et `passage.sh` ne trouvait plus le
processus. Depuis, chaque passage lance d'abord un conteneur vide qui réveille la VM, puis cherche le processus.

## Lecture de la série 2 : hypothèse de compression écartée

Avec des données incompressibles (`tmpfs-alea`), 7 passages sur 10 échouent encore au témoin positif. La courbe d'un
passage écarté (`brut/tmpfs-alea-05.tsv`) monte à environ 2 Gio puis redescend vers 1 Gio pendant que le conteneur garde
ses 4 Gio en mémoire (Shmem à 4,00 Gio côté VM) : macOS sort de la mémoire résidente une partie de la mémoire de la VM
pendant la charge, compressible ou non. Le RSS du processus ne suit donc pas fidèlement la mémoire occupée dans la VM ;
seuls les passages au pic d'au moins +3 Gio servent à dater le retour, et la synthèse donne aussi, à part, le délai de
retour sur tous les passages complets.

## Rejouer

Préparation (une fois) du volume de la variante `cache-volume`, retiré après la série :
`docker run --rm -v vmm-banc-donnees:/v alpine:3.24 sh -c 'dd if=/dev/urandom of=/v/gros.bin bs=1M count=4096'`.
Puis `./lancer.sh` (ou `./lancer-serie2.sh`), `python3 synthese.py`, et `docker volume rm vmm-banc-donnees`.
