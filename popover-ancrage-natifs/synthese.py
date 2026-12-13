#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie.json (ou le fichier passé en argument) et écrit RESULTATS.md, un tableau par
test, une ligne par relevé, une colonne par moteur. Chaque valeur reprise ailleurs sort d'ici."""
import json
import sys
from pathlib import Path

ICI = Path(__file__).parent
source = Path(sys.argv[1]) if len(sys.argv) > 1 else ICI / "brut" / "serie.json"
d = json.loads(source.read_text(encoding="utf-8"))
MOTEURS = list(d["moteurs"])

def aplatir(x, pre=""):
    out = {}
    if isinstance(x, dict):
        for k, v in x.items():
            out.update(aplatir(v, f"{pre}.{k}" if pre else k))
    else:
        out[pre] = json.dumps(x, ensure_ascii=False) if isinstance(x, (list, bool)) or x is None else str(x)
    return out

L = ["# Résultats : Popover API, popovers imbriqués, ancrage CSS et repli", "",
     f"Série du {d['date'][:10]}, Playwright {d['playwright']}. Moteurs lancés : " + ", ".join(f"{m} {v}" for m, v in d["moteurs"].items()) + ".", "",
     "Un relevé absent pour un moteur est noté « non relevé » (arbre d'accessibilité : Chrome seulement, par le protocole DevTools).", ""]
erreurs, total = [], 0
for test, par in d["tests"].items():
    plats = {m: aplatir(par.get(m, {})) for m in MOTEURS}
    for m in MOTEURS:
        if "erreur" in plats[m]:
            erreurs.append(f"{test} / {m} : {plats[m]['erreur'][:120]}")
    cles = list(dict.fromkeys(k for m in MOTEURS for k in plats[m]))
    total += sum(len(p) for p in plats.values())
    L += [f"## Test `{test}` (`tests-{test}.mjs`, page `www/{test}.html`)", "", "| Relevé | " + " | ".join(MOTEURS) + " | Identique |", "|---|" + "---|" * (len(MOTEURS) + 1)]
    for k in cles:
        vals = [plats[m].get(k, "non relevé") for m in MOTEURS]
        presents = [v for v in vals if v != "non relevé"]
        L.append(f"| `{k}` | " + " | ".join(v.replace("|", "\\|")[:90] for v in vals) + f" | {'oui' if len(set(presents)) == 1 and len(presents) == len(MOTEURS) else 'non'} |")
    L.append("")
if total == 0:
    sys.exit("aucun relevé")
L.insert(4, f"Relevés : {total}. Erreurs de test : " + ("aucune" if not erreurs else " ; ".join(erreurs)) + ".")
L.insert(5, "")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit : {total} relevés, {len(erreurs)} erreur(s)")
sys.exit(1 if erreurs else 0)
