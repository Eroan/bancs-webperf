#!/usr/bin/env python3
"""brut/*.tsv -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import collections, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; B = I/"brut"; ech = []; G = collections.defaultdict(list); fr = lambda v, d=1: f"{v:.{d}f}".replace(".", ",")
if "articles 20000 métadonnées 200000 relations 20000" not in (B/"temoins.txt").read_text(): ech.append("volumes")
for l in (B/"requetes.tsv").read_text().splitlines(): c = l.split("\t"); G[c[0]].append([float(x) for x in c[1:]])
T = [("defaut", "10 articles, réglages d'usine"), ("sans-comptage", "`no_found_rows => true`"), ("ids", "`no_found_rows`, `fields => ids`"), ("sans-caches", "`no_found_rows`, caches de métadonnées et de termes coupés, rien lu ensuite"),
 ("usage-defaut", "`no_found_rows`, puis une métadonnée et les termes lus par article"), ("usage-sans-caches", "même usage, caches coupés"), ("page-1000", "page 1 000, réglages d'usine"), ("page-1000-sans-comptage", "page 1 000, `no_found_rows`"),
 ("hasard", "`orderby => rand`"), ("taxonomie", "filtre par taxonomie (1 valeur sur 20)"), ("meta", "filtre par métadonnée (même répartition)"), ("meta-absente", "métadonnée `NOT EXISTS`"), ("tri-meta", "tri par métadonnée numérique"), ("exclusion-50", "`post__not_in` de 50 articles"), ("tout-ids", "`posts_per_page => -1`, `fields => ids`"), ("tout", "`posts_per_page => -1`")]
L = ["# Résultats : coût des options de `WP_Query` et latence de la base", "", "Série du 2026-12-23. " + " ; ".join((B/"versions.txt").read_text().strip().split("\n")) + ". 20 000 articles, 200 000 métadonnées.", "", "", "## `WP_Query` (ms, médiane et étendue, cache objet vide)", "", "| Requête | Durée (ms) | Requêtes SQL | Articles rendus | Total compté | Mémoire (Mo) |", "|---|---|---|---|---|---|"]
for k, n in T:
    r = G[k]; d = [x[0] for x in r]; L.append(f"| {n} | {fr(st.median(d))} ({fr(min(d))} à {fr(max(d))}) | {int(r[0][1])} | {int(r[0][2])} | {int(r[0][3]) or 'non'} | {fr(st.median(x[4] for x in r), 0) if st.median(x[4] for x in r) > 1 else 'moins de 1'} |")
if G["meta"][0][3] != 1000 or G["taxonomie"][0][3] != 1000: ech.append("filtres : totaux différents")
L += ["", "## Une requête, une connexion (médianes)", "", "| Chemin | Requête (µs) | Requête, TLS (µs) | Connexion neuve (µs) | Connexion neuve, TLS (µs) | Connexion persistante (µs) |", "|---|---|---|---|---|---|"]
Q = {}
for l in (B/"latence.tsv").read_text().splitlines(): c = (l.split("\t") + [""]*6)[:6]; Q[c[0]] = c; L.append("| " + " | ".join([c[0].replace(".", ",") if "ms" in c[0] else c[0]] + [x or "sans objet" for x in c[1:]]) + " |")
rtt = {d: (int(Q[f"TCP, autre hôte, + {d} ms"][1]) - int(Q["TCP, autre hôte, + 0 ms"][1])) / 1000 for d in ("0", "0.5", "1", "2")}
P = collections.defaultdict(list); R = set()
for l in (B/"page.tsv").read_text().splitlines():
    d, code, t, q = l.split("\t"); P[d].append(float(t) * 1000); R.add(q)
    if code != "200": ech.append(l)
b = st.median(P["0"]); L += ["", f"## Page d'accueil (Twenty Twenty-Five, {' ou '.join(sorted(x.split('=')[1] for x in R))} requêtes SQL comptées par WordPress), premier octet", "", "| Aller-retour ajouté, mesuré par requête (ms) | Premier octet (ms) | Écart (ms) | Écart rapporté à l'aller-retour |", "|---|---|---|---|"]; K = []
for d in ("0", "0.5", "1", "2"):
    v = st.median(P[d]); k = (v - b) / rtt[d] if d != "0" else 0; K += [k] if k else []
    L.append(f"| {fr(rtt[d], 2)} (délai posé : {d.replace('.', ',')}) | {fr(v)} ({fr(min(P[d]))} à {fr(max(P[d]))}) | {fr(v - b)} | {fr(k, 0) if k else 'sans objet'} |")
if max(K) / min(K) > 1.2: ech.append(f"écart de la page non proportionnel à l'aller-retour : {K}")
L[4] = "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech)) + "\n"
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
