"""Médianes par poids de feuille, bloquante ou précédée du CSS critique en ligne. Écrit RESULTATS.md."""
import collections, json, statistics as st
T = json.load(open('brut/variantes.json'))
L = [json.loads(l) for r in ('lent', 'rapide') for l in open(f'brut/{r}.jsonl')]
G = collections.defaultdict(list)
for r in L: G[r['reseau'], r['v']].append(r)
m = lambda k, c: st.median(r[c] for r in G[k])
e = lambda k, c: f"{min(r[c] for r in G[k])} à {max(r[c] for r in G[k])}"
ko = lambda o: f'{o / 1024:.1f}'.replace('.', ',')
o = ['# Résultats : poids de la feuille bloquante et CSS critique en ligne', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '. Processeur ralenti quatre fois.', '', '## Témoins', '',
     f"- {len(L)} chargements, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; tous en h2 : {'oui' if {r['proto'] for r in L} == {'h2'} else 'NON'} ; largeur {', '.join(sorted({str(r['large']) for r in L}))} px ; élément du LCP : {dict(collections.Counter(r['el'] for r in L))} ; CLS le plus fort : {max(r['cls'] for r in L)}.", '',
     '## Poids', '', '| Feuille | Transmis (Ko) | Décodé (Ko) |', '|---|---|---|'] + [f'| {k} Ko | {ko(a)} | {ko(b)} |' for k, (a, b) in T['feuilles'].items()] + ['', f"HTML transmis : {ko(T['html']['50-bloquante'])} Ko avec la feuille externe, {ko(T['html']['50-critique'])} Ko avec 7 Ko de CSS critique en ligne. Image principale : 107,7 Ko.", '']
for reseau, lib in (('lent', '1,6 Mbit/s et 150 ms'), ('rapide', '9 Mbit/s et 60 ms')):
    ref = m((reseau, '0-aucune'), 'fcp'); refl = m((reseau, '0-aucune'), 'lcp')
    o += [f'## {lib}', '', '| Feuille transmise | Chargement | Feuille reçue | FCP | min à max | FCP, écart à la page sans feuille | LCP (image) | min à max | LCP, écart |', '|---|---|---|---|---|---|---|---|---|']
    for v in T['variantes']:
        k = (reseau, v); p, c = v.split('-')
        o.append(f"| {p + ' Ko' if p != '0' else 'aucune'} | {dict(aucune='CSS de base en ligne', bloquante='bloquante', critique='critique en ligne, feuille sans bloquer')[c]} | {m(k, 'css'):.0f} | {m(k, 'fcp'):.0f} | {e(k, 'fcp')} | {m(k, 'fcp') - ref:+.0f} | {m(k, 'lcp'):.0f} | {e(k, 'lcp')} | {m(k, 'lcp') - refl:+.0f} |")
    o.append('')
o.append('Durées en millisecondes depuis le début de la navigation, connexion comprise.')
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
