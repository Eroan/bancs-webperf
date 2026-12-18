import json,sys
raw=open(sys.argv[1]).read()
d,_=json.JSONDecoder().raw_decode(raw)
C=d['constants']; et={v:k for k,v in C['logEventTypes'].items()}; st={v:k for k,v in C['logSourceType'].items()}; ph={0:'N',1:'B',2:'E'}
ev=d['events']; motif=sys.argv[2]
srcs=set(e['source']['id'] for e in ev if motif in json.dumps(e.get('params',{})))
# ajoute les sources liées par source_dependency
for e in ev:
    p=e.get('params',{})
    for k in ('source_dependency','socket_source_dependency'):
        if isinstance(p.get(k),dict) and e['source']['id'] in srcs: srcs.add(p[k]['id'])
t0=None
for e in ev:
    if e['source']['id'] in srcs:
        t=int(e['time']); t0=t0 or t
        print(t-t0, e['source']['id'], st.get(e['source']['type']), et.get(e['type']), ph.get(e['phase']), json.dumps(e.get('params',{}))[:200])
