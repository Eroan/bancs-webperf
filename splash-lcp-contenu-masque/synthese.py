#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (la plus récente, ou celle passée en argument) et écrit RESULTATS.md.
Chaque valeur reprise ailleurs sort d'ici."""
import json
import sys
from collections import OrderedDict
from pathlib import Path

ICI = Path(__file__).parent
series = sorted((ICI / "brut").glob("serie-*.json"))
source = Path(sys.argv[1]) if len(sys.argv) > 1 else (series[-1] if series else None)
if source is None:
    sys.exit("aucune série dans brut/")
d = json.loads(source.read_text(encoding="utf-8"))
MOTEURS = list(d["moteurs"])
N = d["passages"]
if not d["mesures"]:
    sys.exit("série vide")
valeurs = OrderedDict()
for m in d["mesures"]:
    valeurs.setdefault((m["famille"], m["cas"]), {}).setdefault(m["moteur"], []).append(m["valeur"])

def cellule(l):
    if not l:
        return "non relevé"
    u = list(dict.fromkeys(l))
    return u[0] if len(u) == 1 else "VARIABLE : " + " ; ".join(u)

variables = [f"{f} / {c} / {mo}" for (f, c), par in valeurs.items() for mo, l in par.items() if len(set(l)) != 1 or len(l) != N]
# Témoin : le cas « recouvert » doit donner une entrée LCP avant la sortie, sinon « après la sortie » ne prouve rien.
echecs = [f"{mo} : témoin recouvert sans LCP avant la sortie" for mo in MOTEURS
          if "avant la sortie" not in cellule(valeurs.get(("lcp", "recouvert"), {}).get(mo, []))]
TITRES = OrderedDict([
    ("lcp", "Dernière entrée `largest-contentful-paint`, selon la façon dont le préchargeur cache le contenu"),
    ("echec", "Script du préchargeur en échec (appel d'une fonction absente avant le retrait)"),
    ("releve", "Relevé des indicateurs de chargement et de leur profondeur sous `<body>`"),
])
L = ["# Résultats : préchargeur plein écran et LCP", "",
     f"Série `{source.name}` du {d['date'][:10]}, {N} passage(s) par moteur, Playwright {d['playwright']} ; préchargeur retiré {d['sortieMs']} ms après `load`.", "",
     "Moteurs lancés : " + ", ".join(f"{m} {v}" for m, v in d["moteurs"].items()) + ".", "",
     f"Relevés : {len(d['mesures'])}. Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". "
     + ("Chaque valeur est identique d'un passage à l'autre." if not variables else "Valeurs variables : " + " ; ".join(variables) + "."), "",
     "Cas : `recouvert` (voile `position: fixed` par-dessus un contenu rendu) ; `opacity`, `visibility`, `display` (contenu masqué par `opacity: 0`, `visibility: hidden` ou `display: none` jusqu'au retrait du préchargeur).", ""]
for f, titre in TITRES.items():
    lignes = [(c, par) for (ff, c), par in valeurs.items() if ff == f]
    if not lignes:
        continue
    L += [f"## {titre}", "", "| Cas | " + " | ".join(f"{m} {d['moteurs'][m]}" for m in MOTEURS) + " |", "|---|" + "---|" * len(MOTEURS)]
    for c, par in lignes:
        L.append(f"| `{c}` | " + " | ".join(cellule(par.get(m, [])) for m in MOTEURS) + " |")
    L.append("")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : {len(d['mesures'])} relevés, témoins {'conformes' if not echecs else 'EN ÉCHEC'}, {len(variables)} valeur(s) variable(s)")
sys.exit(1 if echecs else 0)
