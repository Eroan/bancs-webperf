#!/usr/bin/env python3
"""Lit brut/serie.json et écrit RESULTATS.md. Sortie 1 : témoin en échec ou relevés variables."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent; d = json.loads((ICI / "brut/serie.json").read_text()); N = d["passages"]; ech = []
CAS = [("direct", "appel direct"), ("promesse-setTimeout", "après une promesse `setTimeout`"), ("ecouteur-load", "écouteur `load`"), ("yield-premier-niveau", "après `yield`, premier niveau"), ("yield-domcontentloaded", "après `yield`, `DOMContentLoaded`"), ("yield-load", "après `yield`, `load`")]
CH = list(dict.fromkeys(m["chargement"] for m in d["mesures"])); L = []
for deb in (True, False):
    L += [f"## {'Avec' if deb else 'Sans'} `Debugger.enable`", "", "| Chargement | Réponses venues de | " + " | ".join(l for _, l in CAS) + " |", "|---" * (len(CAS) + 2) + "|"]
    for c in CH:
        x = [m for m in d["mesures"] if m["debug"] == deb and m["chargement"] == c]; src = {m["source"] for m in x}
        if len(src) != 1 or len(x) != N * len(CAS): ech.append(f"{c} : provenances {src}, {len(x)} relevés")
        cel = []
        for k, _ in CAS:
            v = {(m["type"], m["ou"]) for m in x if m["cas"] == k}
            if len(v) != 1: ech.append(f"{c} {k} variable : {v}")
            cel.append(" ou ".join(f"attribuée (`{o}`)" if t == "script" and o.startswith("app.js") else f"perdue ({t}{', ' + o if o else ''})" for t, o in sorted(v)))
        L.append(f"| {c} | {', '.join(sorted(src))} | " + " | ".join(cel) + " |")
    L.append("")
if any(m["type"] != "script" for m in d["mesures"] if m["debug"] and m["cas"] == "direct" and m["chargement"] == CH[0]): ech.append("témoin direct non attribué")
T = ["# Résultats : initiateur d'une requête lancée après `scheduler.yield()`", "", f"Chrome {d['chrome']}, {N} passages, série du {d['date'][:10]}.", "", "Témoins : " + ("conformes, relevés identiques d'un passage à l'autre." if not ech else "EN ÉCHEC : " + " ; ".join(ech)), ""]
(ICI / "RESULTATS.md").write_text("\n".join(T + L), encoding="utf-8"); print("\n".join(T + L)); sys.exit(1 if ech else 0)
