# Résultats : mémoire rendue à l'hôte par Docker VMM après un conteneur

Produit par `synthese.py` à partir de `brut/`. Protocole : `PROTOCOLE.md`.

## Machine

```
ProductName:		macOS
ProductVersion:		27.2.1
BuildVersion:		26B131
Mac16,9
38654705664
4.101.0
Engine 29.10.1
VM: 16745750528 octets, 10 CPU, noyau 7.0.14-linuxkit
alpine:3.24 arm64 sha256:abbc135a7d3909a5eb6a56aac4c769cf15be025e3c9e226b8660f2b2b378158b
--- série 2
ProductName:		macOS
ProductVersion:		27.2.1
BuildVersion:		26B131
Mac16,9
38654705664
4.101.0
Engine 29.10.1
VM: 16745750528 octets, 10 CPU, noyau 7.0.14-linuxkit
alpine:3.24 arm64 sha256:abbc135a7d3909a5eb6a56aac4c769cf15be025e3c9e226b8660f2b2b378158b
```

## Variante `tmpfs-alea` (série 2, /dev/urandom)

Passages valides : 3/10 ; écartés : tmpfs-alea-01 (témoin positif : pic +2.16 Gio < 3 Gio), tmpfs-alea-04 (témoin positif : pic +2.51 Gio < 3 Gio), tmpfs-alea-05 (témoin positif : pic +1.56 Gio < 3 Gio), tmpfs-alea-07 (témoin positif : pic +2.38 Gio < 3 Gio), tmpfs-alea-08 (témoin positif : pic +1.89 Gio < 3 Gio), tmpfs-alea-09 (témoin positif : pic +1.55 Gio < 3 Gio), tmpfs-alea-10 (témoin positif : pic +2.37 Gio < 3 Gio)

| Relevé (RSS de `com.docker.sailor`, Gio) | Médiane [min, max] |
|---|---|
| Avant (moyenne de 5 relevés) | 0.56 [0.46, 0.60] |
| Pic pendant la charge | 4.51 [3.77, 4.63] |
| 30 s après la sortie | 0.54 [0.53, 0.58] |
| 60 s après la sortie | 0.55 [0.53, 0.59] |
| 120 s après la sortie | 0.55 [0.49, 0.59] |

Retour sous « avant + 256 Mio » dans les 120 s : 3/3 passages ; délai 2 s [0, 3].

Tous passages complets, témoin compris : retour dans les 120 s pour 10/10 ; délai 0 s [0, 3] ; hausse au pic des passages écartés : 2.16 Gio [1.55, 2.51].

| Côté VM (`/proc/meminfo`, Gio) | Médiane [min, max] |
|---|---|
| MemFree avant | 15.05 [11.05, 15.15] |
| Cached à la fin de la charge | 4.22 [4.22, 8.22] |
| Shmem à la fin de la charge | 4.00 [4.00, 4.00] |
| Cached 120 s après | 0.22 [0.22, 4.22] |
| Shmem 120 s après | 0.00 [0.00, 0.00] |
| MemFree 120 s après | 15.06 [11.06, 15.06] |

## Variante `cache-volume` (séries 1 et 2)

Passages valides : 10/10

| Relevé (RSS de `com.docker.sailor`, Gio) | Médiane [min, max] |
|---|---|
| Avant (moyenne de 5 relevés) | 0.60 [0.31, 1.12] |
| Pic pendant la charge | 1.15 [0.43, 2.57] |
| 30 s après la sortie | 0.39 [0.22, 0.66] |
| 60 s après la sortie | 0.29 [0.13, 0.58] |
| 120 s après la sortie | 0.33 [0.16, 0.49] |

Retour sous « avant + 256 Mio » dans les 120 s : 10/10 passages ; délai 0 s [0, 1].

Tous passages complets, témoin compris : retour dans les 120 s pour 10/10 ; délai 0 s [0, 1].

| Côté VM (`/proc/meminfo`, Gio) | Médiane [min, max] |
|---|---|
| MemFree avant | 14.95 [10.67, 15.15] |
| Cached à la fin de la charge | 4.22 [4.17, 4.54] |
| Shmem à la fin de la charge | 0.00 [0.00, 0.00] |
| Cached 120 s après | 4.17 [0.15, 4.54] |
| Shmem 120 s après | 0.00 [0.00, 0.00] |
| MemFree 120 s après | 11.10 [10.67, 15.16] |

## Variante `tmpfs` (série 1, /dev/zero, témoin en échec sur la moitié des passages : voir PROTOCOLE.md)

Passages valides : 3/6 ; écartés : tmpfs-03 (témoin positif : pic +2.71 Gio < 3 Gio), tmpfs-04 (témoin positif : pic +1.69 Gio < 3 Gio), tmpfs-05 (témoin positif : pic +2.44 Gio < 3 Gio)

| Relevé (RSS de `com.docker.sailor`, Gio) | Médiane [min, max] |
|---|---|
| Avant (moyenne de 5 relevés) | 0.54 [0.45, 0.81] |
| Pic pendant la charge | 4.54 [3.80, 4.86] |
| 30 s après la sortie | 0.53 [0.51, 0.86] |
| 60 s après la sortie | 0.54 [0.52, 0.85] |
| 120 s après la sortie | 0.54 [0.54, 0.89] |

Retour sous « avant + 256 Mio » dans les 120 s : 3/3 passages ; délai 3 s [2, 3].

Tous passages complets, témoin compris : retour dans les 120 s pour 6/6 ; délai 2 s [1, 3] ; hausse au pic des passages écartés : 2.44 Gio [1.69, 2.71].

| Côté VM (`/proc/meminfo`, Gio) | Médiane [min, max] |
|---|---|
| MemFree avant | 15.09 [11.03, 15.11] |
| Cached à la fin de la charge | 4.17 [4.14, 4.17] |
| Shmem à la fin de la charge | 4.00 [4.00, 4.00] |
| Cached 120 s après | 0.17 [0.17, 0.22] |
| Shmem 120 s après | 0.00 [0.00, 0.00] |
| MemFree 120 s après | 15.07 [15.04, 15.09] |
