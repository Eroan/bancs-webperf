# Retire du journal d'audit les cookies et nonces de la session jetable du banc
import json,glob
for f in glob.glob('brut/audit-*.jsonl'):
    L=[json.loads(l) for l in open(f,encoding='utf-8')]
    for x in L:
        for s in ('request','response'):
            h=x['transaction'].get(s,{}).get('headers',{})
            for k in [k for k in h if k.lower() in ('cookie','set-cookie','x-wp-nonce')]: del h[k]
    open(f,'w',encoding='utf-8').write(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in L))
