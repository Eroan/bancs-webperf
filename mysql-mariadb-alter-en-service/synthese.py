#!/usr/bin/env python3
"""brut/*.tsv -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import sys
from pathlib import Path
I = Path(__file__).parent; B = I/"brut"; ech = []; f = lambda v: f"{v:,.0f}".replace(",", " ")
lit = lambda n: [l.split("\t") for l in (B/n).read_text().splitlines()]
S = {"mysql": "MySQL", "mariadb": "MariaDB", "mariadb1011": "MariaDB"}; R = {}; ver = {}
for s in S:
    v, n, m = lit(f"{s}-table.tsv")[0]; ver[s] = (v.split("-")[0], n, m)
    if n != "1500000": ech.append(f"{s} : {n} lignes")
    P = {k: [(float(a), float(b), e) for a, b, e in lit(f"{s}-{k}.tsv")] for k in ("lecture", "ecriture")}
    for nom, a, b, e in lit(f"{s}-cas.tsv"):
        a, b = float(a), float(b); att = {}
        for k, L in P.items():
            z = [d for t, d, _ in L if t < b and t + d > a]; att[k] = max(z) if z else 0
        R.setdefault(nom, {})[s] = (b - a, att["lecture"], att["ecriture"], e)
    if any(e != "0" for L in P.values() for *_, e in L): ech.append(f"{s} : requête de sonde en erreur")
    t = R["témoin : `SELECT SLEEP(1)`"][s]
    if not 990 < t[0] < 1100 or max(t[1], t[2]) > 100: ech.append(f"{s} : témoin {t}")
L = ["# Résultats : modifier une table de 1,5 million de lignes pendant que le site l'utilise", "", "Série du 2026-12-23, " + ", ".join(f"{S[s]} {ver[s][0]} (table de {ver[s][2]} Mo)" for s in S) + ", base en mémoire (`tmpfs`), buffer pool de 1 Go. Pendant chaque modification, une lecture par clé et une insertion toutes les 10 ms.", "", "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech))]
for s in S:
    L += ["", f"## {S[s]} {ver[s][0]} (ms)", "", "| Modification | Durée | Plus longue lecture | Plus longue écriture | Issue |", "|---|---|---|---|---|"]
    for nom, v in R.items():
        if s in v: L.append(f"| {nom} | {f(v[s][0])} | {f(v[s][1])} | {f(v[s][2])} | {'abandon : ' + v[s][3] if v[s][3] else 'faite'} |")
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
