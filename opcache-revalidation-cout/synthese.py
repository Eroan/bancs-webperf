"""Médianes de pages par réglage et appels système. Écrit RESULTATS.md."""
import collections, json, statistics as st
G = collections.defaultdict(list); ok = n = 0
for l in open('brut/mesures.tsv'):
    v, p, ms, k, o = l.rstrip('\n').split('\t'); G[v, p].append(float(ms)); n += 1; ok += k == '200' and o == '1'
E = {l.split('\t')[0]: json.loads(l.split('\t')[1]) for l in open('brut/etats.txt')}
N = {'f0': '`revalidate_freq=0`', 'f2': '`revalidate_freq=2` (défaut)', 'v0': '`validate_timestamps=0`'}
f = lambda x: f'{x:.1f}'.replace('.', ',')
A = {tuple(l.split('\t')[:3]): l.rstrip('\n').split('\t')[3:] for l in open('brut/appels.tsv')}
o = ['# Résultats : ce que coûte la revérification des fichiers par OPcache', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt')) + '.', '', '## Témoins', '', f'- {ok} pages complètes en 200 sur {n}.']
o += [f"- {N[v]} : `validate_timestamps={e['validate']}`, `revalidate_freq={e['freq']}`, {e['scripts']} fichiers en cache, {e['misses']} compilations." for v, e in E.items()]
o += ['', '## Durée des pages (ms)', '', '| Réglage | Accueil, médiane | 1er à 9e décile | Boutique, médiane | 1er à 9e décile |', '|---|---|---|---|---|']


def c(v, p):
    q = st.quantiles(G[v, p], n=10)
    return f'{f(st.median(G[v, p]))} | {f(q[0])} à {f(q[8])}'


o += [f"| {N[v]} | {c(v, 'accueil')} | {c(v, 'boutique')} |" for v in N]
o += ['', "## Appels système de lecture d'état de fichiers pendant une page", '', '| Réglage | Page | Pause avant la page | Lectures d’état | Lignes citant un `.php`, accès et ouvertures compris |', '|---|---|---|---|---|']
o += [f"| {N[v]} | {'accueil' if p == '/' else 'boutique'} | {s} s | {a[0]} | {a[1]} |" for (v, p, s), a in A.items()]
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
