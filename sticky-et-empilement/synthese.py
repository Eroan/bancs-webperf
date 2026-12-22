#!/usr/bin/env python3
"""Lit brut/serie.json et écrit RESULTATS.md. Sort en erreur si un témoin échoue."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent
d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8")); M = list(d["moteurs"])
T = "témoin : parent haut, aucun overflow"; TZ = "témoin : aucune déclaration"
echecs = [f"{m} sticky" for m in M if d["sticky"][m][T] != 0] + [f"{m} empilement" for m in M if d["empilement"][m][TZ] != "e" or d["empilement"][m]["isolation: isolate"] != "b"]
col = lambda y: "colle" if y == 0 else f"ne colle pas ({y} px)"
emp = lambda x: {"e": "non", "b": "oui"}.get(x, x)
L = ["# Résultats : `position: sticky` qui ne colle pas, `z-index` sans effet", "",
     f"Série du {d['date']}, Playwright 1.65.0 : " + ", ".join(f"{m} {d['moteurs'][m]}" for m in M) + ".", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ".", "",
     "## Élément collant après 600 px de défilement", "", "| Cas | " + " | ".join(M) + " |", "|---|" + "---|" * len(M)]
L += [f"| {k} | " + " | ".join(col(d["sticky"][m][k]) for m in M) + " |" for k in d["sticky"][M[0]]]
L += ["", "## Contexte d'empilement créé par la déclaration du parent", "",
      "« oui » : l'enfant en `z-index: 9999` passe sous le voisin en `z-index: 1`, son `z-index` ne vaut plus que dans son parent.", "",
      "| Déclaration sur le parent | " + " | ".join(M) + " |", "|---|" + "---|" * len(M)]
L += [f"| `{k}` | " .replace("`témoin : aucune déclaration`", "témoin : aucune déclaration") + " | ".join(emp(d["empilement"][m][k]) for m in M) + " |" for k in d["empilement"][M[0]]]
L += ["", "## Couche supérieure", "", "| Cas | " + " | ".join(M) + " |", "|---|" + "---|" * len(M)]
L += [f"| {k} : élément au point commun | " + " | ".join({"d": "le popover", "b": "le voisin"}.get(d["divers"][m][k], str(d["divers"][m][k])) for m in M) + " |" for k in d["divers"][M[0]]]
(ICI / "RESULTATS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("RESULTATS.md écrit : témoins " + ("conformes" if not echecs else "EN ÉCHEC")); sys.exit(1 if echecs else 0)
