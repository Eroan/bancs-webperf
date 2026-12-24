"""Coût du français dans WordPress. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [l.rstrip('\n').split('\t') for l in open('brut/mesures.tsv')]; G = collections.defaultdict(list)
for v, p, ms, code, q, lang, mo, fi, l10n, oc, gz, pan, tr in L: G[v, p].append(dict(ms=float(ms), code=int(code), q=int(q), lang=lang, mo=float(mo), fi=int(fi), l10n=int(l10n), gz=int(gz), pan=int(pan), tr=int(tr)))
f = lambda x, d=0: f'{x:.{d}f}'.replace('.', ','); m = lambda v, p, c: st.median(r[c] for r in G[v, p]); T = [r for g in G.values() for r in g]
N = {'anglais': 'anglais', 'francais': 'français, `.l10n.php`', 'francais-mo': 'français, `.mo`', 'anglais-8': 'anglais, tampon de 8 Mo', 'francais-8': 'français, tampon de 8 Mo'}
P = list(dict.fromkeys(p for _, p in G)); W = ' ; '.join(l.strip() for l in open('brut/versions.txt') if l.strip()); F = [l.split() for l in open('brut/fichiers.txt')]
o = ['# Résultats : le coût du français dans WordPress', '', f'Fichier produit par `synthese.py`. {W}.', '', '## Témoins', '', f"- {len(T)} mesures, {'/'.join(sorted({str(len(g)) for g in G.values()}))} par case ; réponses autres que 200 : {sum(r['code'] != 200 for r in T)} ; sans mesure interne : {sum(not r['q'] for r in T)} ; panier sans produit : {sum(not r['pan'] for r in T)}.",
     '- Langue de la page et fichiers `.l10n.php` inclus : ' + ' ; '.join(f"{v} {'/'.join(sorted({r['lang'] for p in P for r in G[v, p]}))}, {min(r['l10n'] for p in P for r in G[v, p])} à {max(r['l10n'] for p in P for r in G[v, p])}" for v in N) + '.',
     '- Fichiers de traduction installés : ' + ' ; '.join(f'`.{e}` {n}, {f(int(b) / 1048576, 1)} Mo' for e, n, b in F) + '.']
for t, c, d in (('Durée de la page (ms, médiane)', 'ms', 1), ('Pic de mémoire de la requête (Mo, médiane)', 'mo', 1)):
    o += ['', f'## {t}, et écart avec l’anglais', '', '| Page | ' + ' | '.join(N.values()) + ' |', '|---' * (len(N) + 1) + '|']
    for p in P: b = m('anglais', p, c); o.append(f'| {p} | ' + ' | '.join(f(m(v, p, c), d) + ('' if v == 'anglais' else f' ({m(v, p, c) - b:+.1f}, {(m(v, p, c) / b - 1) * 100:+.0f} %)'.replace('.', ',')) for v in N) + ' |')
o += ['', '## HTML de la page en gzip (Ko) et fichiers `.l10n.php` inclus', '', '| Page | anglais | français | dont traductions des scripts, compressées à part | fichiers `.l10n.php` en français | fichiers PHP inclus, anglais | français |', '|---|---|---|---|---|---|---|']
for p in P: o.append(f"| {p} | {f(m('anglais', p, 'gz') / 1024, 1)} | {f(m('francais', p, 'gz') / 1024, 1)} | {f(m('francais', p, 'tr') / 1024, 1)} | {f(m('francais', p, 'l10n'))} | {f(m('anglais', p, 'fi'))} | {f(m('francais', p, 'fi'))} |")
o += ['', '## État d’OPcache en fin de série', '', '| Cas | Mémoire occupée (Mo) | dont fichiers `.l10n.php` | Fichiers `.l10n.php` en cache | Tampon des chaînes (Mo) | occupé | libre | Scripts |', '|---|---|---|---|---|---|---|---|']
for v in N: e = json.load(open(f'brut/etat-{v}.json')); k = lambda c: f(e[c] / 1048576, 1); o.append(f"| {N[v]} | {k('memoire')} | {k('memoire_l10n')} | {e['l10n']} | {k('tampon')} | {k('chaines')} | {k('libre')} | {e['scripts']} |")
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
