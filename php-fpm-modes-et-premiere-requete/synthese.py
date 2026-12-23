#!/usr/bin/env python3
"""brut/* -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, statistics as st, sys
from pathlib import Path
I = Path(__file__).parent; J = [json.loads(l) for l in (I/"brut/mesures.jsonl").read_text().splitlines()]; V = (I/"brut/versions.txt").read_text().split("\n"); ech = []
g = lambda v: (f"{v:.1f}" if v < 100 else f"{v:,.0f}").replace(",", " ").replace(".", ","); R = {}
for j in J:
    if j["mode"] == "rang": R.setdefault(j["rang"], []).append(j["ms"])
    elif j["premiere"][2] != 200: ech.append(str(j))
D = {m: [j for j in J if j["mode"] == m] for m in ("static", "dynamic", "ondemand")}; med = lambda v: st.median(v)
if sorted(R) != list(range(1, 21)) or any(len(v) != len(R[1]) for v in R.values()): ech.append(f"rangs {[(k, len(v)) for k, v in R.items()]}")
if any(j["premiere"][1] in {x["premiere"][1] for x in D["ondemand"] if x is not j} for j in D["ondemand"]): ech.append("ondemand : processus déjà vu")
pl = med([x for r in range(11, 21) for x in R[r]]); n = len(D["static"])
L = ["# Résultats : modes de PHP-FPM, première page après une pause et rafales", "", f"Série du 2026-12-23, {V[0]} sans extension, {V[1]} avec OPcache, `pm.max_children = 20`, quatre cœurs par pool. Médianes, en ms, premier octet.", "", "Témoins : " + ("conformes (réponses 200, un processus neuf à chaque reprise en `ondemand`)." if not ech else "EN ÉCHEC : " + " ; ".join(ech[:3])), "", f"## Temps d'une page selon l'ancienneté du processus ({len(R[1])} processus)", "", "| Requête servie par le processus | Temps | Écart avec un processus rodé |", "|---|---|---|"] + [f"| {'1re' if r == 1 else str(r) + 'e'} | {g(med(R[r]))} | +{g(max(0, med(R[r]) - pl))} |" for r in (1, 2, 3, 5, 10)] + [f"| 11e à 20e | {g(pl)} | |", "", f"## Après 3 s sans visite ({n} reprises)", "", "| Mode | Première page | Page suivante | Rafale de 20 pages : médiane | Rafale : la plus lente | 20 pages qui attendent 500 ms : médiane | La plus lente |", "|---|---|---|---|---|---|---|"]
N = {"static": "`static`, 20 processus", "dynamic": "`dynamic`, 1 à 3 en réserve", "ondemand": "`ondemand`"}
for m in N: v = D[m]; L.append(f"| {N[m]} | " + " | ".join(g(med([k(x) for x in v])) for k in (lambda x: x["premiere"][0], lambda x: x["suivante"][0], lambda x: x["rafale_med"], lambda x: x["rafale_max"], lambda x: x["lente_med"], lambda x: x["lente_max"])) + " |")
(I/"RESULTATS.md").write_text("\n".join(L) + "\n"); print("\n".join(L)); sys.exit(bool(ech))
