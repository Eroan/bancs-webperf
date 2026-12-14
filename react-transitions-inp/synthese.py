#!/usr/bin/env python3
"""Synthèse du banc react-transitions-inp : imprime RESULTATS.md sur la sortie standard.

Usage : python3 synthese.py <dossier de série>
Lit prod.json, profiling.json, traces/pistes.json, chargement.json, versions.txt, calibrage.txt, machine.txt.
Sortie 0 si tout passe ; 1 si un témoin échoue ou un passage est incomplet ; 3 si un verdict du chargement
varie d'un passage à l'autre ; 2 si un fichier attendu manque.
"""
import json
import os
import statistics
import sys
from collections import Counter

D = sys.argv[1]
TEMOIN_MIN, TEMOIN_MAX = 100, float(os.environ.get('TEMOIN_MAX', '150'))   # borne haute fixée au pilote bridé
code = 0


def charger(nom):
    f = os.path.join(D, nom)
    if not os.path.exists(f):
        print(f'FICHIER ABSENT : {f}', file=sys.stderr)
        sys.exit(2)
    with open(f, encoding='utf-8') as h:
        return json.load(h)


def lire(nom):
    f = os.path.join(D, nom)
    return open(f, encoding='utf-8').read().strip() if os.path.exists(f) else '(absent)'


def med(xs):
    return statistics.median(xs) if xs else float('nan')


def q(xs, f):   # même règle que report.mjs de l'auteur
    s = sorted(xs)
    return s[int(f * (len(s) - 1))] if s else float('nan')


def r(x):
    return 'n.d.' if x != x else f'{round(x):d}'


def frappes(events):
    g = {}
    for e in events:
        if e['interactionId']:
            g.setdefault(e['interactionId'], []).append(e)
    out = []
    for es in g.values():
        st = min(e['startTime'] for e in es)
        du = max(e['duration'] for e in es)
        ps = min(e['processingStart'] for e in es)
        pe = max(e['processingEnd'] for e in es)
        out.append({'st': st, 'duree': du, 'attente': ps - st, 'traitement': pe - ps, 'presentation': st + du - pe})
    return sorted(out, key=lambda x: x['st'])


def par_passage(x):
    f = frappes(x['events'])
    pire = max(f, key=lambda y: y['duree']) if f else None
    sl = 0
    for l in x['loafs']:
        if l.get('styleAndLayoutStart'):
            sl += l['startTime'] + l['duration'] - l['styleAndLayoutStart']
    return {
        'inp': pire['duree'] if pire else 0, 'attente': pire['attente'] if pire else 0,
        'traitement': pire['traitement'] if pire else 0, 'presentation': pire['presentation'] if pire else 0,
        'rang': (f.index(pire) + 1) if pire else 0, 'mediane': med([y['duree'] for y in f]) if f else 0,
        'n': len(f), 'loafs': len(x['loafs']), 'styleLayout': sl,
        'rendues': x['rowsRendered'], 'commitees': x['rowsCommitted'], 'script': x['scriptMs'],
        'profiler': sum(c['actualDuration'] for c in x.get('commits', []) if c['phase'] != 'mount'),
        'frappes': f,
    }


def plage(xs):
    return f"{r(med(xs))} [{r(q(xs, .25))}, {r(q(xs, .75))}] ({r(min(xs))} à {r(max(xs))})"


print('# Résultats : transitions React et INP\n')
print('Imprimé par `synthese.py` à partir des données brutes du dossier ; aucun chiffre calculé à part.\n')
print('## Poste et versions\n')
print('```\n' + lire('versions.txt') + '\n```\n')
print('Calibrage (sans fenêtre) :\n\n```\n' + '\n'.join(l for l in lire('calibrage.txt').splitlines() if l.startswith(('x', 'BI_', 'TAUX', 'CHROME', 'taux'))) + '\n```\n')
print('Machine au repos (relevés avant chaque étape) :\n\n```\n' + '\n'.join(l for l in lire('machine.txt').splitlines() if l.startswith(('#', 'inactivité'))) + '\n```\n')

