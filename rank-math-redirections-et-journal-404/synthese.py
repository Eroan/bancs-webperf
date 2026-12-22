"""python3 synthese.py : RESULTATS.md à partir de brut/."""
import collections, statistics as s
g = collections.defaultdict(list)
for l in open("brut/mesures.csv"):
    p = l.strip().split(";")
    if len(p) != 7 or p[2] != "200":
        raise SystemExit("ligne incomplète ou hors 200 : " + l)
    g[p[0], p[1]].append((float(p[3]) * 1000, int(p[4]), float(p[5]), int(p[6])))
o = ["# Résultats", "", "Produit par `synthese.py` depuis `brut/`.", "", "## Versions", "", "```", open("brut/versions.txt").read().strip(), "```", "",
     "## Article non redirigé, sans cache de page (40 requêtes par état et par passage)", "",
     "| Passage | Redirections actives | Requêtes SELECT sur la table | Leur durée, médiane (ms) | Page, médiane [Q1 ; Q3] (ms) | Mémoire de pointe (Mo) |", "|---|---|---|---|---|---|"]
for (t, n), v in g.items():
    q = s.quantiles([x[0] for x in v], n=4)
    o.append(f"| {t} | {n} | {'/'.join(map(str, sorted({x[1] for x in v})))} | {s.median(x[2] for x in v):.1f} | {q[1]:.0f} [{q[0]:.0f} ; {q[2]:.0f}] | {s.median(x[3] for x in v)/1048576:.1f} |")
for titre, f in (("Extension activée sans passer l'étape de connexion", "activation"), ("Redirection et paramètres", "redirection"), ("Journal 404", "journal404"), ("Sitemap et site déconseillé aux moteurs", "sitemap")):
    o += ["", "## " + titre, "", "```", open(f"brut/{f}.txt").read().strip(), "```"]
open("RESULTATS.md", "w").write("\n".join(o) + "\n")
