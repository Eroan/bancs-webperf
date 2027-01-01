import json,sys,collections
d=json.load(open('brut/serie.json')); ech=[]; g=collections.OrderedDict(); dom={}
for r in d['res']:
    k=(r['cc'],r['bots'],r['page'],r['agent'])
    if 'dom' in r: dom[k]=r['dom']; continue
    g.setdefault(k,[]).append(r)
L=[f"# Résultats\n\nSérie du {d['date'][:10]}, Chrome {d['chrome']}, Node {d['node']}, Next.js 16.5.3.\n",
"| Cache Components | `htmlLimitedBots` | Page | Agent | titre | description | robots | canonique | passages au premier octet ≥ 2 s |","|---|---|---|---|---|---|---|---|---|"]
V={}
for k,rs in g.items():
    for r in rs:
        if r['statut']!=200 or r['finHead']<0: ech.append(f"{k} statut {r['statut']}")
    pl=[json.dumps(r['places']) for r in rs]; t=[r['premierMs']>=2000 for r in rs]
    # page `cache` : le premier robot en HTML limité remplit le cache, les suivants le lisent ; premier octet variable, déclaré
    if len(set(pl))>1 or (len(set(t))>1 and k[2]!='cache'): ech.append(f"{k} varie")
    p=rs[0]['places']; V[k]=('+'.join(p['canonique']) or 'absente',t[0])
    c=lambda x:'+'.join(p[x]) or 'absent'
    L.append(f"| {'oui' if k[0]=='1' else 'non'} | {k[1]} | {k[2]} | {k[3]} | {c('titre')} | {c('description')} | {c('robots')} | {c('canonique')} | {f'{sum(t)}/{len(t)}'} |")
L.append("\n## DOM après exécution, agent Googlebot\n\n| Cache Components | `htmlLimitedBots` | Page | titre | canonique |\n|---|---|---|---|---|")
for k,v in dom.items(): L.append(f"| {'oui' if k[0]=='1' else 'non'} | {k[1]} | {k[2]} | {'+'.join(v['titre'])} | {'+'.join(v['canonique'])} |")
att=[]
for cc in '10':
    for a in ('chrome','googlebot','inspection','bingbot','twitterbot'):
        att+= [((cc,'defaut','lente',a),'body' if a in('chrome','googlebot') else 'head'),((cc,'remplace','lente',a),'head' if a=='googlebot' else 'body'),((cc,'complete','lente',a),'body' if a=='chrome' else 'head')]
        for b in('defaut','remplace','complete'):
            att.append(((cc,b,'statique',a),'head'))
            if cc=='1': att.append(((cc,b,'cache',a),'head'))
L.append("\n## Attendus\n")
ecarts=[f"{k} : attendu {e}, lu {V[k][0]}" for k,e in att if V[k][0]!=e]
ecarts+=[f"{k} : premier octet avant 2 s en HTML limité" for k,v in V.items() if k[2]=='lente' and v[0]=='head' and not v[1]]
L.append(f"{len(att)} cellules attendues, {len(ecarts)} écart(s).\n"); L+=['- '+e for e in ecarts]
open('RESULTATS.md','w').write('\n'.join(L)+'\n'); print('\n'.join(L)); print('ÉCHECS',ech); sys.exit(1 if ech else 0)
