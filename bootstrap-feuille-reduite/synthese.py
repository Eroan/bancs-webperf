#!/usr/bin/env python3
"""Lit brut/serie.json et écrit RESULTATS.md. Sort en erreur si un témoin échoue (classe du HTML gardée partout, classe absente retirée par PurgeCSS)."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent; d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8")); M = d["mesures"]; C = list(next(iter(M.values()))["classes"])
echecs = [k for k, m in M.items() if not m["classes"][C[0]] or (k.startswith("PurgeCSS") and m["classes"][C[3]])]
base = M["bootstrap.min.css entier"]["gzip"]
L = ["# Résultats : réduire la feuille de Bootstrap", "", f"Série du {d['date']} : " + ", ".join(f"{k} {v}" for k, v in d["versions"].items()) + ". Page d'essai : `page.html` et `page.js`.", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ".", "",
     "| Feuille | Octets minifiés | gzip -9 | Part du gzip d'origine | " + " | ".join(C) + " |", "|---|---|---|---|" + "---|" * len(C)]
L += [f"| {k} | {m['octets']} | {m['gzip']} | {round(100 * m['gzip'] / base)} % | " + " | ".join("gardée" if m["classes"][c] else "absente" for c in C) + " |" for k, m in M.items()]
(ICI / "RESULTATS.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("RESULTATS.md écrit : témoins " + ("conformes" if not echecs else "EN ÉCHEC")); sys.exit(1 if echecs else 0)
