"""Blocages créés par l'ordre du head, par moteur. Écrit RESULTATS.md."""
import collections, json, re, statistics as st
E = ['chrome', 'firefox', 'webkit']; NOM = {'chrome': 'Chrome', 'firefox': 'Firefox', 'webkit': 'WebKit'}
RES = {'lent': '1,6 Mbit/s et 150 ms', 'rapide': '9 Mbit/s et 60 ms'}
L = [json.loads(l) for e in E for r in RES for l in open(f'brut/{e}-{r}.jsonl')]
V = ' ; '.join(l.strip().replace('nginx version: nginx/', 'nginx ') for l in open('brut/versions.txt') if l.strip())
f = lambda x, d=0: f'{x:.{d}f}'.replace('.', ',')
# Journal de nginx : instant de demande depuis l'arrivée de la demande du document.
J = collections.defaultdict(list)
for e in E:
    for r in RES:
        for l in open(f'brut/{e}-{r}-nginx.log'):
            fin, duree, code, url = l.split(); k = re.match(r'/v/([^/]+)/([^?]+)', url)
            if k: J[k[1]].append((k[2], (float(fin) - float(duree)) * 1000))
for r in L:
    j = J[r['id']]; r['t0'] = min(t for n, t in j if n.endswith('.html')); r['doc'] = sum(n.endswith('.html') for n, _ in j)
    r['dem'] = {}
    for n, t in j: r['dem'][n] = min(t - r['t0'], r['dem'].get(n, 1e9))
    r['srcset'] = '+'.join(sorted(n for n, _ in j if n in ('petite.jpg', 'moyenne.jpg')))
G = collections.defaultdict(list)
for r in L: G[r['moteur'], r['reseau'], r['cas']].append(r)
m = lambda k, c: st.median(r[c] for r in G[k])
mm = lambda k, c: f"{min(r[c] for r in G[k]):.0f} à {max(r[c] for r in G[k]):.0f}"
uni = lambda c, t: '/'.join(sorted({str(r[c]) for r in L if t(r['cas'])}))
o = ['# Résultats : blocages évités par l’ordre CAPO, dans trois moteurs', '', f'Fichier produit par `synthese.py`. {V}.', '', '## Témoins', '',
     f"- {len(L)} premières visites, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; protocole : {uni('proto', lambda c: 1)} ; largeur de page : {uni('largeur', lambda c: 1)} px ; scripts exécutés : ordres complets {uni('scripts', lambda c: c in ('capo', 'cms', 'inverse'))}, ordres avec tiers {uni('scripts', lambda c: c.startswith('tiers'))}."]


def ordres(x, N, titre):
    o.extend(['', f'## {titre}, {RES[x]}', '', '| Ordre | ' + ' | '.join(f'{NOM[e]} : premier affichage | min à max | titre | photo reçue' for e in E) + ' |', '|---|' + '---|' * 12])
    for c, n in N.items():
        o.append(f'| {n} | ' + ' | '.join(f"{f(m((e, x, c), 'fcp'))} | {mm((e, x, c), 'fcp')} | {f(m((e, x, c), 'titre'))} | {f(m((e, x, c), 'photo'))}" for e in E) + ' |')


N = {'capo': 'CAPO', 'capo-image-async-apres-css': 'CAPO, photo et script `async` après les feuilles', 'cms': 'ordre courant d’un CMS', 'inverse': 'ordre exactement inverse', 'capo-gros-json-fin': 'CAPO, 30 Ko de JSON-LD à la fin du `head`', 'gros-json-devant': 'CAPO, les mêmes 30 Ko en haut'}
T = {'tiers-capo': 'CAPO', 'tiers-cms': 'ordre courant d’un CMS', 'tiers-inverse': 'ordre exactement inverse'}
for x in RES: ordres(x, N, 'Ordres complets')
for x in RES: ordres(x, T, 'Ordres avec un script tiers synchrone de 600 ms')
o += ['', f"## Un blocage par page, {RES['lent']}", '', '| Blocage | Mesure | ' + ' | '.join(f'{NOM[e]}, bon ordre | mauvais ordre | écart' for e in E) + ' |', '|---|---|' + '---|' * 9]
INJ = 'script injecteur après une feuille de 1 s'; COD = '`meta charset` après 1 024 octets'
for n, a, b, c, lib in (('titre après un script synchrone de 1 s', 'titre-avant', 'titre-apres', 'titre', 'titre lu'), (INJ, 'injection-avant', 'injection-apres', 'injecte', 'script injecté demandé'),
                        (INJ, 'injection-avant', 'injection-apres', 'fcp', 'premier affichage'), (COD, 'codage-avant', 'codage-apres', 'fcp', 'premier affichage'), (COD, 'codage-avant', 'codage-apres', 'doc', 'demandes du document')):
    o.append(f'| {n} | {lib} | ' + ' | '.join(f"{f(m((e, 'lent', a), c))} | {f(m((e, 'lent', b), c))} | {m((e, 'lent', b), c) - m((e, 'lent', a), c):+.0f}" for e in E) + ' |')
