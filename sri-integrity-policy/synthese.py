#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (la plus récente, ou celle passée en argument) et écrit RESULTATS.md.
Sort en erreur si un témoin échoue ou si un relevé (scripts exécutés, style, rapports, messages) varie d'un passage
à l'autre. Chaque valeur reprise ailleurs sort d'ici."""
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
M = d["mesures"]
if not M:
    sys.exit("série vide")
MOTEURS = list(d["versions"])
cas = list(OrderedDict.fromkeys(m["cas"] for m in M))
POL = [c for c in cas if "olitique" in c or "Policy" in c]
SRI = [c for c in cas if c not in POL]
echecs, variables = [], []


def un(mo, c):
    l = [m for m in M if m["moteur"] == mo and m["cas"] == c]
    cles = {json.dumps([m["executes"], m["styleApplique"], sorted({(r["type"], r["reportOnly"]) for r in m["rapports"]}), m["messages"]], sort_keys=True, ensure_ascii=False) for m in l}
    if len(cles) != 1 or len(l) != d["passages"]:
        variables.append(f"{mo} / {c}")
    return l[0]


L = ["# Résultats : Subresource Integrity et en-tête Integrity-Policy", "",
     f"Série `{source.name}` du {d['date'][:10]}, {d['passages']} passage(s), Playwright {d['playwright']} : "
     + ", ".join(f"{k} {v}" for k, v in d["versions"].items()) + " (Chrome stable installé, Firefox et WebKit de Playwright). "
     "Deux origines locales : `<site>` (la page) et `<cdn>` (le fichier). Messages relevés aux niveaux erreur et avertissement de la console.", ""]
corps = ["## Attribut `integrity`", "", "| Cas | " + " | ".join(MOTEURS) + " |", "|---|" + "---|" * len(MOTEURS)]
for c in SRI:
    cel = []
    for mo in MOTEURS:
        m = un(mo, c)
        if "style" in c:
            v = "appliquée" if m["styleApplique"] else "non appliquée"
        else:
            v = "exécuté" if m["executes"] == ["x"] else "bloqué"
        if "témoin" in c and v not in ("exécuté", "appliquée"):
            echecs.append(f"{mo} / {c}")
        cel.append(v)
    corps.append(f"| {c} | " + " | ".join(cel) + " |")
corps += ["", "### Messages de console, par moteur", ""]
for mo in MOTEURS:
    corps += [f"#### {mo} {d['versions'][mo]}", "", "| Cas | Messages |", "|---|---|"]
    for c in SRI:
        m = un(mo, c)
        corps.append(f"| {c} | " + (" ; ".join(f"`{x}`" for x in m["messages"]) or "aucun") + " |")
    corps.append("")
NOMS = OrderedDict([("sans-integrity", "même origine, sans `integrity`"), ("integrity-sans-crossorigin", "même origine, `integrity` sans `crossorigin`"),
                    ("integrity-crossorigin-meme-origine", "même origine, `integrity` et `crossorigin`"),
                    ("integrity-crossorigin-autre-origine", "autre origine, `integrity` et `crossorigin`"), ("script-en-ligne", "script en ligne")])
corps += ["## En-tête `Integrity-Policy: blocked-destinations=(script)`", ""]
for c in POL:
    corps += [f"### {c}", "", "| Script | " + " | ".join(MOTEURS) + " |", "|---|" + "---|" * len(MOTEURS)]
    for k, lib in NOMS.items():
        cel = []
        for mo in MOTEURS:
            v = "exécuté" if k in un(mo, c)["executes"] else "bloqué"
            if "témoin" in c and v != "exécuté":
                echecs.append(f"{mo} / {c} / {k}")
            cel.append(v)
        corps.append(f"| {lib} | " + " | ".join(cel) + " |")
    rap = []
    for mo in MOTEURS:
        m = un(mo, c)
        r = sorted({f"{t}, reportOnly {str(ro).lower()}" for t, ro in {(x["type"], x["reportOnly"]) for x in m["rapports"]}})
        rap.append(" ; ".join(r) or ("aucun" if not m["reportingObserver"] else m["reportingObserver"]))
    corps.append("| Rapports reçus par un `ReportingObserver` de la page | " + " | ".join(rap) + " |")
    corps.append("| Messages de console | " + " | ".join(str(len(un(mo, c)["messages"])) for mo in MOTEURS) + " |")
    corps.append("")
    for mo in MOTEURS:
        for x in un(mo, c)["messages"]:
            corps.append(f"- {mo} : `{x}`")
    corps.append("")
L += ["Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". "
      + ("Chaque relevé est identique d'un passage à l'autre." if not variables else "Relevés variables : " + " ; ".join(variables) + "."), ""] + corps
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : témoins {'conformes' if not echecs else 'EN ÉCHEC'}, {len(variables)} relevé(s) variable(s)")
for e in echecs + variables:
    print("  -", e)
sys.exit(1 if echecs or variables else 0)
