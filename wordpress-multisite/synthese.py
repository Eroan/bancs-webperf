import sys
d={}
for l in open('brut/serie.txt',encoding='utf-8'):
    if '=' in l:
        k,v=l.rstrip('\n').split('=',1)
        if k.replace('_','').isalnum(): d[k]=v.strip()
if d.get('FIN')!='1' or d.get('sites_en_base')!='120' or d.get('cron_temoin_echu')!='1': print('TÉMOIN EN ÉCHEC'); sys.exit(1)
print('# Résultats : WordPress multisite\n'); print(f"WordPress {d['version_wp']}, {d['version_cli']}, MariaDB 11.8, réseau de {d['sites_en_base']} sites en sous-dossiers.\n")
par=(int(d['tables_120_sites'])-int(d['tables_1_site']))/119
print(f'- Tables ajoutées par site : {par:g}')
for k,v in d.items():
    if k not in ('FIN','version_wp','version_cli'): print(f'- `{k}` : {v}')
