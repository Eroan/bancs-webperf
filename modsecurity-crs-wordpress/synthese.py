import json,sys
E={};info={}
for l in open('brut/serie.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if l.startswith('essai;'): _,r,c,s=l.split(';'); E.setdefault(c,{})[r]=s
    elif '=' in l: k,v=l.split('=',1); info[k]=v
R=['defaut','greffon','greffon-pl2','exception','ancien-format']; regles={}
for r in R:
    for l in open(f'brut/audit-{r}.jsonl',encoding='utf-8'):
        t=json.loads(l)['transaction']; h={k.lower():v for k,v in t['request']['headers'].items()}; c=h.get('x-banc')
        if c: regles[(r,c)]=sorted({m['details']['ruleId'] for m in t['messages']}-{'949110','980170'})
direct={c:e['wp'] for c,e in E.items()}
att=[c for c in E if c.startswith('attaque_')]; tem=['reglage_autre_champ']; leg=[c for c in E if c not in att+tem]
err=[c for c in leg if direct[c][0] not in '23']; pas=[(c,r) for c in att for r in R if E[c].get(r)!='403']
if info.get('FIN')!='1' or [c for c in err if c not in ('integration_video','commentaire','reglage_autre_champ')] or pas: print('TÉMOIN EN ÉCHEC',err,pas); sys.exit(1)
print('# Résultats : ModSecurity et CRS devant WordPress\n'); print(f"WordPress {info['version_wp']}, {open('brut/version-crs.txt').read().strip('# \n')}, nginx et ModSecurity v3 ; page longue : {info['octets_page_longue']} octets.\n")
print('Code HTTP reçu, puis règles en cause.\n\n| Action | sans relais | '+' | '.join(R)+' |\n|'+'---|'*(len(R)+2))
for c in leg+tem+att: print(f"| {c} | {direct[c]} | "+' | '.join(E[c].get(r,'?')+(' ('+', '.join(regles[(r,c)])+')' if regles.get((r,c)) else '') for r in R)+' |')
print(); 
for r in R: print(f"- Actions légitimes refusées par `{r}` : {sum(E[c][r] in ('400','403') for c in leg)} sur {len(leg)}")
