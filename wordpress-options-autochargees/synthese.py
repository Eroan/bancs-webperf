"""python3 synthese.py : RESULTATS.md à partir de brut/."""
import statistics as s, collections
g=collections.defaultdict(list)
for l in open("brut/mesures.csv"):
    p=l.strip().split(";")
    if len(p)<7: raise SystemExit("ligne incomplète : "+l)
    g[p[0],p[1]].append((float(p[2])*1000,float(p[3]),int(p[4]),int(p[5]),int(p[6])))
o=["# Résultats","","Produit par `synthese.py` depuis `brut/`.","","## Versions","","```",open("brut/versions.txt").read().strip(),"```","",
"## Page d'accueil sans cache objet persistant (40 requêtes par état et par passage)","",
"Options d'essai de 100 Ko chacune. A : états croissants ; B : états décroissants.","",
"| Passage | Options ajoutées | Options chargées | Octets chargés | Lecture d'alloptions, médiane (ms) | Page, médiane [Q1 ; Q3] (ms) | Mémoire de pointe (Mo) |","|---|---|---|---|---|---|---|"]
for (t,e),v in g.items():
    q=s.quantiles([x[0] for x in v],n=4)
    o.append(f"| {t} | {e.replace('-on',' en on').replace('-off',' en off')} | {v[0][2]} | {v[0][3]} | {s.median(x[1] for x in v):.1f} | {q[1]:.0f} [{q[0]:.0f} ; {q[2]:.0f}] | {s.median(x[4] for x in v)/1048576:.1f} |")
o+=["","Le mu-plugin relit `alloptions` à froid une seconde fois pour la chronométrer : la page porte donc deux lectures, une de plus qu'un site normal.","",
"## Valeur d'autoload écrite selon l'appel","","```",open("brut/valeurs.txt").read().strip(),"```","","## Commandes","","```",open("brut/commandes.txt").read().strip(),"```",""]
open("RESULTATS.md","w").write("\n".join(o))
