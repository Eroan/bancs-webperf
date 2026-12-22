import json,re,os,sys
L=lambda n: open('brut/'+n,encoding='utf-8').read()
J=lambda n: json.load(open('brut/'+n))['metrics']
ab=L('ab.txt'); c=L('temoin-cache.txt').split('\n')
if 'HIT' not in c[0] or 'MISS' not in c[1]: print('TÉMOIN EN ÉCHEC',c); sys.exit(1)
pc=dict(re.findall(r'^\s+(50|90|95|99|100)%\s+(\d+)',ab,re.M)); n=re.search(r'Complete requests:\s+(\d+)',ab).group(1)
print('# Résultats : test de charge, deux modèles\n'); print(L('version-k6.txt').split(' (')[0].strip()+' ;',L('version-ab.txt').strip().replace('This is ','')+' ; WordPress',L('version-wp.txt').strip()+'\n')
print('## A. Blocage de 5 s dans un essai de 20 s\n\n| Outil et modèle | requêtes | médiane (ms) | p90 | p95 | p99 | max |\n|---|---|---|---|---|---|---|')
print(f"| ab, fermé, 10 connexions | {n} | {pc['50']} | {pc['90']} | {pc['95']} | {pc['99']} | {pc['100']} |")
for f,t in (('ferme.json','k6, fermé, 10 utilisateurs'),('ouvert.json','k6, ouvert, 50 arrivées/s')):
    m=J(f); d=m['http_req_duration']; print(f"| {t} | {m['http_reqs']['count']} | {d['med']:.0f} | {d['p(90)']:.0f} | {d['p(95)']:.0f} | {d['p(99)']:.0f} | {d['max']:.0f} |")
print('\n## B. Paliers de 6 s sur WordPress, 2 processeurs\n\n| Cible | arrivées/s | requêtes servies | non lancées | échecs | médiane (ms) | p95 (ms) | processeur PHP |\n|---|---|---|---|---|---|---|---|')
for c in ('cache','parametre','recherche'):
    for deb in (5,20,50,100,200):
        f=f'p-{c}-{deb}.json'
        if os.path.exists('brut/'+f):
            m=J(f); d=m['http_req_duration']; e=m['http_req_failed']; e=e.get('value',e.get('rate',0)); print(f"| {c} | {deb} | {m['http_reqs']['count']} | {m.get('dropped_iterations',{}).get('count',0)} | {100*e:.0f} % | {d['med']:.0f} | {d['p(95)']:.0f} | {L(f'cpu-{c}-{deb}.txt').strip()} |")
print('\nPremier palier hors seuils : '+('; '.join(x.split(': ')[1] for x in L('seuils.txt').strip().split('\n')) if os.path.exists('brut/seuils.txt') else 'aucun'))
