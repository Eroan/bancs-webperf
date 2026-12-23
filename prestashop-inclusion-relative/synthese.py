#!/usr/bin/env python3
"""Lit brut/<image>.txt et écrit RESULTATS.md. Sortie 1 : témoin en échec."""
import re, sys
from pathlib import Path
ICI = Path(__file__).parent; ech = []; L = []
for f in sorted((ICI / "brut").glob("*.txt")):
    t = f.read_text(encoding="utf-8"); tete = t.splitlines()[0].lstrip("# "); E = {}
    for bloc in re.split(r"^ÉTAT ", t, flags=re.M)[1:]:
        nom, code = re.match(r"(.+?) : HTTP (\d+)", bloc).groups()
        if code != "200": ech.append(f"{nom} : HTTP {code}")
        E[nom] = {(i, a): r.strip() for i, a, r in re.findall(r"\[\[BANC (\S+) (\S+) : (.*?)\]\]", bloc, re.S)}
        if len(E[nom]) != 4: ech.append(f"{nom} : {len(E[nom])} rendus")
    if len(E) != 5 or E.get("aucune surcharge") != E.get("aucune surcharge, contrôle final"): ech.append(f"{f.name} : contrôle final différent")
    def lit(r):
        if m := re.search(r"Unable to load template|cannot be relative to template of resource type 'module'", r): return f"erreur : « {m[0]} »"
        return r.replace("THEME", "thème")
    L += [f"## {tete}", "", "| Surcharge dans le thème | Relatif, `display()` | Relatif, `fetch('module:…')` | `module:`, `display()` | `module:`, `fetch('module:…')` |", "|---|---|---|---|---|"]
    L += [f"| {n} | " + " | ".join(lit(r.get(k, "?")) for k in (("relatif", "display"), ("relatif", "fetch"), ("prefixe", "display"), ("prefixe", "fetch"))) + " |" for n, r in E.items()] + [""]
T = ["# Résultats : surcharge d'un gabarit de module qui en inclut un autre", "", "Série du 2026-12-23. Témoins : " + ("conformes." if not ech else "EN ÉCHEC : " + " ; ".join(ech)), ""]
(ICI / "RESULTATS.md").write_text("\n".join(T + L), encoding="utf-8"); print("\n".join(T + L)); sys.exit(1 if ech else 0)
