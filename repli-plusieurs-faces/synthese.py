#!/usr/bin/env python3
"""Imprime et écrit RESULTATS.md depuis brut/<série>.json."""
import json, os, sys
d = json.load(open(sys.argv[1]))
ATT = {"android": ("times", 1.1), "aucune": ("courier", 1), "double": ("arial", 1.2), "inverse": ("times", 1.1), "simple": ("arial", 1.2),
       "gras": ("arialgras", 1.2), "graisse600": ("arialgras", 1.2), "graisse500": ("arial", 1.2)}
L = ["# Résultats : plusieurs `@font-face` à source `local()` sous un même nom\n",
     f"Série : `{os.path.basename(sys.argv[1])}`. " + ", ".join(f"{m['moteur']} {m['version']}" for m in d) + ". Protocole et attendus : `PROTOCOLE.md`.\n",
     "| Cas | " + " | ".join(m["moteur"] for m in d) + " |", "|---|" + "---|" * len(d)]
ko = 0
for k, (ref, c) in ATT.items():
    cel = []
    for m in d:
        a = m["ref"][ref] * c; e = (m["cas"][k] / a - 1) * 100; ok = abs(e) < 0.1; ko += not ok
        cel.append(f"{'conforme' if ok else 'ÉCART'} ({m['cas'][k]:.1f} px pour {a:.1f})")
    L.append(f"| {k} | " + " | ".join(cel) + " |")
L.append(f"\nÉcarts à l'attendu : {ko} sur {len(ATT) * len(d)}.")
open("RESULTATS.md", "w").write("\n".join(L) + "\n"); print("\n".join(L))
