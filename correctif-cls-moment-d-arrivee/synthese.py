#!/usr/bin/env python3
"""Lit la série la plus récente de brut/ (ou celle passée en argument) et écrit RESULTATS.md.
Sort en erreur sur un écart à l'attendu, un passage manquant ou un relevé qui varie d'un passage à l'autre."""
import json
import math
import sys
from pathlib import Path

ICI = Path(__file__).parent
series = sorted((ICI / "brut").glob("serie-*.json"), key=lambda f: json.loads(f.read_text(encoding="utf-8"))["date"])
if len(sys.argv) < 2 and not series:
    sys.exit("aucune série dans brut/")
source = Path(sys.argv[1]) if len(sys.argv) > 1 else series[-1]
d = json.loads(source.read_text(encoding="utf-8"))
NB_CAS = 13
CORRECTIF = {"temoin": "aucun", "ecourte": "aucun, relevé arrêté au titre visible",
             "tardif": "`aspect-ratio`, posé 1 s après la fin du défilement",
             "apres-load": "`aspect-ratio`, posé juste après `load`",
             "initialisation": "`aspect-ratio`, balise `<style>` posée par script d'initialisation",
             "feuille-construite": "`aspect-ratio`, extrait publié (feuille construite, script d'initialisation)",
             "feuille": "`aspect-ratio`, dans la feuille de la page",
             "min-height": "`min-height: 180px`, dans la feuille de la page"}


def releve(m):
    comptees = [e for e in m["entrees"] if not e["entreeRecente"]]
    cls = sum(e["valeur"] for e in comptees)
    dep = sum(s["apres"] - s["avant"] for e in comptees for s in e["sources"] if s["noeud"] == "produits")
    if not comptees:
        quand = "aucun"
    elif m["image"] is not None and all(e["t"] < m["image"] for e in comptees):
        quand = "avant l'image"
    else:
        quand = "à l'image"
    return {"cls": f"{cls:.3f}", "dep": math.floor(dep + 0.5), "quand": quand, "bloc": m["hauteurBloc"], "ratio": m["ratio"],
            "images": m["images"], "ecartees": len(m["entrees"]) - len(comptees), "titre": m["titreVisible"]}


par = {}
for m in d["mesures"]:
    par.setdefault(m["cas"], []).append(releve(m))


def conforme(nom, r):
    cas, pos = nom.split("/")
    sans_ratio = cas in ("temoin", "ecourte", "min-height")
    lieu = (r["titre"] and r["ecartees"] == 0 and r["images"] == (0 if cas == "ecourte" else 1)
            and (r["ratio"] != "4 / 3") == sans_ratio)
    if cas == "temoin":
        ok = float(r["cls"]) > 0.1 and r["quand"] == "à l'image"
    elif cas == "tardif" or nom == "apres-load/haut":
        ok = r["cls"] == par[f"temoin/{pos}"][0]["cls"] and r["quand"] == "avant l'image"
    elif cas == "min-height":
        ok = 0 < float(r["cls"]) < 0.1 and r["dep"] > 0
    else:
        ok = r["cls"] == "0.000"
    return lieu and ok


echecs = [f"{c} : {len(v)} passage(s) sur {d['passages']}" for c, v in par.items() if len(v) != d["passages"]]
if len(par) != NB_CAS:
    echecs.append(f"{len(par)} cas sur {NB_CAS}")
variables = [c for c, v in par.items() if any(r != v[0] for r in v)]
lignes = []
for nom, v in par.items():
    cas, pos = nom.split("/")
    r, ok = v[0], all(conforme(nom, x) for x in v)
    if not ok:
        echecs.append(f"{nom} : écart à l'attendu")
    place = "visible d'emblée" if pos == "haut" else "sous la ligne de flottaison"
    lignes.append(f"| {place} | `{cas}` | {CORRECTIF[cas]} | {r['cls'].replace('.', ',')} | {r['dep']} px | {r['quand']} "
                  f"| {r['bloc']} px | {'oui' if ok else 'NON'} |")
bilan = "Tous les cas sont conformes à l'attendu." if not echecs else "ÉCARTS : " + " ; ".join(echecs) + "."
stable = "Chaque relevé est identique d'un passage à l'autre." if not variables else "Relevés variables : " + ", ".join(variables) + "."
L = ["# Résultats : un correctif de décalage selon le moment où il arrive", "",
     f"Série `{source.name}` du {d['date'][:10]}, {d['passages']} passages par cas, Chrome {d['chrome']} par Playwright "
     f"{d['playwright']}, sans fenêtre, 390 x 844.", "",
     f"Fichier produit par `synthese.py`. {bilan} {stable}", "",
     "| Position du bloc | Cas | Correctif | CLS | Déplacement visible des liens | Moment du décalage | Hauteur finale du bloc | Conforme |",
     "|---|---|---|---|---|---|---|---|", *lignes, ""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit : {len(echecs)} écart(s), {len(variables)} relevé(s) variable(s)")
sys.exit(1 if echecs or variables else 0)
