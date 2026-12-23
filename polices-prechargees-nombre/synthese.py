"""Médianes par réseau, contenu principal, nombre de polices préchargées et place dans l'en-tête. Écrit RESULTATS.md."""
import collections, glob, json, statistics as st
L = [json.loads(l) for f in sorted(glob.glob('brut/*.jsonl')) for l in open(f)]
G = collections.defaultdict(list)
for r in L: G[r['reseau'], r['cas'], r['place'], r['n']].append(r)
med = lambda k, c: st.median(r[c] for r in G[k])
nb = {len(v) for v in G.values()}
o = ['# Résultats : combien de polices précharger, et où', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '.', '', '## Témoins', '',
     f"- {len(L)} chargements, {'/'.join(map(str, sorted(nb)))} par case ; tous en h2 : {'oui' if {r['proto'] for r in L} == {'h2'} else 'NON'} ; cinq polices demandées une seule fois à chaque chargement : {'oui' if {r['polices'] for r in L} == {5} else 'NON'}.",
     f"- Élément du LCP, page de texte : {dict(collections.Counter(r['el'] for r in L if r['cas'] == 'texte'))} ; page à image : {dict(collections.Counter(r['el'] for r in L if r['cas'] == 'image'))}.",
     f"- CLS le plus fort : {max(r['cls'] for r in L)}.", '', '## Poids', ''] + ['- `' + l.split()[1] + '` : ' + l.split()[0] + ' octets' for l in open('brut/tailles.txt') if 'total' not in l] + ['']
R = {'lent': '1,6 Mbit/s et 150 ms', 'rapide': '9 Mbit/s et 60 ms'}
for reseau, lib in R.items():
    for cas in ('texte', 'image'):
        o += [f"## {'Page de texte' if cas == 'texte' else 'Page à grande image'}, {lib}", '', '| Polices préchargées | Place | Feuille de style reçue | FCP | min à max | LCP | min à max | Police du titre reçue |', '|---|---|---|---|---|---|---|---|']
        for place in ('avant', 'apres'):
            for n in (0, 1, 2, 3, 5):
                k = (reseau, cas, place, n)
                if k not in G: continue
                e = lambda c: f"{min(r[c] for r in G[k])} à {max(r[c] for r in G[k])}"
                o.append(f"| {n} | {'aucune' if not n else 'avant la feuille' if place == 'avant' else 'après la feuille'} | {med(k, 'css'):.0f} | {med(k, 'fcp'):.0f} | {e('fcp')} | {med(k, 'lcp'):.0f} | {e('lcp')} | {med(k, 'titre'):.0f} |")
        o.append('')
o += ['## Où WordPress écrit le préchargement', '', 'Numéro de ligne dans le `<head>`, WordPress 7.2 (`place-wordpress.sh`).', '', '| Thème | Filtre `wp_preload_resources` | `wp_head`, priorité 9 | Première feuille externe | Dernière feuille externe | Feuilles externes |', '|---|---|---|---|---|---|'] + ['| ' + ' | '.join(l.rstrip('\n').split('\t')) + ' |' for l in open('brut/place-wordpress.tsv')] + ['']
o.append('Durées en millisecondes depuis le début de la navigation, connexion comprise.')
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
