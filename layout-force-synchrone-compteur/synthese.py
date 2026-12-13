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
N = d["passages"]
if not d["mesures"]:
    sys.exit("série vide")
valeurs = OrderedDict()
for m in d["mesures"]:
    valeurs.setdefault((m["moteur"], m["famille"], m["cas"]), []).append(m["valeur"])

def cellule(l):
    u = list(dict.fromkeys(l))
    return u[0] if len(u) == 1 else "VARIABLE : " + " ; ".join(u)

variables = [" / ".join(k) for k, l in valeurs.items() if len(set(l)) != 1]
echecs = []
temoin = valeurs.get(("chrome", "compteur", "aucune"), [])
if len(temoin) != N or set(temoin) != {"0 mise(s) en page après l'image suivante, somme des hauteurs lues 0"}:
    echecs.append("témoin sans écriture ni lecture ≠ 0 mise en page")
if not any(k[1] == "loaf" and "entrée" in k[2] and "rapportée (True)".lower() in cellule(l).lower() for k, l in valeurs.items()):
    echecs.append("aucune entrée long-animation-frame rapportée")

TITRES = OrderedDict([
    ("compteur", f"Compteur `LayoutCount` du protocole DevTools, {d['elements']} éléments"),
    ("loaf", "Entrée `long-animation-frame` de la même variante jouée dans une tâche de plus de 50 ms"),
    ("prise-en-charge", "Prise en charge de l'API hors Chromium"),
])
L = ["# Résultats : mises en page forcées, compteur et Long Animation Frames", "",
     f"Série `{source.name}` du {d['date'][:10]}, {N} passage(s), Playwright {d['playwright']}.", "",
     "Moteurs lancés : " + ", ".join(f"{m} {v}" for m, v in d["moteurs"].items()) + ".", "",
     f"Relevés : {len(d['mesures'])}. Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". "
     + ("Chaque valeur est identique d'un passage à l'autre." if not variables else "Valeurs variables d'un passage à l'autre : " + " ; ".join(variables) + "."), "",
     "Variantes : `aucune` (témoin, ni écriture ni lecture) ; `melee` (pour chaque élément, `classList.add('open')` puis `offsetHeight`) ; "
     "`lecturesAvant` (toutes les lectures, puis toutes les écritures) ; `ecrituresAvant` (toutes les écritures, puis toutes les lectures).", ""]
for f, titre in TITRES.items():
    lignes = [(k, l) for k, l in valeurs.items() if k[1] == f]
    if not lignes:
        continue
    L += [f"## {titre}", "", "| Moteur | Cas | Valeur |", "|---|---|---|"]
    for (mo, _, c), l in lignes:
        L.append(f"| {mo} {d['moteurs'][mo]} | `{c}` | {cellule(l)} |")
    L.append("")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : {len(d['mesures'])} relevés, témoins {'conformes' if not echecs else 'EN ÉCHEC'}, {len(variables)} valeur(s) variable(s)")
sys.exit(1 if echecs else 0)
