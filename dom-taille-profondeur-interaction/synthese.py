"""Médianes par nombre d'éléments, profondeur et enfants par parent. Écrit RESULTATS.md."""
import collections, json, statistics as st
L = [json.loads(l) for l in open('brut/mesures.jsonl')]
G = collections.defaultdict(list)
for r in L: G[r['serie'], r['n'], r['prof'], r['enfants']].append(r)
f = lambda x: f'{x:.1f}'.replace('.', ',')
GESTES = {'vide': 'clic sans effet', 'menu': 'classe sur `<html>`, un menu s\'ouvre en haut de page', 'ajout': 'un paragraphe ajouté en haut de page', 'carte': 'le premier élément de la plus grande grille prend du remplissage', 'theme': 'classe sur `<body>`, tout change de couleur', 'police': 'classe sur `<body>`, la taille du texte change partout'}
o = ['# Résultats : taille, profondeur et largeur du DOM face à une interaction', '', 'Fichier produit par `synthese.py`. ' + open('brut/versions.txt').read().strip() + ', processeur ralenti quatre fois.', '', f"{len(L)} pages, {'/'.join(sorted({str(len(v)) for v in G.values()}))} par case ; chaque valeur est la médiane des pages, chaque page donnant la médiane de trois gestes. « Clic » : durée Event Timing de l'événement `click` (pas de 8 ms, 0 sous 16 ms) ; « style » et « mise en page » : temps cumulés de Chrome sur le geste, en millisecondes.", '']
TIT = {'nombre': ("Nombre d'éléments (profondeur constante, grilles de 20)", 'n'), 'profondeur': ('Profondeur (3 000 éléments)', 'prof'), 'enfants': ('Enfants directs de la plus grande grille (3 000 éléments)', 'enfants')}
for serie, (titre, cle) in TIT.items():
    K = sorted((k for k in G if k[0] == serie), key=lambda k: k[{'n': 1, 'prof': 2, 'enfants': 3}[cle]])
    o += [f'## {titre}', '', '| Page relevée : éléments, profondeur, enfants de la plus grande grille | ' + ' | '.join(f'{g} : clic | style | mise en page' for g in GESTES) + ' |', '|---|' + '---|' * 12]
    for k in K:
        x = G[k][0]['forme']; c = [f"{x['total']}, {x['prof']}, {x['enfants']}"]
        for g in GESTES: c += [f"{st.median(r[g]['clic'] for r in G[k]):.0f}"] + [f(st.median(r[g][q] for r in G[k])) for q in ('style', 'layout')]
        o.append('| ' + ' | '.join(c) + ' |')
    o.append('')
o += ['## Total par geste (style et mise en page, ms)', '', '| Série | Page : éléments, profondeur, enfants | ' + ' | '.join(GESTES) + ' |', '|---|---|' + '---|' * len(GESTES)]
for serie, (titre, cle) in TIT.items():
    for k in sorted((k for k in G if k[0] == serie), key=lambda k: k[{'n': 1, 'prof': 2, 'enfants': 3}[cle]]):
        x = G[k][0]['forme']; o.append(f"| {serie} | {x['total']}, {x['prof']}, {x['enfants']} | " + ' | '.join(f(st.median(r[g]['style'] + r[g]['layout'] for r in G[k])) for g in GESTES) + ' |')
o.append('')
o += ['Gestes : ' + ' ; '.join(f'`{g}` : {t}' for g, t in GESTES.items()) + '.']
open('RESULTATS.md', 'w').write('\n'.join(o) + '\n'); print('\n'.join(o))
