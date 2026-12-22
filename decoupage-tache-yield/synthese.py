import json,statistics as S,sys
R=json.load(open('brut/serie-p6.json')); X=R['mesures']; f=lambda l:f"{S.median(l):.0f} [{min(l)}, {max(l)}]"
o=["# Résultats : découper un traitement de 600 ms (300 éléments de 2 ms)","",f"Série du {R['date'][:10]}, {R['passages']} passages par cas ; "+", ".join(f"{k} {v}" for k,v in R['moteurs'].items())+". `scheduler.yield` natif : "+", ".join(f"{k} {'oui' if v else 'non (repli setTimeout)'}" for k,v in R['natif'].items())+". Médiane [min, max] en ms.","","| Moteur | Découpage | Attente du clic | Durée totale | Tâches de plus de 50 ms |","|---|---|---|---|---|"]
ok=True
for m in R['moteurs']:
  for v in dict.fromkeys(x['v'] for x in X):
    L=[x for x in X if x['m']==m and x['v']==v]; ok&=all(len(x['attente'])==1 for x in L)
    lg=[len(x['longues']) for x in L]; o.append(f"| {m} | {v} | {f([x['attente'][0] for x in L])} | {f([x['total'] for x in L])} | {f(lg) if m=='chrome' else 'non exposé'} |")
o+=["",("OK" if ok else "ÉCHEC")+" : un clic et un seul reçu dans chaque passage ; "+("OK" if len(X)==90 else "ÉCHEC")+f" : {len(X)} mesures sur 90."]
open('RESULTATS.md','w').write("\n".join(o)+"\n"); print("\n".join(o)); sys.exit(not ok)
