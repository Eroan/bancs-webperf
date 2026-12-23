#!/usr/bin/env python3
"""Lit brut/<moteur>.json et écrit RESULTATS.md. Sortie 1 : témoin en échec ou comptes variables."""
import json, sys
from pathlib import Path
B = Path(__file__).parent / "brut"; ech = []; var = []; L = []
S = [("cache-d-abord", "cache d'abord"), ("reseau-d-abord", "réseau d'abord, copie gardée en cache"), ("revalidation", "cache puis revalidation"), ("reseau-seul", "réseau seul"), ("relais", "relais simple"), ("mixte", "mixte : cinq en cache, cinq au réseau")]
for m in ("chrome", "webkit"):
    d = json.loads((B / f"{m}.json").read_text()); N = d["passages"]
    L += [f"## {m} {d['moteurs'][m]}", "", "| Stratégie | Requêtes reçues par le serveur | Interceptées (`workerStart` non nul) | Servies depuis le cache, dit le worker | `transferSize` nul | `caches.match` | `workerFinalSourceType` | `responseStart − workerStart`, médiane des passages |", "|---|---|---|---|---|---|---|---|"]
    for s, lib in S:
        x = [r for r in d["mesures"] if r["strategie"] == s]
        if len(x) != N or any(r["n"] != 10 for r in x): ech.append(f"{m} {s} : {len(x)} passages, ressources {[r['n'] for r in x]}")
        def u(k):
            v = sorted({str(r[k]) for r in x})
            if len(v) > 1: var.append(f"{m} {s} {k} : {v}")
            return " ou ".join(v) or "?"
        att = {"cache-d-abord": 10, "revalidation": 10, "mixte": 5}.get(s, 0)
        if any(r["reference"] != att for r in x): ech.append(f"{m} {s} : référence {[r['reference'] for r in x]}, attendu {att}")
        L.append(f"| {lib} | {u('recues')} | {u('intercepte')} | {u('reference')} | {u('transferSize')} | {u('cachesMatch')} | {u('source') if u('source') not in ('None', '', '?') else 'non exposé'} | {sorted(r['duree'] for r in x)[len(x) // 2]} ms |")
    L.append("")
T = ["# Résultats : part des ressources servies sans réseau par un Service Worker", "", f"Dix ressources par page, serveur à 200 ms, {N} passages par cas, série du {d['date'][:10]}.", "",
     "Témoins : " + ("conformes" if not ech else "EN ÉCHEC : " + " ; ".join(ech)) + ". " + ("Comptes identiques d'un passage à l'autre." if not var else "Comptes variables : " + " ; ".join(var)), ""]
(B.parent / "RESULTATS.md").write_text("\n".join(T + L), encoding="utf-8"); print("\n".join(T + L)); sys.exit(1 if ech or var else 0)
