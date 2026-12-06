#!/usr/bin/env python3
"""Synthèse du banc redirection-cross-origin-tao : imprime RESULTATS.md depuis une série brute (brut/serie-*.jsonl)."""
import glob, json, os, statistics, sys
from collections import OrderedDict

src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
m = json.load(open(src.replace(".jsonl", ".machine.json")))
CAS = OrderedDict([
    ("meme-origine", ("URL ouverte A/hop → A/page", "absent", "1, ≥ 200 ms")),
    ("ouverte-sans-tao", ("URL ouverte B/hop → A/page", "absent", "0")),
    ("ouverte-tao-etoile", ("URL ouverte B/hop → A/page", "`*`", "0")),
    ("ouverte-tao-origine", ("URL ouverte B/hop → A/page", "origine A", "0")),
    ("page-sans-tao", ("A/depart → B/hop → A/page", "absent", "0")),
    ("page-tao-etoile", ("A/depart → B/hop → A/page", "`*`", "1, ≥ 200 ms")),
    ("page-tao-origine", ("A/depart → B/hop → A/page", "origine A", "1, ≥ 200 ms")),
    ("page-tao-tierce", ("A/depart → B/hop → A/page", "`http://exemple.test`", "0")),
    ("page-no-referrer-tao-etoile", ("A/depart (`no-referrer`) → B/hop → A/page", "`*`", "0")),
])
R = {c: [] for c in CAS}
for ligne in open(src):
    e = json.loads(ligne); R[e["cas"]].append(e["corps"])

def attendu_ok(c, corps):
    if corps is None: return False
    if CAS[c][2].startswith("1"): return corps["redirectCount"] == 1 and corps["redirectMs"] >= 200
    return corps["redirectCount"] == 0

temoins = [
    ("chaque cas a rendu sa page d'arrivée à chaque passage", all(len(v) == m["passages"] and all(x is not None for x in v) for v in R.values())),
    ("meme-origine : 1 redirection d'au moins 200 ms à chaque passage", all(x and x["redirectCount"] == 1 and x["redirectMs"] >= 200 for x in R["meme-origine"])),
    ("page-tao-etoile arrive avec un référent non vide", all(x and x["referrer"] for x in R["page-tao-etoile"])),
    ("page-no-referrer-tao-etoile arrive avec un référent vide", all(x and x["referrer"] == "" for x in R["page-no-referrer-tao-etoile"])),
]
L = ["# Résultats : redirection d'une autre origine et `redirectCount` sous `Timing-Allow-Origin`\n",
     f"Série `{os.path.basename(src)}`, {m['date'][:10]}, {m['navigateur']} (sans affichage), {m['passages']} passages, "
     f"9 cas par passage, profil neuf par cas ; garde de repos avant la série : {m['garde']}. Protocole : `PROTOCOLE.md`.\n",
     "## Témoins\n"]
L += [f"- {'OK' if ok else 'ÉCHEC'} : {n}" for n, ok in temoins]
L.append("")
if not all(ok for _, ok in temoins):
    L.append("**Série invalide : un témoin a échoué, aucun chiffre ci-dessous ne se cite.**\n")
L += ["## Par cas\n", "| Cas | Parcours | `Timing-Allow-Origin` | Attendu | `redirectCount` observé | Durée de redirection (ms), médiane [min, max] | Référent à l'arrivée | Conforme |",
      "|---|---|---|---|---|---|---|---|"]
for c, (parcours, tao, att) in CAS.items():
    v = [x for x in R[c] if x]
    comptes = ", ".join(f"{k} ({sum(1 for x in v if x['redirectCount'] == k)}/{len(R[c])})" for k in sorted({x["redirectCount"] for x in v}))
    d = [x["redirectMs"] for x in v if x["redirectMs"] > 0]
    duree = f"{statistics.median(d):.0f} [{min(d)}, {max(d)}]" if d else "0"
    ref = "vide" if all(x["referrer"] == "" for x in v) else ("non vide" if all(x["referrer"] for x in v) else "mixte")
    conf = sum(1 for x in R[c] if attendu_ok(c, x))
    L.append(f"| `{c}` | {parcours} | {tao} | {att} | {comptes} | {duree} | {ref} | {conf}/{len(R[c])} |")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
