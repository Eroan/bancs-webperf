import json,statistics as S
R=json.load(open('brut/serie.json')); X=R['mesures']
o=[f"# Résultats : Lenis {R['version']} face au défilement natif","",f"Série du {R['date'][:10]}, {R['passages']} passages par cas ; "+", ".join(f"{k} {v}" for k,v in R['moteurs'].items())+f". `lenis.min.js` : {R['poids']['brut']} octets, {R['poids']['gzip']} gzip (niveau 9).","","| Moteur | Page | Molette annulée (`defaultPrevented`) | Appels à `requestAnimationFrame` en 1 s, page au repos | Défilement après 600 px de molette | En-tête `sticky` collé | Page suivante au clavier annulée |","|---|---|---|---|---|---|---|"]
for m in R['moteurs']:
  for v in ('natif','lenis','lenis-reduit'):
    L=[x for x in X if x['m']==m and x['v']==v]; r=[x['raf'] for x in L]; y=[x['y'] for x in L]
    o.append(f"| {m} | {v} | {sum(bool(x['annule']) and all(x['annule']) for x in L)}/{len(L)} | {S.median(r):.0f} [{min(r)}, {max(r)}] | {S.median(y):.0f} [{min(y)}, {max(y)}] | {sum(x['collant']==0 for x in L)}/{len(L)} | {sum(bool(x['touche']) for x in L)}/{len(L)} |")
o+=["","Écouteurs de défilement posés par Lenis (premier passage, Chrome) : "+", ".join(f"`{e}`" for e in next(x for x in X if x['v']=='lenis')['ecouteurs'])]
open('RESULTATS.md','w').write("\n".join(o)+"\n"); print("\n".join(o))
