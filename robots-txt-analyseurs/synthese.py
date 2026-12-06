#!/usr/bin/env python3
"""Synthèse du banc robots-txt-analyseurs : imprime RESULTATS.md depuis brut/serie-*.jsonl."""
import glob, json, os, sys
src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob("brut/serie-*.jsonl"))[-1]
L0 = [json.loads(l) for l in open(src)]
hote = next(x["python_hote"] for x in L0 if "python_hote" in x)
R = [x for x in L0 if "analyseur" in x]
cas = [l.split("\t") for l in open("cas.tsv").read().splitlines() if l and not l.startswith("#")]
an = []
for x in R:
    if x["analyseur"] not in an: an.append(x["analyseur"])
V = {(x["analyseur"], x["fichier"], x["jeton"], x["chemin"]): x["verdict"] for x in R}
def conf(a, f, j, c, att): return V.get((a, f, j, c)) == att
temoins = [("aucun verdict en erreur ni manquant", all(V.get((a, f, j, c)) in ("ALLOWED", "DISALLOWED") for a in an for f, j, c, _ in cas)),
           ("analyseur de Google conforme à la RFC 9309 sur les 12 cas (instrument de référence)", all(conf(a, *k) for a in an if a.startswith("google") for k in cas))]
L = ["# Résultats : analyseurs de robots.txt face à trois règles de la RFC 9309\n",
     f"Série `{os.path.basename(src)}` ; `urllib.robotparser` chargé depuis le fichier de chaque étiquette de CPython sous Python {hote}. "
     "Protocole : `PROTOCOLE.md`.\n", "## Témoins\n"] + [f"- {'OK' if v else 'ÉCHEC'} : {n}" for n, v in temoins]
L += ["", "## Verdicts (A = ALLOWED, D = DISALLOWED ; en gras, écart à la RFC 9309)\n",
      "| Fichier | Jeton | Chemin | RFC 9309 | " + " | ".join(a for a in an) + " |",
      "|---|---|---|---|" + "---|" * len(an)]
for f, j, c, att in cas:
    cells = []
    for a in an:
        v = V.get((a, f, j, c), "?")[0]
        cells.append(v if v == att[0] else f"**{v}**")
    L.append(f"| `{f}` | `{j}` | `{c}` | {att[0]} | " + " | ".join(cells) + " |")
L += ["", "## Par analyseur\n", "| Analyseur | Règle la plus longue | Jeton exact (`Applebot-Extended`) | Fusion des groupes qui nomment le jeton | Cas conformes |", "|---|---|---|---|---|"]
for a in an:
    pl = all(conf(a, f, j, c, t) for f, j, c, t in cas if f == "plus-longue.txt")
    je = all(conf(a, f, j, c, t) for f, j, c, t in cas if f == "jeton-exact.txt")
    fu = all(conf(a, f, j, c, t) for f, j, c, t in cas if f.startswith("fusion"))
    n = sum(conf(a, *k) for k in cas)
    L.append(f"| {a} | {'oui' if pl else 'non'} | {'oui' if je else 'non'} | {'oui' if fu else 'non'} | {n}/{len(cas)} |")
open("RESULTATS.md", "w").write("\n".join(L) + "\n")
print("\n".join(L))
