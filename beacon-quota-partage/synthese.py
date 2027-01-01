import json,sys,collections
d=json.load(open('brut/serie.json')); g=collections.OrderedDict(); ech=[]
for r in d['res']: g.setdefault((r['cas'],r['moteur']),[]).append(r)
L=[f"# Résultats\n\nSérie du {d['date'][:10]}, "+', '.join(f'{k} {v}' for k,v in d['versions'].items())+f". Passages par cellule : {len(next(iter(g.values())))}.\n",
"| Cas | Moteur | balise du tiers reçue | `sendBeacon` du site | secours | balise du site reçue |","|---|---|---|---|---|---|"]
for (c,m),rs in g.items():
    v={json.dumps({k:r[k] for k in('tiers','tiersRecu','site','secours','siteRecu')}) for r in rs}
    if len(v)>1: ech.append(f'{c} {m} varie : {v}')
    r=rs[0]; n=lambda x:sum(1 for y in rs if y[x])
    L.append(f"| {c} | {m} | {n('tiersRecu')}/{len(rs)}{'' if r['tiers'] is not None else ' (aucune envoyée)'} | {'-' if r['site'] is None else str(r['site']).lower()} | {r['secours'] or '-'} | {n('siteRecu')}/{len(rs)} |")
    if c=='temoin' and not all(y['siteRecu'] for y in rs): ech.append(f'témoin {m}')
    attendu={'seul-trop-gros':70,'fetch-trop-gros':70,'seul-1-mio':1024}.get(c,5)*1024
    if any(o!=attendu for y in rs for o in y['siteRecu']): ech.append(f'{c} {m} corps incomplet')
open('RESULTATS.md','w').write('\n'.join(L)+'\n'); print('\n'.join(L)); print('ÉCHECS',ech); sys.exit(bool(ech))
