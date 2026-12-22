import json,sys
R=json.load(open('brut/serie.json')); print('# Résultats : carte SVG cliquable\n')
if any(len(o['liens']['liens'])!=4 for o in R.values()): print('TÉMOIN EN ÉCHEC',{n:o['liens'] for n,o in R.items()}); sys.exit(1)
print('Versions : '+', '.join(f"{n} {o['version']}" for n,o in R.items())+'\n\n| Forme | moteur | liens dans l\'arbre | arrêts au clavier | trait au focus | axe-core |\n|---|---|---|---|---|---|')
for f in [k for k in R['chromium'] if k!='version']:
    for n,o in R.items():
        e=o[f]; print(f"| {f} | {n} | {len(e['liens'])} : {', '.join(e['liens'])} | {len(e['tab'])} : {', '.join(e['tab'])} | {e['contour'] or '-'} | {', '.join(e['axe']) or 'aucune'} |")
print('\nLiens dans l\'arbre d\'accessibilité de Chromium lui-même (protocole DevTools) : '+' ; '.join(f"{f} {len(e['navigateur'])}" for f,e in R['chromium'].items() if f!='version'))
print('\nÀ 320 px de large, règles WCAG 2.2 AA d\'axe : '+' ; '.join(f"{f}, {n} : {', '.join(o[f]['etroit']) or 'aucune violation'}" for f in ('liens','liens et liste') for n,o in R.items()))
print('\nImage map réduite de moitié, point situé au centre de la région Est : '+', '.join(f"{n} → {o['image-map'].get('clic') or 'autre'}" for n,o in R.items()))
