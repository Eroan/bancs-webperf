#!/usr/bin/env python3
"""Lit brut/ et écrit RESULTATS.md. Sortie 1 : témoin en échec ou relevé manquant."""
import sys
from datetime import date
from pathlib import Path
B = Path(__file__).parent / "brut"; ech = []
prep = [l for l in (B / "preparation.txt").read_text().splitlines() if l.startswith("#")]
for l in prep:
    if "10000000 lignes" not in l or "contrôle on" not in l: ech.append("préparation : " + l)
R = [l.split("\t") for l in (B / "lectures.tsv").read_text().splitlines()]; V = ["18.7 sync", "18.7 sync, jit off", "19.0 sync", "18.7 worker", "18.7 worker, jit off", "19.0 worker", "19.0 io_uring"]
tours = sorted({int(r[0]) for r in R}); D = {}
for r in R:
    if len(r) != 7 or not all(r[4:]) or r[3].split()[0] != r[2].split(",")[0]: ech.append(f"relevé incomplet {r}"); continue
    if r[0] != "0": D.setdefault(f"{r[1]} {r[2]}", []).append([float(x) for x in r[4:]] + [r[3]])
n = len(tours) - 1
pl = lambda x: f"{min(x):.0f} à {max(x):.0f}"
L = ["# Résultats : PostgreSQL 19.0 contre 18.7", "", f"Synthèse du {date.today()} ; {n} tours enregistrés après un tour d'échauffement ; durées en millisecondes.", "", "TEM", "", *["- " + l[2:] for l in prep], "",
     "## Scan séquentiel complet de 10 millions de lignes", "", "| Variante | Workers d'E/S réglés | Froid, sans parallélisme | Cache noyau chaud, sans parallélisme | Froid, 2 workers parallèles |", "|---|---|---|---|---|"]
for v in V:
    x = D.get(v, [])
    if len(x) != n: ech.append(f"{v} : {len(x)} tours"); continue
    L.append(f"| {v} | {x[0][3].split(' ', 1)[1]} | " + " | ".join(pl([y[i] for y in x]) for i in range(3)) + " |")
def cmp(a, b, i, nom):
    x, y = [z[i] for z in D[a]], [z[i] for z in D[b]]
    s = f"{b} plus rapide que {a}, plages disjointes" if max(y) < min(x) else f"{a} plus rapide que {b}, plages disjointes" if max(x) < min(y) else f"{a} et {b} : plages qui se recouvrent, pas d'écart lisible"
    L.append(f"- {nom} : {s}.")
if not ech:
    L += ["", "Comparaisons :", ""]
    for i, nom in enumerate(["froid sans parallélisme", "chaud sans parallélisme", "froid avec 2 workers"]):
        for a, b in (("18.7 worker", "19.0 worker"), ("18.7 worker, jit off", "19.0 worker"), ("18.7 sync", "19.0 sync"), ("18.7 sync, jit off", "19.0 sync"), ("18.7 sync", "18.7 sync, jit off"), ("18.7 worker", "18.7 worker, jit off"), ("19.0 sync", "19.0 worker"), ("19.0 sync", "19.0 io_uring")): cmp(a, b, i, nom)
Z = {}
for l in (B / "repack.tsv").read_text().splitlines():
    p, nom, d, nb, m = l.split("\t"); Z.setdefault(nom, []).append((float(d or -1), int(nb), float(m)))
L += ["", "## Réorganiser une table de 2 millions de lignes pendant que deux clients y écrivent (19.0)", "", "| Commande | Durée de la commande | Écriture la plus lente | Écritures passées en 12 s | Lecture |", "|---|---|---|---|---|"]
for nom, lib in (("temoin", "aucune (témoin)"), ("vacuum-full", "`VACUUM FULL`"), ("repack", "`REPACK`"), ("repack-concurrently", "`REPACK (CONCURRENTLY)`")):
    x = Z.get(nom, [])
    if len(x) != 3 or any(a < 0 for a, _, _ in x): ech.append(f"{nom} : relevés {x}"); continue
    q = [m / a for a, _, m in x] if nom != "temoin" else None
    lec = "repère" if q is None else "écritures bloquées" if min(q) > 0.7 else "écritures non bloquées" if max(q) <= 0.1 else "ni l'un ni l'autre"
    L.append(f"| {lib} | {pl([a for a, _, _ in x]) if q else '—'} | {pl([m for _, _, m in x])} | {pl([b for _, b, _ in x])} | {lec} |")
L += ["", "## `EXPLAIN (ANALYZE, IO)` sur la 19.0", "", "```", (B / "explain-io.txt").read_text().strip(), "```", ""]
L[4] = "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech))
(B.parent / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8"); print("\n".join(L)); sys.exit(1 if ech else 0)
