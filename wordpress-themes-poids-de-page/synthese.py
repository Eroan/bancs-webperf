"""Imprime RESULTATS.md à partir de la dernière série de brut/."""
import json
from pathlib import Path
R=Path(__file__).parent; S=sorted((R/"brut").glob("serie-*"))[-1]
O=["generatepress","kadence","astra","blocksy","hello-elementor","twentytwentyfive"]
k=lambda n:f"{n/1024:.1f}".replace(".",",")
print(f"# Résultats : une même page sous six thèmes WordPress\n\nSérie `{S.name}`. Ko compressés en gzip niveau 6 (1 Ko = 1 024 octets), sauf mention.\n")
print("Installation :\n\n```\n"+(S/"installation.txt").read_text().strip()+"\n```\n")
for ch,ti in (("page-du-banc","Page"),("article-du-banc","Article")):
    print(f"## {ti}\n\n| Thème | HTML | CSS en ligne (Ko bruts) | Feuilles | Scripts | Total HTML, CSS et JS | jQuery | Éléments | Profondeur | Polices | Hôtes tiers |\n|---|---|---|---|---|---|---|---|---|---|---|")
    for t in O:
        P=[x for x in json.load(open(S/f"{t}.json")) if x["chemin"]==ch]; a,b=P
        for x in P: x["requetes"]=[q for q in x["requetes"] if q["brut"]]   # worker blob: des emoji du cœur, vide, nom aléatoire
        s=lambda x:sorted((q["type"],q["chemin"],q["brut"]) for q in x["requetes"] if q["type"] in("stylesheet","script","font"))
        assert a["code"]==200 and a["temoin"] and s(a)==s(b) and a["elements"]==b["elements"],(t,ch)
        q=a["requetes"]; f=lambda ty:[x for x in q if x["type"]==ty]; g=lambda l:sum(x["gz"] for x in l)
        h=g(f("document")); c=f("stylesheet"); j=f("script"); p=f("font"); ti3={x["hote"] for x in q}-{"site"}
        print(f"| {t} | {k(h)} | {k(a['styleEnLigne'])} | {len(c)} ({k(g(c))}) | {len(j)} ({k(g(j))}) | {k(h+g(c)+g(j))} | {'oui' if a['jquery'] else 'non'} | {a['elements']} | {a['profondeur']} | {len(p)} ({k(sum(x['brut'] for x in p))}) | {', '.join(sorted(ti3)) or 'aucun'} |")
    print()
print("Témoins : code 200, texte du banc présent, ressources et nombre d'éléments identiques aux deux passages pour les douze pages.")
