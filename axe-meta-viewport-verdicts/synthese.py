#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie.json et écrit RESULTATS.md. Chaque verdict repris ailleurs sort d'ici."""
import json
import sys
from pathlib import Path

ICI = Path(__file__).parent
d = json.loads((ICI / "brut" / "serie.json").read_text(encoding="utf-8"))
V = d["versions"]
if not d["lignes"]:
    sys.exit("série vide")
temoin = next(l for l in d["lignes"] if l["contenu"] == "width=device-width, initial-scale=1")
echec = any(temoin["verdicts"][v] != "passe" for v in V) or not any(l["verdicts"][V[0]].startswith("échoue") for l in d["lignes"])
change = [l for l in d["lignes"] if l["verdicts"][V[0]].split(" ")[0] != l["verdicts"][V[1]].split(" ")[0]]
L = ["# Résultats : verdicts de la règle axe « meta-viewport » selon la version", "",
     f"Série du {d['date'][:10]}, Node {d['node']}. Règle `lib/checks/mobile/meta-viewport-scale-evaluate.js` d'axe-core, options par défaut (seuil de 2).", "",
     "Témoins : " + ("EN ÉCHEC" if echec else "conformes (la balise courante passe, un blocage du zoom échoue)") + ".", "",
     f"| Contenu de la balise viewport | axe-core {V[0]} | axe-core {V[1]} | Verdict changé |", "|---|---|---|---|"]
for l in d["lignes"]:
    a, b = l["verdicts"][V[0]], l["verdicts"][V[1]]
    L.append(f"| `{l['contenu'] or '(vide)'}` | {a} | {b} | {'oui' if a.split(' ')[0] != b.split(' ')[0] else 'non'} |")
L += ["", f"Verdicts changés entre {V[0]} et {V[1]} : " + (" ; ".join(f"`{l['contenu']}`" for l in change) or "aucun") + ".", ""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit : {len(d['lignes'])} contenus, {len(change)} verdict(s) changé(s), témoins {'EN ÉCHEC' if echec else 'conformes'}")
sys.exit(1 if echec else 0)
