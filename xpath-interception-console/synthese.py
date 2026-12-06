#!/usr/bin/env python3
"""Synthèse du banc xpath-interception-console : imprime RESULTATS.md depuis brut/serie-*.json."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.json"))[-1]
d = json.load(open(src)); M = d["mesures"]
ATT = {"evaluate": [d["xpath"]], "XPathEvaluator": [], "createExpression": [], "evaluate-pose-tardive": []}
par = {}
for m in M: par.setdefault(m["cas"], []).append(m)
temoins = [("le SDK du banc a placé son élément à chaque chargement (#zone + #insere)", all(m["place"] for m in M)),
           ("aucune exception à l'exécution de l'extrait", all(m["erreur"] is None for m in M)),
           ("témoin positif : document.evaluate intercepté, pose avant le SDK", all(m["xpath_releves"] == [d["xpath"]] for m in par["evaluate"])),
           ("témoin négatif : même API, extrait posé après le SDK, rien relevé", all(m["xpath_releves"] == [] for m in par["evaluate-pose-tardive"]))]
L = ["# Résultats : relever le XPath évalué par un SDK de placement, depuis la console\n",
     f"Série `{os.path.basename(src)}`, {d['date'][:10]}, {d['navigateur']} (sans affichage), {d['passages']} passages par cas, "
     f"onglet neuf par cas (charge au départ : {d.get('charge')}), extrait `extrait.js` évalué en mode console (`replMode`). Protocole : `PROTOCOLE.md`.\n", "## Témoins\n"]
L += [f"- {'OK' if v else 'ÉCHEC'} : {n}" for n, v in temoins]
L += ["", "## Par API d'évaluation\n", "| Cas | API du SDK | Extrait posé | XPath relevés (valeurs distinctes) | Conforme à l'attendu | Élément placé |", "|---|---|---|---|---|---|"]
for c, ms in par.items():
    vals = sorted({json.dumps(m["xpath_releves"], ensure_ascii=False) for m in ms})
    conf = sum(1 for m in ms if m["xpath_releves"] == ATT[c])
    L.append(f"| `{c}` | `{ms[0]['api']}` | {'après' if ms[0]['pose'] == 'apres' else ms[0]['pose']} le SDK | {', '.join('`'+v+'`' for v in vals)} | {conf}/{len(ms)} | {sum(m['place'] for m in ms)}/{len(ms)} |")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
