#!/usr/bin/env python3
"""synthese.py : RESULTATS.md d'après la dernière série de brut/."""
import glob, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
f = sorted(glob.glob("brut/serie-*.txt"))[-1]
L = open(f, encoding="utf-8").read().splitlines()
assert L[-1] == "FIN", "série incomplète"
parts, cle = {}, "0"
for l in L:
    m = re.match(r"### (\d)\.", l)
    if m: cle = m.group(1)
    parts.setdefault(cle, []).append(l)
seul = lambda k, p: next(l for l in parts[k] if l.startswith(p))
def absents(k):
    b = parts[k]; i = b.index("ABSENTS"); j = b.index("EN PLUS")
    return [re.sub(r"^\s*(\d+) (.*)$", r"\2 (\1)", l) for l in b[i + 1:j]]
def tables(k):
    r = [l for l in parts[k] if re.match(r"(IDENTIQUE|ÉCART|ABSENTE) ", l)]
    return sum(l.startswith("IDENTIQUE") for l in r), len(r), [l for l in r if not l.startswith("IDENTIQUE")]
o = ["# Résultats", "", f"Série `{f}`. {seul('0', 'TÉMOIN')}.", ""]
for nom, a, b in (("WP Staging", "2", "4"), ("Duplicator", "3", "5")):
    i, n, e = tables(b)
    o += [f"## {nom}", "", f"- Extraction : {parts[a][1]} ; {parts[a][2]}.", f"- Comparaison : {seul(a, 'source ')}. {seul(a, 'DIFF')}.",
          "- Absents de l'archive (nombre de fichiers) : " + ", ".join(f"`{x}`" for x in absents(a)) + ".",
          f"- Base : {parts[b][1]} ; {seul(b, 'import')}. Tables identiques : {i} sur {n}.", "- Tables en écart : " + " ; ".join(e) + "."]
    for l in parts[a] + parts[b]:
        if l.startswith(("constantes", "options")): o.append("- " + l.strip() + ".")
    o.append("")
o += ["## Entrées abîmées", ""] + ["- " + l for l in parts["6"][1:] if " : " in l and l != "FIN" and not l.startswith("ÉCART")]
o += ["", "## Restauration (cœur téléchargé pour WP Staging, `dup-installer/` sorti de la racine pour Duplicator)", ""] + ["- " + l.strip() for l in parts["7"][1:] if " : " in l]
o += ["", "## Dernier cas", ""] + ["- " + l for l in parts["8"][1:] if l.startswith("ligne")]
open("RESULTATS.md", "w", encoding="utf-8").write("\n".join(o) + "\n"); print("\n".join(o))
