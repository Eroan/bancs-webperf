#!/usr/bin/env python3
"""Lit brut/serie.json et écrit RESULTATS.md. Sort en erreur si le témoin positif ne ressort pas."""
import json, statistics as st, sys
from pathlib import Path
ICI = Path(__file__).parent; d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8")); M = list(d["moteurs"]); X = d["medianes"]
V = list(X[M[0]]); base = V[0]; T = V[-1]; n = lambda v: f"{v:.1f}".replace(".", ",")
echecs = [m for m in M if st.median(X[m][T]) < 1.5 * st.median(X[m][base])]
P = d["parametres"]
L = ["# Résultats : coût des règles posées sur `*`", "", f"Série du {d['date']}, Playwright 1.65.0 : " + ", ".join(f"{m} {d['moteurs'][m]}" for m in M) + f". Page de {P['elements']} éléments, {P['passes']} passes de {P['recalculs']} recalculs complets.", "",
     "Témoin positif : " + ("conforme (au moins 1,5 fois la page sans règle dans chaque moteur)" if not echecs else "EN ÉCHEC : " + ", ".join(echecs)) + ".", "",
     "Repos de la machine : " + " ; ".join(f"{m} : {r.splitlines()[-1] if r else 'non relevé'}" for m, r in d["repos"].items()) + ".", "",
     "Médiane des passes en millisecondes, étendue entre parenthèses.", "", "| Règles | " + " | ".join(M) + " |", "|---|" + "---|" * len(M)]
L += [f"| {k.replace('*', chr(92) + '*')} | " + " | ".join(f"{n(st.median(X[m][k]))} ({n(min(X[m][k]))} à {n(max(X[m][k]))})" for m in M) + " |" for k in V]
(ICI / "RESULTATS.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("RESULTATS.md écrit"); sys.exit(1 if echecs else 0)
