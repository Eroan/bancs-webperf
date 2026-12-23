"""Pages de catalogue filtrées et triées, à 1 000 et 10 000 produits. Écrit RESULTATS.md."""
import base64, collections, re, statistics as st
G = collections.defaultdict(list); pire = {}; codes = collections.Counter(); res = collections.defaultdict(set)
for l in open('brut/mesures.tsv'):
    nb, p, e, ms, code, req, sql, pr, r, k, q = l.rstrip('\n').split('\t'); nb = int(nb); codes[code] += 1; total = re.findall(r'\d[\d,\u202f\xa0]*', r); G[nb, p, e].append((float(ms), int(req), float(sql), float(pr))); res[nb, p].add(total[-1] if total else r)
    if 'sans filtres' not in e: res[nb, p, 'comptes', e].add(k)
    if q and e == 'rejoué, table, sans filtres affichés': pire[nb, p] = base64.b64decode(q).decode('utf8', 'replace')
P = list(dict.fromkeys(k[1] for k in G)); P = [p for p in ('ordre par défaut', 'tri par prix', 'tri par popularité', 'une couleur', 'deux couleurs et une matière', 'une taille (déclinaisons)', 'prix de 50 à 100', 'page 20', 'recherche') if p in P]
E = ('gardé en cache', 'rejoué, table, sans filtres affichés', 'rejoué, sans table, sans filtres affichés', 'rejoué, table, filtres et comptes', 'rejoué, sans table, filtres et comptes'); f = lambda x: f'{x:.0f}'; m = lambda k, i: st.median(x[i] for x in G[k])
V = (E[0], E[3], E[4]); ecarts = [(nb, p) for nb in (1000, 10000) for p in P if len(set.union(*(res[nb, p, 'comptes', e] for e in V))) > 1]
for nb, p in ecarts: print('ÉCART', nb, p, {e: res[nb, p, 'comptes', e] for e in V})
o = ['# Résultats : filtres et tri d’un catalogue WooCommerce de 1 000 et 10 000 produits', '', 'Fichier produit par `synthese.py`. ' + ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()) + '. Thème Storefront, Redis actif, base en mémoire.', '', '## Témoins', '', '- Catalogue : ' + ' ; '.join(l.strip() for l in open('brut/catalogue.txt')) + '.',
     f"- {sum(codes.values())} pages, codes {dict(codes)} ; même nombre de résultats dans tous les états : {sum(len(res[nb, p]) == 1 for nb in (1000, 10000) for p in P)} cas sur {2 * len(P)} ; mêmes comptes affichés avec et sans table : {2 * len(P) - len(ecarts)} cas sur {2 * len(P)}{' (écart : ' + ', '.join(f'{p} à {nb}' for nb, p in ecarts) + ')' if ecarts else ''}."]
for nb in (1000, 10000):
    o += ['', f'## {nb} produits', '', '| Page | Résultats | ' + ' | '.join(e[0].upper() + e[1:] + ' (ms)' for e in E) + ' | dont SQL, mêmes états (ms) | Requête la plus longue, table, sans filtres affichés (ms) |', '|' + '---|' * (len(E) + 4)]
    for p in P: o.append(f"| {p} | {'/'.join(sorted(res[nb, p]))} | " + ' | '.join(f(m((nb, p, e), 0)) for e in E) + ' | ' + ' / '.join(f(m((nb, p, e), 2)) for e in E) + f" | {f(m((nb, p, E[1]), 3))} |")
o += ['', '## Requête la plus longue à 10 000 produits, sans filtres affichés', ''] + [f"- {p} : `{pire[10000, p][:420].replace('`', '')}`" for p in P if (10000, p) in pire]
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
