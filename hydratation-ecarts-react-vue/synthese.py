import json, statistics as st, collections
d = json.load(open("brut/serie.json")); g = collections.defaultdict(list)
for l in d["lignes"]: g[(l["mode"], l["f"], l["cas"])].append(l)
o = [f"# Résultats : écarts d'hydratation, React 19.3.1 et Vue 3.5.48", "", f"Relevé du {d['date']}, Chromium {d['chromium']}, processeur bridé 4×, liste de {d['N']} éléments, {d['PASSAGES']} passages en production, 1 en développement.", "",
 "## Production", "", "| Bibliothèque | Cas | Liste (1er nœud) | Élément en écart | Texte affiché | Classe | Erreur signalée | Console | Hydratation, médiane (min à max) | Bouton |", "|---|---|---|---|---|---|---|---|---|---|"]
oui = lambda L, k: "gardé" if all(x[k] for x in L) else ("recréé" if not any(x[k] for x in L) else "variable")
for (m, f, c), L in g.items():
    if m != "production": continue
    ms = [x["ms"] for x in L]; x = L[0]
    o.append(f"| {f} | {c} | {oui(L,'listeGardee')} | {oui(L,'elementGarde')} | {x['texte']} | {x['classe'] or '-'} | {(x['err'] or ['aucune'])[0][:90]} | {(x['cons'] or x['exc'] or ['rien'])[0][:90]} | {st.median(ms):.1f} ms ({min(ms):.1f} à {max(ms):.1f}) | {x['clic']} |")
o += ["", "## Développement : premier message de console", ""]
for (m, f, c), L in g.items():
    if m == "development": x = L[0]; o.append(f"- {f}, {c} : liste {oui(L,'listeGardee')}, élément {oui(L,'elementGarde')}, texte « {x['texte']} », classe « {x['classe']} » ; " + (("`" + (x["cons"] or x["exc"])[0].replace("\n", " ").replace("`", "'") + "`") if x["cons"] or x["exc"] else "aucun message"))
open("RESULTATS.md", "w").write("\n".join(o) + "\n"); print("\n".join(o))
