# Résultats : l'en-tête `Priority` sur nginx en HTTP/2

Synthèse du 2026-12-24, 10 passages par cas, deux fichiers de 8 Mio, 80 Mbit/s.

Témoins : conformes, tous les transferts complets.

- nginx version: nginx/1.30.9 ; qdisc netem 81ff: root refcnt 11 limit 1000 rate 80Mbit seed 17419986817815093679 ; curl 8.14.1 ; node v24.22.3 ; témoin banc-h2prio
- nginx version: nginx/1.31.9 ; qdisc netem 81fe: root refcnt 11 limit 1000 rate 80Mbit seed 8154338658672327382 ; curl 8.14.1 ; node v24.22.3 ; témoin banc-h2prio
- nginx version: nginx/1.31.11 ; qdisc netem 81fd: root refcnt 11 limit 1000 rate 80Mbit seed 6788129894384121820 ; curl 8.14.1 ; node v24.22.3 ; témoin banc-h2prio

## nginx 1.30.9

| Client | a `u=5`, b `u=1` | a `u=1`, b `u=5` | a et b `u=3` |
|---|---|---|---|
| curl | a premier 3 fois, b premier 7 fois ; a 1,17 à 1,77 s, b 1,16 à 1,88 s | a premier 4 fois, b premier 6 fois ; a 1,16 à 1,80 s, b 1,16 à 1,77 s | a premier 5 fois, b premier 5 fois ; a 1,17 à 1,77 s, b 1,17 à 1,80 s |
| Node, fenêtre de 6 Mio | a premier 2 fois, b premier 8 fois ; a 1,15 à 1,86 s, b 1,14 à 1,76 s | a premier 5 fois, b premier 5 fois ; a 1,15 à 1,77 s, b 0,98 à 1,76 s | a premier 3 fois, b premier 7 fois ; a 1,15 à 1,77 s, b 1,15 à 1,76 s |
| Node, fenêtre de 64 Kio | a premier 5 fois, b premier 5 fois ; a 1,77 à 2,10 s, b 1,77 à 2,10 s | a premier 2 fois, b premier 8 fois ; a 1,77 à 1,88 s, b 1,77 à 1,88 s | a premier 2 fois, b premier 8 fois ; a 1,77 à 1,90 s, b 1,77 à 1,90 s |
| Node, fenêtre de 6 Mio, `b` demandé 200 ms après | a premier 10 fois, b premier 0 fois ; a 1,02 à 1,10 s, b 1,76 à 1,83 s | a premier 9 fois, b premier 1 fois ; a 1,01 à 1,78 s, b 1,29 à 1,77 s | a premier 10 fois, b premier 0 fois ; a 0,91 à 1,56 s, b 1,76 à 1,81 s |

## nginx 1.31.9

| Client | a `u=5`, b `u=1` | a `u=1`, b `u=5` | a et b `u=3` |
|---|---|---|---|
| curl | a premier 8 fois, b premier 2 fois ; a 1,17 à 1,82 s, b 1,15 à 1,86 s | a premier 3 fois, b premier 7 fois ; a 1,14 à 1,87 s, b 1,18 à 1,77 s | a premier 2 fois, b premier 8 fois ; a 1,56 à 1,77 s, b 1,17 à 1,76 s |
| Node, fenêtre de 6 Mio | a premier 10 fois, b premier 0 fois ; a 1,15 à 1,56 s, b 1,76 à 1,83 s | a premier 4 fois, b premier 6 fois ; a 1,41 à 1,77 s, b 1,16 à 1,81 s | a premier 4 fois, b premier 6 fois ; a 1,14 à 1,77 s, b 1,15 à 1,84 s |
| Node, fenêtre de 64 Kio | a premier 2 fois, b premier 8 fois ; a 1,77 à 2,00 s, b 1,77 à 2,00 s | a premier 1 fois, b premier 9 fois ; a 1,77 à 1,93 s, b 1,77 à 1,93 s | a premier 3 fois, b premier 7 fois ; a 1,77 à 1,90 s, b 1,77 à 1,90 s |
| Node, fenêtre de 6 Mio, `b` demandé 200 ms après | a premier 8 fois, b premier 2 fois ; a 1,02 à 1,80 s, b 1,46 à 1,80 s | a premier 10 fois, b premier 0 fois ; a 1,02 à 1,05 s, b 1,76 à 1,77 s | a premier 10 fois, b premier 0 fois ; a 1,03 à 1,12 s, b 1,76 à 1,85 s |

## nginx 1.31.11

| Client | a `u=5`, b `u=1` | a `u=1`, b `u=5` | a et b `u=3` |
|---|---|---|---|
| curl | a premier 5 fois, b premier 5 fois ; a 1,17 à 1,77 s, b 1,15 à 1,85 s | a premier 3 fois, b premier 7 fois ; a 1,17 à 1,86 s, b 1,18 à 1,77 s | a premier 2 fois, b premier 8 fois ; a 1,16 à 1,77 s, b 1,18 à 1,77 s |
| Node, fenêtre de 6 Mio | a premier 9 fois, b premier 1 fois ; a 1,16 à 1,77 s, b 1,21 à 1,83 s | a premier 1 fois, b premier 9 fois ; a 1,13 à 1,81 s, b 1,16 à 1,76 s | a premier 2 fois, b premier 8 fois ; a 1,14 à 1,82 s, b 1,17 à 1,76 s |
| Node, fenêtre de 64 Kio | a premier 2 fois, b premier 8 fois ; a 1,77 à 2,02 s, b 1,77 à 2,02 s | a premier 2 fois, b premier 8 fois ; a 1,77 à 1,92 s, b 1,77 à 1,92 s | a premier 3 fois, b premier 7 fois ; a 1,77 à 1,90 s, b 1,77 à 1,90 s |
| Node, fenêtre de 6 Mio, `b` demandé 200 ms après | a premier 9 fois, b premier 1 fois ; a 1,03 à 1,76 s, b 1,53 à 1,81 s | a premier 10 fois, b premier 0 fois ; a 1,03 à 1,05 s, b 1,76 à 1,78 s | a premier 10 fois, b premier 0 fois ; a 1,03 à 1,12 s, b 1,76 à 1,85 s |
