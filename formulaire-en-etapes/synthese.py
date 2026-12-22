import json,sys
R=json.load(open('brut/serie.json')); print('# Résultats : formulaire en plusieurs étapes\n')
if any(o['sansJs_etapes']!=3 for o in R.values()): print('TÉMOIN EN ÉCHEC'); sys.exit(1)
print('| Relevé | '+' | '.join(f"{n} {o['version']}" for n,o in R.items())+' |\n|'+'---|'*(len(R)+1))
for k in ['sansJs_etapes','sansJs_envoi','depart','vide','entree','retour','recharge','recharge3','envoi','memoire','axe','naif']:
    print(f'| {k} | '+' | '.join(json.dumps(o.get(k,'non joué'),ensure_ascii=False).replace('|','/') for o in R.values())+' |')
