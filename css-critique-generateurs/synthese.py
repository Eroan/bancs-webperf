#!/usr/bin/env python3
"""Lit brut/serie.json et écrit RESULTATS.md. Sort en erreur si un témoin échoue."""
import json, sys
from pathlib import Path
ICI = Path(__file__).parent; d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8")); M = d["mesures"]
pos = [k for k in M if k.startswith("témoin :")][0]; neg = [k for k in M if k.startswith("témoin négatif")][0]
echecs = ([pos] if sum(M[pos]["ecarts"].values()) else []) + ([neg] if not sum(M[neg]["ecarts"].values()) else [])
LARG = list(M[pos]["ecarts"])
L = ["# Résultats : CSS critique d'une page Bootstrap, trois générateurs", "", f"Série du {d['date']} : " + ", ".join(f"{k} {v}" for k, v in d["versions"].items()) + ".", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ".", "",
     "Écart : élément du premier écran (800 px de haut) dont la position ou la taille diffère de plus d'un pixel du rendu avec la feuille entière.", "",
     "| Générateur | CSS (octets) | gzip -9 | " + " | ".join(f"écarts à {w} px" for w in LARG) + " | Règles du bas de page gardées |", "|---|---|---|" + "---|" * (len(LARG) + 1)]
L += [f"| {k} | {m['octets']} | {m['gzip']} | " + " | ".join(str(m["ecarts"][w]) for w in LARG) + f" | {', '.join(f'`{x}`' for x in m['bas_de_page']) or 'aucune'} |" for k, m in M.items()]
L += ["", "Exemples d'éléments en écart :", ""] + [f"- {k} : " + " ; ".join(f"`{x}`" for x in m["exemples"]) for k, m in M.items() if m["exemples"]]
(ICI / "RESULTATS.md").write_text("\n".join(L) + "\n", encoding="utf-8"); print("RESULTATS.md écrit : témoins " + ("conformes" if not echecs else "EN ÉCHEC")); sys.exit(1 if echecs else 0)
