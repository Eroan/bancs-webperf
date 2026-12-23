#!/usr/bin/env python3
"""Lit brut/<version>.txt et écrit RESULTATS.md. Sortie 1 : passage incomplet ou témoin absent."""
import sys
from datetime import date
from pathlib import Path
ICI = Path(__file__).parent; ech = []; L = []; T = {}
V = ["1.30.9", "1.31.9", "1.31.11"]; CL = ["curl", "node-6Mio", "node-64Kio", "node-6Mio-b-tardif"]; CAS = ["u=5|u=1", "u=1|u=5", "u=3|u=3"]
tetes = []
for v in V:
    txt = (ICI / "brut" / f"{v}.txt").read_text(encoding="utf-8").splitlines(); tetes.append(txt[0].lstrip("# "))
    if "banc-h2prio" not in txt[0] or f"nginx/{v}" not in txt[0]: ech.append(f"{v} : témoin absent")
    if not any('a.bin prio="u=5"' in l for l in txt): ech.append(f"{v} : en-tête non relu dans le journal")
    for l in txt:
        if l.startswith("#") or l.count("|") < 3: continue
        c, pa, pb, reste = l.split("|", 3); f = reste.split()
        if len(f) != 12 or f[3] != "8388608" or f[9] != "8388608" or f[4] != "0" or f[10] != "0": ech.append(f"{v} {c} : passage incomplet « {l[:120]} »"); continue
        T.setdefault((v, c, f"{pa}|{pb}"), []).append((float(f[2]), float(f[8])))
P = {len(x) for x in T.values()}
if len(P) != 1 or len(T) != 36: ech.append(f"cas manquants ({len(T)} sur 36, passages {P})")
def vg(x): return f"{x:.2f}".replace(".", ",")
def pl(x): return vg(min(x)) if vg(min(x)) == vg(max(x)) else f"{vg(min(x))} à {vg(max(x))}"
L = ["# Résultats : l'en-tête `Priority` sur nginx en HTTP/2", "", f"Synthèse du {date.today()}, {max(P)} passages par cas, deux fichiers de 8 Mio, 80 Mbit/s.", "",
     "Témoins : " + ("conformes, tous les transferts complets." if not ech else "EN ÉCHEC : " + " ; ".join(ech)), "", *[f"- {t}" for t in tetes], ""]
NOM = {"curl": "curl", "node-6Mio": "Node, fenêtre de 6 Mio", "node-64Kio": "Node, fenêtre de 64 Kio", "node-6Mio-b-tardif": "Node, fenêtre de 6 Mio, `b` demandé 200 ms après"}
for v in V:
    L += [f"## nginx {v}", "", "| Client | a `u=5`, b `u=1` | a `u=1`, b `u=5` | a et b `u=3` |", "|---|---|---|---|"]
    for c in CL:
        cel = []
        for k in CAS:
            x = T.get((v, c, k), [(0, 0)]); a = sum(i < j for i, j in x)
            cel.append(f"a premier {a} fois, b premier {len(x) - a} fois ; a {pl([i for i, _ in x])} s, b {pl([j for _, j in x])} s")
        L.append(f"| {NOM[c]} | " + " | ".join(cel) + " |")
    L.append("")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8"); print("\n".join(L)); sys.exit(1 if ech else 0)
