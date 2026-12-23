#!/usr/bin/env python3
"""Lit brut/<moteur>.json et écrit RESULTATS.md. Sortie 1 : témoin en échec, widget non prêt ou relevés variables."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent; ech = []; L = ["| Moteur | Cas | Cadres vus par la page / présents | `activeElement` au premier appui sur Tab | Dans `blur`, tout de suite | Dans `blur`, après `setTimeout(…, 0)` |", "|---|---|---|---|---|---|"]
for m in ("chrome", "firefox", "webkit"):
    d = json.loads((ICI / "brut" / f"{m}.json").read_text()); N = d["passages"]
    for cas in dict.fromkeys(x["cas"] for x in d["mesures"]):
        x = [y for y in d["mesures"] if y["cas"] == cas]; tem = cas.startswith("témoin")
        if len(x) != N or not all(y["pret"] and y["cadresCDP"] == 1 for y in x): ech.append(f"{m} {cas} : widget non prêt")
        nom = lambda s: s.split(" ")[0].split("#")[0]
        v = {(y["cadres"], y["cadresCDP"], nom(y["suite"][0]), *(next((nom(e) for t, e in y["journal"] if t == k), "?") for k in ("blur immédiat", "blur + 0 ms"))) for y in x}
        if len(v) != 1: ech.append(f"{m} {cas} variable : {v}")
        a, b, c, e, f = sorted(v)[0]
        if tem and c != "IFRAME": ech.append(f"{m} : témoin lu {c}")
        L.append(f"| {m} {d['moteurs'][m]} | {cas} | {a} / {b} | `{c}` | `{e}` | `{f}` |")
T = ["# Résultats : élément actif quand le focus entre dans un widget Turnstile", "", f"{N} passages, série du {d['date'][:10]}.", "", "Témoins : " + ("conformes, relevés identiques d'un passage à l'autre." if not ech else "EN ÉCHEC : " + " ; ".join(ech)), ""]
(ICI / "RESULTATS.md").write_text("\n".join(T + L) + "\n", encoding="utf-8"); print("\n".join(T + L)); sys.exit(1 if ech else 0)