K = [r for r in L if r['cas'].startswith('codage')]
o += ['', f"Texte accentué lu juste dans les pages « codage » : {sum(r['accent'] for r in K)} visites sur {len(K)}.", '', '| Image choisie par un préchargement à `imagesrcset` (390 ou 980 px) | Chrome | WebKit |', '|---|---|---|']
for c, n in (('viewport-avant', 'balise viewport avant'), ('viewport-apres', 'balise viewport après')):
    o.append(f'| {n} | ' + ' | '.join(', '.join(f'{a} ({b})' for a, b in collections.Counter(r['srcset'] for r in G[e, 'lent', c]).items()) for e in ('chrome', 'webkit')) + ' |')
D = [('d-async.js', '`<script async>`'), ('d-import.css', '`@import` dans un `<style>`'), ('d-feuille.css', 'feuille de style'), ('f.woff2', '`preload` de police'), ('d-prechargee.jpg', '`preload` d’image'), ('d-module.js', '`modulepreload`'), ('d-defer.js', '`<script defer>`'), ('d-corps.jpg', 'image du corps, `fetchpriority="high"`')]
o += ['', f"## Ce qui est demandé pendant qu’un script synchrone de 1 s bloque l’analyse, {RES['lent']}", '', '| Balise placée après le script | ' + ' | '.join(f'{NOM[e]}, sans script bloquant | derrière le script | derrière, avec une CSP en `<meta>`' for e in E) + ' |', '|---|' + '---|' * 9]


def dem(e, c, n):
    v = [r['dem'].get(n) for r in G[e, 'lent', c]]; w = [x for x in v if x is not None]
    return (f(st.median(w)) + (f' ({len(w)} sur {len(v)})' if len(w) < len(v) else '')) if w else 'jamais'


for n, lib in D: o.append(f'| {lib} | ' + ' | '.join(dem(e, c, n) for e in E for c in ('decouverte-temoin', 'decouverte', 'decouverte-csp')) + ' |')
PC = collections.defaultdict(list)
for l in open('brut/preconnect.jsonl'): r = json.loads(l); PC[r['moteur'], r['cas']].append(r['cnx'])
pc = lambda v: 'aucune connexion' if not [x for x in v if x is not None] else f(st.median([x for x in v if x is not None])) + f" ({sum(x is not None for x in v)} sur {len(v)})"
o += ['', '## `preconnect` et script synchrone de 1 s, serveurs locaux sans bridage', '', '| Page | Chrome : connexion ouverte à | Firefox | WebKit |', '|---|---|---|---|']
for c, n in (('seul', '`preconnect` seul'), ('avant', '`preconnect` avant le script'), ('apres', '`preconnect` après le script'), ('aucun', 'script seul, témoin sans `preconnect`')): o.append(f'| {n} | ' + ' | '.join(pc(PC[e, c]) for e in E) + ' |')
Q = collections.defaultdict(list)
for e in E:
    for l in open(f'brut/{e}-lent-complement.jsonl'): r = json.loads(l); Q[e, r['cas']].append(r)
q = lambda k, c: st.median(r[c] for r in Q[k])
o += ['', f"## `preconnect` vers le tiers dont le script est déjà dans le `head`, {RES['lent']}, série complémentaire", '', f"{sum(map(len, Q.values()))} visites, {'/'.join(sorted({str(len(v)) for v in Q.values()}))} par case.", '', '| Ordre | ' + ' | '.join(f'{NOM[e]} : script tiers reçu | premier affichage | min à max' for e in E) + ' |', '|---|' + '---|' * 9]
for c, n in (('tiers-capo', 'CAPO, `preconnect` en tête'), ('tiers-capo-sans-preconnect', 'CAPO, sans `preconnect`'), ('tiers-cms-preconnect-en-tete', 'CMS, `preconnect` en tête'), ('tiers-cms', 'CMS, `preconnect` après le script'), ('tiers-cms-sans-preconnect', 'CMS, sans `preconnect`')):
    o.append(f'| {n} | ' + ' | '.join(f"{f(q((e, c), 'tiersFin'))} | {f(q((e, c), 'fcp'))} | {min(r['fcp'] for r in Q[e, c]):.0f} à {max(r['fcp'] for r in Q[e, c]):.0f}" for e in E) + ' |')
o += ['', 'Durées en millisecondes, médianes. Premier affichage, titre, script injecté et photo : depuis le début de la navigation. Tableaux de découverte et de `preconnect` : instant vu par le serveur, depuis l’arrivée de la demande du document.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
