import json,sys
R=json.load(open('brut/serie.json')); print('# Résultats : « charger plus »\n')
if any(o['sansJs']!=['/?page=2',12] for o in R.values()): print('TÉMOIN EN ÉCHEC'); sys.exit(1)
print('| Relevé | '+' | '.join(f"{n} {o['version']}" for n,o in R.items())+' |\n|'+'---|'*(len(R)+1))
for k in [k for k in R['chromium'] if k!='version']:
    print(f'| {k} | '+' | '.join(json.dumps(o.get(k),ensure_ascii=False) for o in R.values())+' |')
