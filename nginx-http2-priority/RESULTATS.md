# Résultats : l'en-tête `Priority` sur nginx en HTTP/2

Synthèse du 2026-12-23, 10 passages par cas, deux fichiers de 8 Mio, 80 Mbit/s.

Témoins : conformes, tous les transferts complets.

- nginx version: nginx/1.30.9 ; qdisc netem 8001: root refcnt 11 limit 1000 rate 80Mbit seed 5942313534169112920 ; curl 8.14.1 ; node v24.22.3 ; témoin banc-h2prio
- nginx version: nginx/1.31.9 ; qdisc netem 8003: root refcnt 11 limit 1000 rate 80Mbit seed 13128894409226698491 ; curl 8.14.1 ; node v24.22.3 ; témoin banc-h2prio
- nginx version: nginx/1.31.11 ; qdisc netem 8002: root refcnt 11 limit 1000 rate 80Mbit seed 9482878501420951484 ; curl 8.14.1 ; node v24.22.3 ; témoin banc-h2prio

## nginx 1.30.9

| Client | a `u=5`, b `u=1` | a `u=1`, b `u=5` | a et b `u=3` |
|---|---|---|---|
| curl | a premier 4 fois, b premier 6 fois ; a 1,16 à 1,85 s, b 1,16 à 1,77 s | a premier 5 fois, b premier 5 fois ; a 1,15 à 1,80 s, b 1,17 à 1,96 s | a premier 4 fois, b premier 6 fois ; a 1,16 à 1,83 s, b 1,16 à 1,77 s |
| Node, fenêtre de 6 Mio | a premier 3 fois, b premier 7 fois ; a 1,14 à 1,83 s, b 1,14 à 1,77 s | a premier 3 fois, b premier 7 fois ; a 1,16 à 1,77 s, b 1,15 à 1,81 s | a premier 6 fois, b premier 4 fois ; a 1,14 à 1,76 s, b 1,15 à 1,94 s |
| Node, fenêtre de 64 Kio | a premier 0 fois, b premier 10 fois ; a 1,77 à 1,87 s, b 1,77 à 1,87 s | a premier 2 fois, b premier 8 fois ; a 1,77 à 1,94 s, b 1,77 à 1,94 s | a premier 3 fois, b premier 7 fois ; a 1,77 à 1,90 s, b 1,77 à 1,90 s |
| Node, fenêtre de 6 Mio, `b` demandé 200 ms après | a premier 10 fois, b premier 0 fois ; a 1,03 à 1,11 s, b 1,76 à 1,83 s | a premier 10 fois, b premier 0 fois ; a 1,03 à 1,12 s, b 1,76 à 1,84 s | a premier 10 fois, b premier 0 fois ; a 1,03 à 1,09 s, b 1,76 à 1,80 s |

## nginx 1.31.9

| Client | a `u=5`, b `u=1` | a `u=1`, b `u=5` | a et b `u=3` |
|---|---|---|---|
| curl | a premier 9 fois, b premier 1 fois ; a 1,17 à 1,77 s, b 1,55 à 1,86 s | a premier 0 fois, b premier 10 fois ; a 1,76 à 1,96 s, b 1,19 à 1,23 s | a premier 1 fois, b premier 9 fois ; a 1,57 à 1,84 s, b 1,18 à 1,76 s |
| Node, fenêtre de 6 Mio | a premier 10 fois, b premier 0 fois ; a 1,16 à 1,23 s, b 1,76 à 1,84 s | a premier 2 fois, b premier 8 fois ; a 1,14 à 1,81 s, b 1,16 à 1,76 s | a premier 0 fois, b premier 10 fois ; a 1,76 à 1,94 s, b 1,16 à 1,39 s |
| Node, fenêtre de 64 Kio | a premier 1 fois, b premier 9 fois ; a 1,77 à 1,86 s, b 1,77 à 1,86 s | a premier 2 fois, b premier 8 fois ; a 1,77 à 1,94 s, b 1,77 à 1,94 s | a premier 1 fois, b premier 9 fois ; a 1,77 à 1,90 s, b 1,77 à 1,90 s |
| Node, fenêtre de 6 Mio, `b` demandé 200 ms après | a premier 10 fois, b premier 0 fois ; a 1,02 à 1,11 s, b 1,76 à 1,83 s | a premier 10 fois, b premier 0 fois ; a 1,03 à 1,12 s, b 1,76 à 1,84 s | a premier 10 fois, b premier 0 fois ; a 1,03 à 1,11 s, b 1,76 à 1,80 s |

## nginx 1.31.11

| Client | a `u=5`, b `u=1` | a `u=1`, b `u=5` | a et b `u=3` |
|---|---|---|---|
| curl | a premier 10 fois, b premier 0 fois ; a 1,15 à 1,26 s, b 1,76 à 1,85 s | a premier 1 fois, b premier 9 fois ; a 1,59 à 1,96 s, b 1,19 à 1,78 s | a premier 2 fois, b premier 8 fois ; a 1,13 à 1,84 s, b 1,18 à 1,77 s |
| Node, fenêtre de 6 Mio | a premier 8 fois, b premier 2 fois ; a 1,15 à 1,82 s, b 1,19 à 1,83 s | a premier 1 fois, b premier 9 fois ; a 1,14 à 1,82 s, b 1,16 à 1,76 s | a premier 0 fois, b premier 10 fois ; a 1,76 à 1,94 s, b 1,16 à 1,39 s |
| Node, fenêtre de 64 Kio | a premier 2 fois, b premier 8 fois ; a 1,77 à 1,87 s, b 1,77 à 1,87 s | a premier 3 fois, b premier 7 fois ; a 1,77 à 1,94 s, b 1,77 à 1,94 s | a premier 1 fois, b premier 9 fois ; a 1,77 à 1,90 s, b 1,77 à 1,90 s |
| Node, fenêtre de 6 Mio, `b` demandé 200 ms après | a premier 10 fois, b premier 0 fois ; a 1,03 à 1,10 s, b 1,76 à 1,83 s | a premier 10 fois, b premier 0 fois ; a 1,02 à 1,12 s, b 1,76 à 1,85 s | a premier 10 fois, b premier 0 fois ; a 1,03 à 1,10 s, b 1,76 à 1,80 s |
