"""synthese.py : brut/ -> RESULTATS.md (médianes)"""
import json, os, statistics as st
from collections import defaultdict
os.chdir(os.path.dirname(os.path.abspath(__file__)))
n = lambda v, k=0: f'{v:,.{k}f}'.replace(',', ' ').replace('.', ',')
O = []; w = O.append; lire = lambda f: open('brut/' + f).read()
def tab(tete, lignes): w('| ' + ' | '.join(tete) + ' |'); w('|' + '---|' * len(tete)); [w('| ' + ' | '.join(l) + ' |') for l in lignes]; w('')
def series(cle='cas'):
    D = {}
    for r in ('lent', 'rapide'):
        D[r] = defaultdict(list)
        for l in lire(r + '.jsonl').splitlines(): x = json.loads(l); D[r][x[cle]].append(x)
    return D
med = lambda L, k: st.median(x[k] for x in L)

D = series(); N = {'directe': 'page directe', 'un-meme-origine': 'une redirection, même origine', 'deux-meme-origine': 'deux redirections, même origine', 'trois-meme-origine': 'trois redirections, même origine', 'javascript': 'redirection par JavaScript', 'meta-refresh': 'redirection par `meta refresh`', 'apex-www-certificat-commun': 'domaine nu vers `www`, certificat commun', 'apex-www': 'domaine nu vers `www`, certificats distincts', 'http-https': 'HTTP vers HTTPS, même nom', 'http-apex-direct': 'HTTP domaine nu vers HTTPS `www`, en une fois', 'http-www-https': 'HTTP domaine nu, HTTP `www`, HTTPS `www`', 'http-https-www': 'HTTP domaine nu, HTTPS domaine nu, HTTPS `www`', 'css-redirigee': 'feuille redirigée, même origine', 'css-autre-origine': 'feuille redirigée depuis une autre origine', 'photo-redirigee': 'photo redirigée, même origine', 'photo-autre-origine': 'photo redirigée depuis une autre origine'}
w('# Résultats : ce que coûte une redirection\n'); w(f"Médianes de {min(len(v) for d in D.values() for v in d.values())} visites par cas et par réseau. " + ' '.join(lire('versions.txt').split('\n')).strip() + '\n')
for r, t in (('lent', 'Réseau lent (1,6 Mbit/s, 150 ms)'), ('rapide', 'Réseau rapide (9 Mbit/s, 60 ms)')):
    w(f'## {t}\n'); b = D[r]['directe']
    tab(['Cas', 'TTFB (ms)', 'Premier affichage (ms)', 'LCP (ms)', 'LCP ajouté (ms)', 'Redirections vues par `redirectCount`'], [[N[c], n(med(L, 'ttfb')), n(med(L, 'fcp')), n(med(L, 'lcp')), '' if c == 'directe' else f"{med(L, 'lcp') - med(b, 'lcp'):+.0f}", n(med(L, 'vus'))] for c, L in ((c, D[r][c]) for c in N)])

open('RESULTATS.md', 'w').write('\n'.join(O).rstrip() + '\n'); print('\n'.join(O))