series = {}
for build in ('prod', 'profiling'):
    s = charger(f'{build}.json')
    series[build] = s
    print(f"## Série `{build}` : Chrome {s['chrome'].split('/')[-1]}, ×{s['taux']}, {s['gap']} ms entre frappes, requête « {s['query']} »\n")
    inc = [x for x in s['res'] if not x.get('complet')]
    print(f"Passages : {len(s['res'])} ; incomplets : {len(inc)}" + (' (' + ', '.join(f"p{x['passage']} {x['scenario']}/{x['mode']}" for x in inc) + ')' if inc else '') + '\n')
    if inc:
        code = max(code, 1)
    tem = [par_passage(x) for x in s['res'] if x['mode'] == 'temoin' and x.get('complet')]
    ok_t = [t for t in tem if t['n'] == 8 and all(TEMOIN_MIN <= y['traitement'] <= TEMOIN_MAX for y in t['frappes'])]
    trait = [y['traitement'] for t in tem for y in t['frappes']]
    print(f"Témoin (gestionnaire de 100 ms) : {len(ok_t)}/{len(tem)} passages conformes (8 frappes, traitement de chacune entre {TEMOIN_MIN} et {TEMOIN_MAX:g} ms) ; traitement des frappes {plage(trait) if trait else 'n.d.'} ms\n")
    if len(ok_t) != len(tem) or not tem:
        code = max(code, 1)
        print('**TÉMOIN EN ÉCHEC**\n')
    print('INP en médiane [p25, p75] (min à max), en ms ; phases de la pire frappe et autres colonnes en médiane.\n')
    entete = '| Scénario | Mode | INP | Attente | Traitement | Présentation | Frappe médiane | Pire frappe (rang : passages) | Attente ≥ 16 ms | LoAF | Style et mise en page des LoAF | Lignes rendues | Lignes commitées | Script (ms) |'
    if build == 'profiling':
        entete += ' Profiler (ms) | Profiler / script |'
    print(entete)
    print('|' + '---|' * (entete.count('|') - 1))
    for sc in s['scenarios']:
        for mode in ('urgent', 'transition', 'deferred'):
            p = [par_passage(x) for x in s['res'] if x['scenario'] == sc and x['mode'] == mode and x.get('complet')]
            if not p:
                continue
            g = lambda k: [y[k] for y in p]
            rangs = ', '.join(f'{k} : {v}' for k, v in sorted(Counter(g('rang')).items()))
            att = sum(1 for y in p if y['attente'] >= 16)
            ligne = (f"| {sc} | {mode} | {plage(g('inp'))} | {r(med(g('attente')))} | {r(med(g('traitement')))} | {r(med(g('presentation')))} | "
                     f"{r(med(g('mediane')))} | {rangs} | {att}/{len(p)} | {r(med(g('loafs')))} | {r(med(g('styleLayout')))} | "
                     f"{r(med(g('rendues')))} | {r(med(g('commitees')))} | {r(med(g('script')))} |")
            if build == 'profiling':
                ratio = [y['profiler'] / y['script'] for y in p if y['script']]
                ligne += f" {r(med(g('profiler')))} | {med(ratio):.2f} |"
            print(ligne)
    print()

print('## Production contre profilage (même scénario, même mode)\n')
print('| Scénario | Mode | INP production | INP profilage | Plages disjointes |')
print('|---|---|---|---|---|')
for sc in ('cpu', 'dom'):
    for mode in ('urgent', 'transition', 'deferred'):
        a = [par_passage(x)['inp'] for x in series['prod']['res'] if x['scenario'] == sc and x['mode'] == mode and x.get('complet')]
        b = [par_passage(x)['inp'] for x in series['profiling']['res'] if x['scenario'] == sc and x['mode'] == mode and x.get('complet')]
        if a and b:
            dis = max(a) < min(b) or max(b) < min(a)
            print(f"| {sc} | {mode} | {plage(a)} | {plage(b)} | {'oui' if dis else 'non'} |")
print()

