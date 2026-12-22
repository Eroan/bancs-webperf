import json
R=json.load(open('brut/serie.json')); n=lambda x:f"{x:,}".replace(',',' ')
o=["# Résultats : poids livré selon l'import, le découpage et la cible","",f"Relevé du {R['date'][:10]}, Node {R['node']} ; "+", ".join(f"{k} {v}" for k,v in R['versions'].items())+". Octets, gzip niveau 9 ; builds de production, déterministes.","","## Façon d'importer","","| Import | Vite : brut | Vite : gzip | webpack : brut | webpack : gzip |","|---|---|---|---|---|"]
for x in R['imports']: o.append(f"| `{x['nom']}` | {n(x['vite']['brut'])} | {n(x['vite']['gzip'])} | {n(x['webpack']['brut'])} | {n(x['webpack']['gzip'])} |")
o.append(f"| `import moment from 'moment'`, `ContextReplacementPlugin(/moment[/\\\\]locale$/, /fr/)` |  |  | {n(R['locales']['brut'])} | {n(R['locales']['gzip'])} |")
o+=["","## Moment.js importé au démarrage ou au clic","","| Import | Outil | Fichiers (gzip) |","|---|---|---|"]
for x in R['decoupage']:
  for t in('vite','webpack'): o.append(f"| {x['n']} | {t} | "+" ; ".join(f"{n(f['gzip'])}" for f in sorted(x[t]['fichiers'],key=lambda f:f['gzip']))+" |")
o+=["","## Cible des navigateurs (preset-env et `babel-plugin-polyfill-corejs3` en `usage-global`, webpack), même code source de 12 lignes","","| Requête Browserslist | Modules core-js ajoutés | Brut | Gzip |","|---|---|---|---|"]
for x in R['cibles']: o.append(f"| `{x['c']}` | {x['modules']} | {n(x['webpack']['brut'])} | {n(x['webpack']['gzip'])} |")
o+=['','Modules ajoutés pour `baseline widely available` : '+', '.join('`'+m+'`' for m in next(x for x in R['cibles'] if 'baseline' in x['c'])['liste'])+'.']
open('RESULTATS.md','w').write("\n".join(o)+"\n"); print("\n".join(o))
