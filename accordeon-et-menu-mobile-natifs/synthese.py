#!/usr/bin/env python3
"""Lit brut/serie.json et écrit RESULTATS.md. Sort en erreur si un témoin échoue."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent
d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8"))
M = list(d["moteurs"]); R = d["releves"]
def v(x): return "non relevé" if x is None else {True: "oui", False: "non"}.get(x, str(x)) if isinstance(x, bool) else str(x)
temoins = {"clic question 1": lambda x: "q1" in x, "ancre #danscache dans hidden simple : révélé": lambda x: x is False, "menu : ouvert au clavier": lambda x: x is True}
echecs = [f"{m} / {k}" for m in M for k, f in temoins.items() if not f(R[m][k])]
cles = list(dict.fromkeys(k for m in M for k in R[m]))
L = ["# Résultats : accordéon en `<details>` et menu mobile en `popover`", "",
     f"Série du {d['date']}, Playwright 1.65.0 : " + ", ".join(f"{m} {d['moteurs'][m]}" for m in M) + ".", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ".", "",
     "| Relevé | " + " | ".join(M) + " |", "|---|" + "---|" * len(M)]
L += [f"| {k} | " + " | ".join(v(R[m].get(k)).replace("|", "/") for m in M) + " |" for k in cles]
(ICI / "RESULTATS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("RESULTATS.md écrit : témoins " + ("conformes" if not echecs else "EN ÉCHEC")); sys.exit(1 if echecs else 0)
