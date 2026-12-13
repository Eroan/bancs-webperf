#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie.json et écrit RESULTATS.md. Sort en erreur si un témoin échoue :
l'utilitaire du site doit sortir partout, ceux de la bibliothèque ne doivent pas sortir quand sa feuille n'est pas importée."""
import json
import sys
from pathlib import Path

ICI = Path(__file__).parent
d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8"))
M = d["mesures"]
if not M:
    sys.exit("série vide")
echecs = [m["entree"] for m in M if not m["utilitaire_du_site"]]
echecs += [m["entree"] for m in M if "sans la bibliotheque" in m["entree"] and m["utilitaires_de_la_bibliotheque"]]
L = ["# Résultats : `@source` déclaré par une bibliothèque installée sous `node_modules`, Tailwind CSS " + d["tailwindcss"], "",
     f"Série du {d['date']}, CLI `@tailwindcss/cli` {d['tailwindcss']}. La bibliothèque fictive, présente seulement sous `projet/node_modules/`, "
     "porte une feuille `index.css` qui déclare `@source './components'` ; son composant emploie deux utilitaires que le site n'emploie pas.", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ".", "",
     "| Feuille d'entrée | Utilitaire du site généré (témoin) | Utilitaires de la bibliothèque générés | CSS produit (octets) |", "|---|---|---|---|"]
for m in M:
    L.append(f"| {m['entree']} | {'oui' if m['utilitaire_du_site'] else 'non'} | {'oui' if m['utilitaires_de_la_bibliotheque'] else 'non'} | {m['octets']} |")
L += ["", "Feuilles d'entrée :", ""]
for m in M:
    L += [f"- {m['entree']} :", "", "```css", m["css"].rstrip(), "```", ""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print("RESULTATS.md écrit : témoins " + ("conformes" if not echecs else "EN ÉCHEC"))
sys.exit(1 if echecs else 0)
