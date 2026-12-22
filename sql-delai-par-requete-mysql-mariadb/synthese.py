#!/usr/bin/env python3
"""Lit brut/releve.tsv, écrit RESULTATS.md."""
from pathlib import Path

ICI = Path(__file__).parent
R = [l.split("\t") for l in (ICI / "brut/releve.tsv").read_text(encoding="utf-8").splitlines()]
for m, e, v, _ in R:
    if "témoin" in e and not v.startswith("non coupée"):
        raise SystemExit(f"TÉMOIN EN ÉCHEC : {m} {v}")
L = ["# Résultats : borner la durée d'une requête sous MySQL et sous MariaDB", "", "| Moteur | Écriture | Verdict | Message ou avertissement |", "|---|---|---|---|"]
L += [f"| {m} | `{e}` | {v} | {s.strip().replace('|', chr(92) + '|') or 'aucun'} |" for m, e, v, s in R]
(ICI / "RESULTATS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
