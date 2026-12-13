#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (la plus récente, ou celle passée en argument) et écrit RESULTATS.md.
Sort en erreur si un témoin échoue ou si un relevé varie d'un passage à l'autre. Chaque valeur reprise ailleurs sort d'ici."""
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
if not d["mesures"]:
    sys.exit("série vide")
CHAMPS = OrderedDict([("variableVueParLaPage", "`typeof` de la variable, lu par le premier script de la page"),
                      ("compteurLuParLePremierScript", "Compteur lu par le premier script de la page"), ("compteurFinal", "Compteur après chargement"),
                      ("paddingCalcule", "`padding-top` calculé après l'écriture de 50px par la page"),
                      ("couleurDuStyleInjecte", "Couleur du texte (style injecté : rgb(1, 2, 3))"),
                      ("contourDeLaFeuilleConstruite", "Couleur du contour (feuille construite : rgb(4, 5, 6))")])
par = OrderedDict()
for m in d["mesures"]:
    par.setdefault(m["cas"], []).append(tuple(str(m[c]) for c in CHAMPS))
variables = [c for c, l in par.items() if len(set(l)) != 1 or len(l) != d["passages"]]
t = par["temoin sans script"][0]
echecs = [] if t[0] == "undefined" and t[3] == "50px" else ["le témoin sans script ne rend pas undefined et 50px"]
L = ["# Résultats : mondes d'exécution d'un script d'initialisation posé par le protocole DevTools", "",
     f"Série `{source.name}` du {d['date'][:10]}, {d['passages']} passage(s), Chrome {d['chrome']} par Playwright {d['playwright']}.", "",
     "Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". "
     + ("Chaque relevé est identique d'un passage à l'autre." if not variables else "Relevés variables : " + " ; ".join(variables) + "."), "",
     "| Cas | " + " | ".join(CHAMPS.values()) + " |", "|---|" + "---|" * len(CHAMPS)]
for cas, l in par.items():
    L.append(f"| {cas} | " + " | ".join(l[0]) + " |")
L.append("")
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : témoins {'conformes' if not echecs else 'EN ÉCHEC'}, {len(variables)} relevé(s) variable(s)")
sys.exit(1 if echecs or variables else 0)