# Traces
tr = charger('traces/pistes.json')
print(f"## Traces du build de profilage (×{tr['taux']}, Chrome {tr['chrome'].split('/')[-1]})\n")
print('Recouvrement : événements `input` dont l\'`EventDispatch` recouvre un span de la piste nommée (entre parenthèses, recouvrement en ms).\n')
print('| Trace | Complète | Spans « Interrupted Render » | `input` ∩ « Remaining Effects » de la piste Blocking | `input` ∩ « Remaining Effects » de la piste Transition | `input` ∩ « Update Blocked » | Plus long `input` (ms) |')
print('|---|---|---:|---|---|---:|---:|')
noms = Counter()
recouv = {}
for t in tr['resume']:
    if not t.get('fil'):
        print(f"| {t['fichier']} | fil principal absent | | | | |")
        code = max(code, 1)
        continue
    for s_ in t['pistes']:
        noms[(s_['piste'], s_['nom'])] += 1
    ir = sum(1 for s_ in t['pistes'] if s_['nom'] == 'Interrupted Render')
    inputs = [e for e in t['entrees'] if e['type'] == 'input']

    def recouvre(nom, piste=None):
        out = []
        for e in inputs:
            o = sum(max(0, min(e['fin'], s_['fin']) - max(e['debut'], s_['debut'])) for s_ in t['pistes'] if s_['nom'] == nom and (piste is None or s_['piste'] == piste))
            if o > 0:
                out.append(o / 1000)
        return out
    re_b = recouvre('Remaining Effects', 'Blocking')
    re_t = recouvre('Remaining Effects', 'Transition')
    ub = recouvre('Update Blocked')
    recouv[(t['scenario'], t['mode'])] = recouv.get((t['scenario'], t['mode']), []) + [sum(1 for x in re_t if x >= 1)]
    plus_long = max(((e['fin'] - e['debut']) / 1000 for e in inputs), default=0)
    fmt = lambda xs: f"{len(xs)}" + (f" ({', '.join(r(x) for x in xs)})" if xs else '')
    print(f"| {t['scenario']}/{t['mode']} p{t['passage']} | {t['complet']} | {ir} | {fmt(re_b)} | {fmt(re_t)} | {len(ub)} | {r(plus_long)} |")
print('\nSpans des pistes de React, toutes traces confondues (piste, nom : nombre) :\n')
for (p_, n_), k in sorted(noms.items()):
    print(f'- {p_}, {n_} : {k}')
print()

# Chargement
ch = charger('chargement.json')
print(f"## Chargement du composant React à 1 000 lignes (×{ch['taux']}, Chrome {ch['chrome'].split('/')[-1]}, 412 × 823 mobile)\n")
print('Chaque tâche longue est classée par les scripts des Long Animation Frames qui y commencent : « module » (`module-script`), '
      '« planificateur » (`MessagePort.onmessage`), « sans script ». Verdicts contrôlés d\'un passage à l\'autre : rendu hors de la '
      'tâche du module (script `MessagePort.onmessage` d\'au moins 30 ms) et tâche longue sans script ; le nombre de tâches longues '
      'est déclaré variable (première mise en page de la page vide dans la tâche du module ou avant).\n')
print('| Variante | Passages complets | Tâches longues (nombre : passages) | Suite des tâches longues (passages) | Durée par classe (médiane, ms) | Rendu hors de la tâche du module | Tâche longue sans script | Prêt (ms) |')
print('|---|---|---|---|---|---|---|---|')
verdicts = {}


def classer(x):
    out = []
    for lt in x['lt']:
        dedans = [s_ for l in x['loaf'] for s_ in l['scripts'] if lt['s'] - 1 <= s_['s'] <= lt['s'] + lt['d']]
        if any(s_['invokerType'] == 'module-script' for s_ in dedans):
            c = 'module'
        elif any(s_['invoker'] == 'MessagePort.onmessage' for s_ in dedans):
            c = 'planificateur'
        elif not dedans:
            c = 'sans script'
        else:
            c = 'autre script'
        out.append((c, lt['d']))
    return out


for v in ('react', 'flushsync'):
    p = [x for x in ch['res'] if x['variante'] == v]
    comp = [x for x in p if x.get('complet')]
    if len(comp) != len(p) or not comp:
        code = max(code, 1)
    nb = Counter(len(x['lt']) for x in comp)
    suites = Counter(' → '.join(c for c, _ in classer(x)) for x in comp)
    par_classe = {}
    for x in comp:
        for c, d_ in classer(x):
            par_classe.setdefault(c, []).append(d_)
    hors = Counter(any(s_['invoker'] == 'MessagePort.onmessage' and s_['d'] >= 30 for l in x['loaf'] for s_ in l['scripts']) for x in comp)
    sans = Counter(any(c == 'sans script' for c, _ in classer(x)) for x in comp)
    verdicts[v] = (set(hors), set(sans), nb)
    if len(hors) > 1 or len(sans) > 1:
        code = max(code, 3)
        print(f'**VERDICT VARIABLE ({v})**\n')
    oui = lambda c: ', '.join(f"{'oui' if k else 'non'} : {n}" for k, n in sorted(c.items()))
    print(f"| {v} | {len(comp)}/{len(p)} | {', '.join(f'{k} : {n}' for k, n in sorted(nb.items()))} | "
          + ' ; '.join(f'{s_} ({n})' for s_, n in suites.most_common()) + ' | '
          + ' ; '.join(f'{c} {r(med(ds))} ({r(min(ds))} à {r(max(ds))})' for c, ds in sorted(par_classe.items())) + f" | {oui(hors)} | {oui(sans)} | {plage([x['pret']['t'] for x in comp])} |")
