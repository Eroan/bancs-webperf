"""synthese.py : brut/ -> RESULTATS.md (médianes)"""
import json, os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append; D = defaultdict(list); M = defaultdict(set)
for r in ('lent', 'rapide'):
    for l in open(f'brut/{r}.jsonl'): x = json.loads(l); D[r, x['cas'], x['etape']].append(x)
for l in open('brut/moteurs.jsonl'): x = json.loads(l); M[x['moteur'], x['cas'], x['etape']].add((x['pleines'], x['revalidees']))
K = {'un-an': '`max-age=31536000`', 'immutable': '`max-age=31536000, immutable`', 'revalide': '`max-age=0, must-revalidate`, ETag', 'sans-validateur': '`max-age=0`, ni ETag ni Last-Modified', 'no-store': '`no-store`', 'sans-en-tete-ancien': 'aucun en-tête, fichier de 200 jours'}
m = lambda r, c, e, k: st.median(x[k] for x in D[r, c, e])
w('# Résultats : ce que la politique de cache des fichiers change aux visites suivantes\n'); w(' ; '.join(open('brut/versions.txt').read().strip().split('\n')) + f". Médianes de {min(map(len, D.values()))} parcours ; 19 fichiers (une feuille, cinq scripts, treize images) ; HTML toujours revalidé.\n")
for e, t in (('premiere', 'Première page'), ('suivante', 'Page suivante, dans la foulée (connexion ouverte)'), ('retour', 'Retour plus tard (connexion fermée)'), ('rechargement', 'Rechargement')):
    w(f'## {t}\n'); w('| Politique des fichiers | Réponses 200 | Réponses 304 | Ko reçus | FCP lent (ms) | LCP lent (ms) | FCP rapide (ms) | LCP rapide (ms) |'); w('|---|---|---|---|---|---|---|---|')
    for c in K: w(f"| {K[c]} | {n(m('lent', c, e, 'pleines'))} | {n(m('lent', c, e, 'revalidees'))} | {n(m('lent', c, e, 'octets') / 1000)} | " + ' | '.join(n(m(r, c, e, k)) for r in ('lent', 'rapide') for k in ('fcp', 'lcp')) + ' |')
    w('')
w('## Requêtes envoyées par moteur\n'); w('Réponses 200 / réponses 304, sur 19 fichiers ; trois passages, une seule valeur quand ils concordent.\n'); w('| Politique | ' + ' | '.join(f'{a}, {b}' for a in ('Chrome', 'Firefox', 'WebKit') for b in ('page suivante', 'rechargement')) + ' |'); w('|---' * 7 + '|')
for c in K: w(f'| {K[c]} | ' + ' | '.join(' ou '.join(f'{a} / {b}' for a, b in sorted(M[mo, c, e])) for mo in ('chrome', 'firefox', 'webkit') for e in ('suivante', 'rechargement')) + ' |')
open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
