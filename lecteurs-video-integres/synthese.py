import json, statistics as s
from pathlib import Path
H=Path(__file__).parent; R=json.loads((H/"brut/releve.json").read_text()); N=list(dict.fromkeys(r["nom"] for r in R)); m=lambda v:s.median(v)
o=["# Résultats","",f"Chrome {R[0]['chrome']}, trois passages par lecteur, médianes ; octets compressés (corps et en-têtes), avant toute lecture. Dailymotion : le lecteur a répondu 403 au navigateur piloté, chiffres sans valeur.","","| Lecteur | Ko transférés (mini à maxi) | dont JavaScript, Ko | dont flux vidéo, Ko | Requêtes | Cookies en fin de passage | Code du document |","|---|---|---|---|---|---|---|"]
for n in N:
    r=[x for x in R if x["nom"]==n]; k=[x["pw"]["octets"]/1000 for x in r]; ck=sorted({c for x in r for c in x["cookies"]})
    o.append(f"| {n} | {m(k):.0f} ({min(k):.0f} à {max(k):.0f}) | {m([x['pw']['js']/1000 for x in r]):.0f} | {m([x['pw']['video']/1000 for x in r]):.0f} | {m([x['pw']['req'] for x in r]):.0f} | {len(ck)} : {', '.join(ck) or 'aucun'} | {' '.join(str(v) for h,v in r[0]['codes'].items() if 'localhost' not in h)} |")
(H/"RESULTATS.md").write_text("\n".join(o)+"\n"); print("\n".join(o))
