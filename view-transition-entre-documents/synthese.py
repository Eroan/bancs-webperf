#!/usr/bin/env python3
"""Synthèse du banc : lit brut/serie-*.json (la plus récente, ou celle passée en argument) et écrit RESULTATS.md.
Sort en erreur si un témoin échoue ou si un relevé varie d'un passage à l'autre. Témoins, dans chaque moteur qui
expose pagereveal : transition présente quand les deux pages sont inscrites, absente quand aucune ne l'est."""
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
CLES = ["evenementExpose", "pagereveal", "viewTransition", "ready", "finished"]
echecs, variables = [], []


def un(mo, c):
    l = [m for m in M if m["moteur"] == mo and m["cas"] == c]
    if len({json.dumps([m.get(k) for k in CLES], ensure_ascii=False) for m in l}) != 1 or len(l) != d["passages"]:
        variables.append(f"{mo} / {c}")
    return l[0]


def dit(m):
    if not m["pagereveal"]:
        return "`pagereveal` non émis"
    if not m.get("viewTransition"):
        return "`pagereveal` émis, sans transition"
    return f"transition, `ready` {m.get('ready')}, `finished` {m.get('finished')}"


L = ["# Résultats : transition de vue entre deux documents (`@view-transition { navigation: auto }`)", "",
     f"Série `{source.name}` du {d['date'][:10]}, {d['passages']} passage(s), Playwright {d['playwright']} : "
     + ", ".join(f"{k} {v}" for k, v in d["versions"].items()) + " (Chrome stable installé, Firefox et WebKit de Playwright).", ""]
corps = ["| Cas | " + " | ".join(MOTEURS) + " |", "|---|" + "---|" * len(MOTEURS)]
for c in cas:
    corps.append(f"| {c} | " + " | ".join(dit(un(mo, c)) for mo in MOTEURS) + " |")
corps += ["", "| Moteur | `onpagereveal` exposé par `window` |", "|---|---|"]
for mo in MOTEURS:
    exp = {m["evenementExpose"] for m in M if m["moteur"] == mo}
    corps.append(f"| {mo} {d['versions'][mo]} | {'oui' if exp == {True} else 'non' if exp == {False} else 'variable'} |")
    if exp == {True}:
        t, n = un(mo, cas[0]), un(mo, "aucune page inscrite")
        if not (t.get("viewTransition") and t.get("ready") == "tenue"):
            echecs.append(f"{mo} : pas de transition entre deux pages inscrites")
        if n.get("viewTransition"):
            echecs.append(f"{mo} : transition sans aucune page inscrite")
if not any({m["evenementExpose"] for m in M if m["moteur"] == mo} == {True} for mo in MOTEURS):
    echecs.append("aucun moteur n'expose pagereveal")
L += ["Témoins : " + ("conformes" if not echecs else "EN ÉCHEC : " + " ; ".join(echecs)) + ". "
      + ("Chaque relevé est identique d'un passage à l'autre." if not variables else "Relevés variables : " + " ; ".join(variables) + "."), ""] + corps + [""]
(ICI / "RESULTATS.md").write_text("\n".join(L), encoding="utf-8")
print(f"RESULTATS.md écrit depuis {source.name} : témoins {'conformes' if not echecs else 'EN ÉCHEC'}, {len(variables)} relevé(s) variable(s)")
for e in echecs + variables:
    print("  -", e)
sys.exit(1 if echecs or variables else 0)
