#!/usr/bin/env python3
"""brut/serie.json -> RESULTATS.md ; sortie 1 si un témoin échoue."""
import json, re, statistics as st, sys, collections
from pathlib import Path
I = Path(__file__).parent; S = json.loads((I/"brut/serie.json").read_text()); ech = []
G = collections.defaultdict(list)
for x in S:
    r = x["req"]; r = list(r.values()) if isinstance(r, dict) else r
    if any(q["code"] != 200 for q in r): ech.append(f"{x['cas']} : code {[q['code'] for q in r]}")
    G[x["cas"]].append(r)
f = lambda v: f"{round(st.median(v))} ({round(min(v))} à {round(max(v))})"
noms = {"fichiers": "fichiers", "redis": "Redis, réglages d'usine", "redis-verrou": "Redis, `locking_enabled = 1`"}
L = ["# Résultats : verrou de session PHP", "", "Série du 2026-12-23. " + " ; ".join((I/"brut/versions.txt").read_text().split("\n")[:4]), ""]
L += ["## Quatre requêtes parallèles de 300 ms, fin de la dernière (ms)", "", "| Sessions | `session_start()` gardée ouverte | `read_and_close` | `session_write_close()` avant l'attente | Témoin : quatre visiteurs | Témoin : sans session |", "|---|---|---|---|---|---|"]
for k, n in noms.items():
    c = [f([max(q["ms"] for q in r) for r in G[g]]) for g in (f"4 meme session|{k}|verrou", f"4 meme session|{k}|rc", f"4 meme session|{k}|swc", f"temoin 4 sessions|{k}|verrou", f"temoin sans session|{k}|aucune")]
    L.append(f"| {n} | " + " | ".join(c) + " |")
    for t in (f"temoin 4 sessions|{k}|verrou", f"temoin sans session|{k}|aucune"):
        m = st.median([max(q["ms"] for q in r) for r in G[t]])
        if not 295 < m < 360: ech.append(f"{t} : {m:.0f} ms")
L += ["", "## Dix requêtes d'un même visiteur sur un pool de cinq processus : attente d'un autre visiteur, page sans session (ms)", "", "| Sessions | Session gardée ouverte | Session refermée avant l'attente |", "|---|---|---|"]
for k, n in noms.items(): L.append(f"| {n} | " + " | ".join(f([r[10]["ms"] for r in G[f"pool occupe|{k}|{m}"]]) for m in ("verrou", "swc")) + " |")
L += ["", "## Deux écritures parallèles de clés différentes : clés relues ensuite", "", "| Sessions | Clés relues (nombre de passages) |", "|---|---|"]
for k, n in noms.items(): L.append(f"| {n} | " + ", ".join(f"{a} : {b}" for a, b in collections.Counter(r[0]["corps"] for r in G[f"ecritures|{k}|cles"]).most_common()) + " |")
L += ["", "## Verrou tenu 3 s, seconde requête partie 100 ms après", "", "| Sessions | Durée de la seconde requête (ms) | Réponse |", "|---|---|---|"]
for k in ("fichiers", "redis-verrou"): r = G[f"verrou long|{k}|3s"][0]; L.append(f"| {noms[k]} | {round(r[1]['ms'])} | `{r[1]['corps']}` |")
L += ["", "## En-têtes de réponse", "", "```", (I/"brut/en-tetes.txt").read_text().strip(), "```", ""]
L.insert(3, "Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech[:6]))); L.insert(4, "")
(I/"RESULTATS.md").write_text("\n".join(L)); print("\n".join(L)); sys.exit(bool(ech))
