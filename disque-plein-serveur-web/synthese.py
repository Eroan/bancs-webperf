import sys
d=dict(l.rstrip('\n').split('=',1) for l in open('brut/serie.txt',encoding='utf-8') if '=' in l)
if d.get('FIN')!='1' or d.get('temoin_df')!='100%' or d.get('avant_session')!='session 2': print('TÉMOIN EN ÉCHEC',d); sys.exit(1)
print('# Résultats : disque plein sur un serveur web\n'); print(f"Debian {d['debian']}, nginx {d['nginx']}, PHP {d['php']}.\n")
for k,v in d.items():
    if k not in('FIN','debian','nginx','php'): print(f'- `{k}` : {v}')