print()
ct = charger('chargement-traces.json')
print(f"Composition des tâches d\'au moins 30 ms du fil principal (traces, {len(ct['res'])} chargements tracés, à part de la série) :\n")
print('| Chargement tracé | Tâche (début ms depuis la navigation, durée ms) : contenu le plus long |')
print('|---|---|')
for x in ct['res']:
    for t in x.get('taches', []):
        print(f"| {x['variante']} p{x['passage']} | {t['debut']}, {t['duree']} : {', '.join(t['haut'][:4])}" + (f" ; scripts {', '.join(t['scripts'])}" if t['scripts'] else '') + ' |')
print()

# Attendus
print('## Attendus contre obtenus\n')


def inps(build, sc, mode):
    return [par_passage(x) for x in series[build]['res'] if x['scenario'] == sc and x['mode'] == mode and x.get('complet')]


u, t_, d_ = (inps('prod', 'cpu', m) for m in ('urgent', 'transition', 'deferred'))
a1 = (med([y['inp'] for y in t_]) < med([y['inp'] for y in u]) / 3 and med([y['inp'] for y in d_]) < med([y['inp'] for y in u]) / 3
      and max(y['inp'] for y in t_ + d_) < min(y['inp'] for y in u) and med([y['loafs'] for y in t_]) == 0)
du, dt, dd = (inps('prod', 'dom', m) for m in ('urgent', 'transition', 'deferred'))
a2 = (med([y['inp'] for y in dt]) >= med([y['inp'] for y in du]) / 2 and sum(y['attente'] >= 16 for y in dt) > len(dt) / 2
      and sum(y['attente'] >= 16 for y in du) == 0)
a3 = med([y['inp'] for y in inps('prod', 'domcap', 'urgent')]) < 200
a4 = (all(y['rendues'] > y['commitees'] for y in t_ + d_) and all(y['rendues'] == y['commitees'] for y in u))
pu, pt = inps('profiling', 'cpu', 'urgent'), inps('profiling', 'cpu', 'transition')
ra = lambda ps: med([y['profiler'] / y['script'] for y in ps if y['script']])
a5 = ra(pt) < ra(pu) / 2
a6 = (any(sum(1 for s_ in t['pistes'] if s_['nom'] == 'Interrupted Render') for t in tr['resume'] if (t['scenario'], t['mode']) == ('cpu', 'transition'))
      and any(n > 0 for n in recouv.get(('dom', 'transition'), [])))
a7 = any(
    (lambda a, b: a and b and (max(a) < min(b) or max(b) < min(a)))(
        [y['inp'] for y in inps('prod', sc, m)], [y['inp'] for y in inps('profiling', sc, m)])
    for sc in ('cpu', 'dom') for m in ('urgent', 'transition', 'deferred'))
a8 = (set(verdicts['react'][2]) == {2} and set(verdicts['flushsync'][2]) == {1} and verdicts['react'][0] == {True} and verdicts['flushsync'][0] == {False})
a9 = all(
    (lambda a, b: a and b and not (max(a) < min(b) or max(b) < min(a)))(
        [y['inp'] for y in inps('prod', sc, 'transition')], [y['inp'] for y in inps('prod', sc, 'deferred')])
    for sc in ('cpu', 'dom', 'domcap'))
for k, v, txt in (('A1', a1, 'cpu : transition et deferred sous le tiers d\'urgent, plages disjointes, 0 LoAF en transition'),
                  ('A2', a2, 'dom : transition ≥ moitié d\'urgent ; attente ≥ 16 ms dans la majorité des passages en transition, aucun en urgent'),
                  ('A3', a3, 'domcap : urgent sous 200 ms'),
                  ('A4', a4, 'cpu : lignes rendues > commitées en transition et deferred, égales en urgent'),
                  ('A5', a5, 'profilage cpu : Profiler / script en transition sous la moitié de celui d\'urgent'),
                  ('A6', a6, 'traces : Interrupted Render en cpu/transition ; Remaining Effects dans un input en dom/transition'),
                  ('A7', a7, 'INP du profilage hors des plages de la production pour au moins un cas'),
                  ('A8', a8, 'chargement : 2 tâches longues pour react, 1 pour flushsync (attribution dans le tableau)'),
                  ('A9', a9, 'deferred dans les plages de transition, trois scénarios')):
    print(f"- {k} {'conforme' if v else 'NON conforme'} : {txt}")
print()
print(f'Code de sortie de la synthèse : {code}')
sys.exit(code)
