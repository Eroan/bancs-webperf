#!/usr/bin/env python3
"""Lit brut/<état>.json et écrit RESULTATS.md. Sortie 1 : témoin en échec ou relevés variables."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent; ech = []; N = ["timer", "idle", "interaction", "hover"]
L = ["| `ng serve` | Affichés à 0,3 s | Affichés après 2,2 s sans geste | Affichés après clic et survol | Code reçu avant tout geste | Avertissement |", "|---|---|---|---|---|---|"]
for e, lib in (("hmr", "`--hmr`"), ("defaut", "sans option"), ("sans-hmr", "`--no-hmr`")):
    d = json.loads((ICI / "brut" / f"{e}.json").read_text()); v = {json.dumps({k: x[k] for k in x if k != "passage"}, ensure_ascii=False, sort_keys=True) for x in d["mesures"]}
    if len(v) != 1: ech.append(f"{e} : {len(v)} relevés différents")
    x = d["mesures"][-1]; li = lambda l: ", ".join(f"`{n}`" for n in l) or "aucun"
    if e == "sans-hmr" and "séparé" not in x["codeAvantGestes"].values(): ech.append("témoin : aucun fichier séparé sans HMR")
    L.append(f"| {lib} | {li(x['debut'])} | {li(x['repos'])} | {li(x['apresGestes'])} | " + ", ".join(f"`{n}` {x['codeAvantGestes'][n]}" for n in N) + f" | {', '.join(x['avertissements']) or 'aucun'} |")
T = ["# Résultats : `@defer` d'Angular sous rechargement à chaud", "", " ; ".join(" ".join(l.split()) for l in (ICI / "brut/versions.txt").read_text().splitlines() if l) + f" ; Chrome {d['chrome']} ; {len(d['mesures'])} passages, 2026-12-23.", "", "Témoins : " + ("conformes, relevés identiques d'un passage à l'autre." if not ech else "EN ÉCHEC : " + " ; ".join(ech)), ""]
(ICI / "RESULTATS.md").write_text("\n".join(T + L) + "\n", encoding="utf-8"); print("\n".join(T + L)); sys.exit(1 if ech else 0)
