import json,sys
R=json.load(open('brut/serie.json')); X=[x for x in R['mesures'] if not x['temoin']]; T=[x for x in R['mesures'] if x['temoin']]
A={"visible au départ (haut 0)":lambda x:x['depart']['haut']==0,"masqué après 800 px de descente (haut -60)":lambda x:x['descendu']['haut']==-60 and x['descendu']['y']>700,"rendu après 200 px de remontée (haut 0)":lambda x:x['remonte']['haut']==0 and x['remonte']['y']>100,"tiroir `position: fixed` haut de toute la fenêtre (600 px) à l'état visible":lambda x:x['tiroir']==600,"masqué de nouveau":lambda x:x['remasque']['haut']==-60,"rendu quand un lien de l'en-tête reçoit le focus clavier (haut 0)":lambda x:x['focus']['haut']==0 and x['focus']['visible'],"défilement inchangé par ce focus":lambda x:x['focus']['y']==x['remasque']['y'],"transition de 0,25 s, nulle sous `prefers-reduced-motion: reduce`":lambda x:x['transition']==('0s' if x['reduit'] else '0.25s'),"CLS 0 (Chrome seul l'expose)":lambda x:x['cls']==0}
o=["# Résultats : en-tête masqué à la descente, rendu à la remontée","",f"Série du {R['date'][:10]}, {R['passages']} passages par moteur et par préférence de mouvement ; "+", ".join(f"{k} {v}" for k,v in R['moteurs'].items())+".","","| Attendu | "+" | ".join(R['moteurs'])+" |","|---|"+"---|"*3]
ko=0
for n,f in A.items():
  c=[]
  for m in R['moteurs']:
    L=[x for x in X if x['m']==m]; k=sum(map(f,L)); ko+=k<len(L); c.append(f"{k}/{len(L)}")
  o.append(f"| {n} | "+" | ".join(c)+" |")
o+=["","Témoin, même code sans la règle `.entete:has(:focus-visible) { transition: none }`, mouvement non réduit : défilement avant puis après le focus.","","| Moteur | Passages où la page a défilé | Premier passage |","|---|---|---|"]
for m in R['moteurs']:
  L=[x for x in T if x['m']==m]; o.append(f"| {m} | {sum(x['focus']['y']!=x['remasque']['y'] for x in L)}/{len(L)} | {L[0]['remasque']['y']} px puis {L[0]['focus']['y']} px |")
open('RESULTATS.md','w').write("\n".join(o)+"\n"); print("\n".join(o))
