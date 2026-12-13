#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (la plus récente, ou celle passée en argument) et écrit RESULTATS.md.
Sort en erreur si un témoin échoue ou si un verdict (événement survenu ou non dans la fenêtre) varie d'un passage à
l'autre. Les durées sont des médianes ; chaque valeur reprise ailleurs sort d'ici."""
import json
import statistics
import sys
from collections import OrderedDict
from pathlib import Path

ICI = Path(__file__).parent
series = sorted((ICI / "brut").glob("serie-*.json"))
source = Path(sys.argv[1]) if len(sys.argv) > 1 else (series[-1] if series else None)
if source is None:
    sys.exit("aucune série dans brut/")
d = json.loads(source.read_text(encoding="utf-8"))
M = d["mesures"]
if not M:
    sys.exit("série vide")
MOTEURS = ["chrome", "firefox", "webkit"]
cas = list(OrderedDict.fromkeys(m["cas"] for m in M))
echecs, variables = [], []


def cellule(l, cle, fenetre):
    v = [m.get(cle) for m in l]
    if len({x is None for x in v}) != 1:
        variables.append(f"{l[0]['moteur']} / {l[0]['cas']} / {cle}")
    if all(x is None for x in v):
        return f"aucun en {fenetre} s"
    return f"{statistics.median(x for x in v if x is not None):.0f} ms"


L = ["# Résultats : ressource tierce dont le serveur ne répond jamais (point de défaillance unique côté front)", "",
     f"Série `{source.name}` du {d['date'][:10]}, {d['passages']} passage(s), fenêtre d'observation de {d['fenetre']} s "
     f"({d['fenetreDns']} s pour le cas de l'adresse non routable), Playwright {d['playwright']} : "
     + ", ".join(f"{k} {d['versions'][k]}" for k in MOTEURS) + " (Chrome stable installé, Firefox et WebKit de Playwright). "
     "Le serveur du tiers accepte la connexion et ne répond jamais. Durées : médianes, tous les cas d'un moteur tournant en parallèle.", ""]
corps = []
for mo in MOTEURS:
    corps += [f"## {mo} {d['versions'][mo]}", "", "| Cas | Premier rendu (FCP) | `DOMContentLoaded` | `load` | Document analysé jusqu'au bout |", "|---|---|---|---|---|"]
    for c in cas:
        l = [m for m in M if m["moteur"] == mo and m["cas"] == c]
        if not l:
            continue
        if any("erreur" in m for m in l):
            echecs.append(f"{mo} / {c} : lecture en erreur")
            continue
        fen = l[0]["fenetre"]
        fin = {m["finAnalysee"] for m in l}
        if len(fin) != 1:
            variables.append(f"{mo} / {c} / analyse")
        ligne = [cellule(l, "fcp", fen), cellule(l, "dcl", fen), cellule(l, "load", fen), "oui" if fin == {True} else "non"]
        if c == "temoin sans tiers" and ("aucun" in " ".join(ligne) or fin != {True}):
            echecs.append(f"{mo} : le témoin sans tiers n'a pas rendu, ou sans DOMContentLoaded ou load")
        corps.append(f"| {c} | " + " | ".join(ligne) + " |")
    corps.append("")
L += ["Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". "
      + ("Chaque verdict (survenu ou non dans la fenêtre) est identique d'un passage à l'autre." if not variables else "Verdicts variables : " + " ; ".join(variables) + "."), ""] + corps
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : témoins {'conformes' if not echecs else 'EN ÉCHEC'}, {len(variables)} verdict(s) variable(s)")
for e in echecs + variables:
    print("  -", e)
sys.exit(1 if echecs or variables else 0)
