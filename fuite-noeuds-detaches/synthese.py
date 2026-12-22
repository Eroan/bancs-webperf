import json,statistics as S
R=json.load(open('brut/serie.json')); X=R['mesures']; f=lambda l:f"{S.median(l):.0f} [{min(l)}, {max(l)}]"
o=["# Résultats : fenêtre ouverte puis retirée 50 fois","",f"Série du {R['date'][:10]}, Chrome {R['version']}, {R['passages']} passages ; écart entre la première ouverture et les 50 suivantes, ramasse-miettes forcé. Fenêtre de 201 nœuds (un `div`, 100 `p` et leur texte). Médiane [min, max].","","| Cas | Nœuds gardés | Écouteurs gardés | Tas JavaScript (Kio) | Éléments dans le document |","|---|---|---|---|---|"]
for v in dict.fromkeys(x['v'] for x in X):
  L=[x for x in X if x['v']==v]; o.append(f"| `{v}` | "+" | ".join(f([x[k] for x in L]) for k in('noeuds','ecouteurs','tas','dom'))+" |")
open('RESULTATS.md','w').write("\n".join(o)+"\n"); print("\n".join(o))
