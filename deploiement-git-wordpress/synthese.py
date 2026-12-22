import sys
d=dict(l.rstrip('\n').split('=',1) for l in open('brut/serie.txt',encoding='utf-8') if '=' in l)
if d.get('FIN')!='1' or d.get('temoin_manque','x').strip('[] ')!='' : print('TÉMOIN EN ÉCHEC',d); sys.exit(1)
print('# Résultats : déployer un WordPress par git\n'); print(f"WordPress 7.2, git {d['version_git']}.\n")
for k,v in d.items():
    if k not in('FIN','version_git'): print(f'- `{k}` : {v}')
