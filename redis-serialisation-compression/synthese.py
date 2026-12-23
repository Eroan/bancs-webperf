#!/usr/bin/env python3
"""brut/* -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import collections, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; B = I/"brut"; n = lambda v: f"{round(v):,}".replace(",", " "); G = collections.defaultdict(list); M = {}
for l in (B/"mesures.tsv").read_text().splitlines():
    c = l.split("\t"); G[tuple(c[:3])].append([int(x) for x in c[3:9]])
    if c[9]: M[tuple(c[:3])] = int(c[9])
T = (B/"classes.txt").read_text().splitlines(); ech = [x for x in T if x.startswith("TEMOIN")]; K = {x.split("\t")[0]: x.split("\t")[1:] for x in T if "\t" in x}; tot, exc = (B/"compte.txt").read_text().split()
V = (B/"versions.txt").read_text().strip() + " ; " + (B/"versions2.txt").read_text().strip(); o = sum(int(v[1]) for v in K.values()); nb = sum(int(v[0]) for v in K.values())
L = ["# Résultats : sérialisation et compression du cache objet (phpredis)", "", f"Série du 2026-12-23. {V}.", "", "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech[:5])), "",
 f"Jeu : {nb} valeurs écrites par cinq pages, {n(o)} octets une fois sérialisées par PHP ({K['petite'][0]} de moins de 1 Ko, {K['moyenne'][0]} de 1 à 10 Ko, {K['grande'][0]} de plus de 10 Ko, qui font {n(int(K['grande'][1]))} octets). {exc} valeur(s) sur {tot} écartée(s) : objets d'une classe absente du banc.", "",
 f"## Mémoire et durée pour le jeu entier, une clé à la fois, Redis local (médianes de {len(G[("local","php","aucune")])} passages)", "", "| Sérialisation | Compression | Mémoire Redis (octets) | Écart | Écriture du jeu (µs) | Lecture du jeu (µs) | dont grandes valeurs, lecture (µs) |", "|---|---|---|---|---|---|---|"]
b = M[("local", "php", "aucune")]
for s in ("php", "igbinary"):
    for c in ("aucune", "lzf", "lz4", "zstd"):
        r = G[("local", s, c)]; w = st.median(x[0]+x[2]+x[4] for x in r); g = st.median(x[1]+x[3]+x[5] for x in r); m = M[("local", s, c)]
        L.append(f"| {'PHP' if s == 'php' else s} | {c} | {n(m)} | {'référence' if m == b else f'{(m/b-1)*100:+.0f} %'.replace('-', '− ')} | {n(w)} | {n(g)} | {n(st.median(x[5] for x in r))} |")
L += ["", "## Même jeu, Redis sur un autre hôte (`netem`, 0,5 ms posée ; médianes de 3 passages)", "", "| Sérialisation | Compression | Lecture du jeu (ms) | Lecture des grandes valeurs (ms) |", "|---|---|---|---|"]
for s in ("php", "igbinary"):
    for c in ("aucune", "lzf", "lz4", "zstd"):
        r = G[("distant", s, c)]; f = lambda v: f"{v/1000:.1f}".replace(".", ","); L.append(f"| {'PHP' if s == 'php' else s} | {c} | {f(st.median(x[1]+x[3]+x[5] for x in r))} | {f(st.median(x[5] for x in r))} |")
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
