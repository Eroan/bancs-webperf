import sys
d={}
for l in open('brut/serie.txt',encoding='utf-8'):
    k,s,v=l.rstrip('\n').partition(']=') if ']=' in l else l.rstrip('\n').partition('=')
    if s: d[k+(']' if s==']=' else '')]=v
if d.get('FIN')!='1' or 'resa' not in d.get('natif[reservation]','') or not d.get('version_relevanssi'): print('TÉMOIN EN ÉCHEC'); sys.exit(1)
print('# Résultats : recherche interne de WordPress\n'); print(f"WordPress {d['version_wp']}, Relevanssi {d['version_relevanssi']}, MariaDB 11.8, {d['articles_en_base']} articles.\n")
print('| Durée de la requête (ms) | médiane | min | max | résultats cumulés |\n|---|---|---|---|---|')
for k,v in d.items():
    if k.startswith('duree_'): print('| '+k+' | '+' | '.join(v.split(';'))+' |')
print()
for k,v in d.items():
    if not k.startswith('duree_') and k!='FIN': print(f'- `{k}` : {v[:900]}')
