#!/usr/bin/env python3
"""Lit brut/releves.json, vérifie les témoins, écrit RESULTATS.md."""
import json, sys
d = json.load(open("brut/releves.json", encoding="utf-8")); P = d["pages"]; J = d["jeux"]
fr = lambda x: f"{x:g}".replace(".", ",")
par = {}
for p in P: par.setdefault((p["lh"], p["jeu"], p["largeur"]), []).append((p["deplMax"], p["ecartPage"], p["cls"], p["cesures"]))
varie = sum(len(set(v)) > 1 for v in par.values())
for j in J:   # témoin : size-adjust seul doit déplacer des blocs en line-height normal
    if "seul" in j and not any(v[0][0] > 1 for (lh, n, _), v in par.items() if n == j and lh == "normal"):
        sys.exit(f"TÉMOIN NON CONFORME : {j}")
def plage(x): return "aucune" if not x else fr(min(x)) if min(x) == max(x) else f"{fr(min(x))} à {fr(max(x))}"
def cls(x): return "aucune" if not x else " à ".join(f"{v:.4f}".replace(".", ",") for v in sorted({min(x), max(x)}))
L = []
for lh in ("normal", "1.5"):
    L += [f"## Déplacement à l'arrivée de la police, `line-height: {lh}`", "",
          "| Repli | Largeurs sans changement de césure | Bloc le plus déplacé (px) | CLS | Largeurs avec changement de césure | Bloc le plus déplacé (px) |", "|---|---|---|---|---|---|"]
    for j in J:
        s = {l: v[0] for (h, n, l), v in par.items() if h == lh and n == j}
        sans = {l: v for l, v in s.items() if v[3] == 0}; avec = {l: v for l, v in s.items() if v[3]}
        L.append(f"| {j} | {len(sans)} sur {len(s)} | {plage([v[0] for v in sans.values()])} | {cls([v[2] for v in sans.values()])} | {', '.join(map(str, avec)) or 'aucune'} | {plage([v[0] for v in avec.values()])} |")
    L.append("")
ref = d["lignes"]["Poppins-banc"]
H = [f"| {j} | {fr(v['sa'])} | " + (" / ".join(fr(v[c]) for c in ("as", "de", "lg")) if "as" in v else "aucune") + " | "
     + (fr(round(sum(v[c] for c in ("as", "de", "lg")) * v["sa"] / 100, 2)) if "as" in v else "sans objet") + f" | {fr(d['lignes'][j])} | {fr(round(d['lignes'][j] - ref, 2))} |" for j, v in J.items()]
t = f"""# Résultats : surcharges verticales d'un repli calibré, reprises du bureau ou tirées de la police

Fichier produit par `synthese.py`. Série du {d['date']}, Chrome {d['chrome']}, {len(P)} relevés, deux passages par cas ; cas dont la valeur varie d'un passage à l'autre : {varie}. Page de {P[0]['blocs']} blocs.

## Hauteur d'une ligne à 1 000 px de corps, `line-height: normal`

Poppins : {fr(ref)} px (105, 35 et 10 % de l'UPM, soit 150 %).

| Repli | `size-adjust` (%) | ascent / descent / line-gap (%) | Total effectif (%) | Hauteur (px) | Écart à Poppins (px) |
|---|---|---|---|---|---|
""" + "\n".join(H) + "\n\n" + "\n".join(L)
open("RESULTATS.md", "w", encoding="utf-8").write(t.rstrip() + "\n"); print(t)
