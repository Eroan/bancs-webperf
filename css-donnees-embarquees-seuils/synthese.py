"""Icônes et police embarquées en base64. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
R = {'lent': '1,6 Mbit/s et 150 ms', 'rapide': '9 Mbit/s et 60 ms'}
V = ' ; '.join(l.strip().replace('nginx version: nginx/', 'nginx ') for l in open('brut/versions.txt') if l.strip())
f = lambda x, d=0: f'{x:.{d}f}'.replace('.', ',')
G = collections.defaultdict(list)
m = lambda k, c: st.median(r[c] for r in G[k])
mm = lambda k, c: f"{min(r[c] for r in G[k]):.0f} à {max(r[c] for r in G[k]):.0f}"
def fin(o): open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
Z = json.load(open('brut/tailles.json')); PIED = 'Durées en millisecondes, médianes, depuis le début de la navigation.'
for r in L: r['complet'] = max(r['fcp'], r['icones'], r['police']); G[r['reseau'], r['cas']].append(r)
N = {'temoin': 'ni icône ni police', 'dedans-2': 'une icône de 2 Ko, embarquée', 'fichiers-2': 'une icône de 2 Ko, en fichier', 'dedans-10': 'cinq icônes de 2 Ko, embarquées', 'fichiers-10': 'cinq icônes de 2 Ko, en fichiers', 'dedans-50': 'cinq icônes de 10 Ko, embarquées', 'fichiers-50': 'cinq icônes de 10 Ko, en fichiers', 'dedans-100': 'cinq icônes de 20 Ko, embarquées', 'fichiers-100': 'cinq icônes de 20 Ko, en fichiers', 'police-dedans': 'police de 24 Ko, embarquée', 'police-fichier': 'police de 24 Ko, en fichier', 'police-prechargee': 'police de 24 Ko, en fichier préchargé'}
o = ['# Résultats : icônes et police en base64 dans la feuille de style', '', f'Fichier produit par `synthese.py`. {V}.', '', '## Témoins', '', f"- {len(L)} premières visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; icônes demandées par cas : " + ', '.join(f"{c} {'/'.join(sorted({str(r['nbIcones']) for r in L if r['cas'] == c}))}" for c in N if 'police' not in c) + f" ; police chargée : {sum(r['polices'] == 'loaded' for r in L)} visites sur {sum('police' in r['cas'] for r in L)}."]
for x, lib in R.items():
    b = m((x, 'temoin'), 'fcp'); o += ['', f'## {lib}', '', '| Livraison | Feuille transférée (Ko) | Feuille reçue | FCP | min à max | Écart avec le témoin | Tout affiché | min à max |', '|---|---|---|---|---|---|---|---|']
    for c in N: k = (x, c); o.append(f"| {N[c]} | {f(m(k, 'transfere') / 1024, 1)} | {f(m(k, 'feuille'))} | {f(m(k, 'fcp'))} | {mm(k, 'fcp')} | {m(k, 'fcp') - b:+.0f} | {f(m(k, 'complet'))} | {mm(k, 'complet')} |")
    o += ['', '| Contenu | FCP, embarqué moins fichiers | Tout affiché, embarqué moins fichiers |', '|---|---|---|']
    for l, d, q in [(f'{n} Ko d’icônes', f'dedans-{n}', f'fichiers-{n}') for n in (2, 10, 50, 100)] + [('police, face au fichier simple', 'police-dedans', 'police-fichier'), ('police, face au fichier préchargé', 'police-dedans', 'police-prechargee')]: o.append(f"| {l} | {m((x, d), 'fcp') - m((x, q), 'fcp'):+.0f} | {m((x, d), 'complet') - m((x, q), 'complet'):+.0f} |")
o += ['', PIED + ' « Tout affiché » : le plus tardif du premier affichage, de la dernière icône reçue et de la police reçue.']; fin(o)
