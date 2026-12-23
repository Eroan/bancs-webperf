#!/usr/bin/env python3
"""Synthèse du banc jquery-ready-differe : imprime RESULTATS.md depuis une série brute."""
import json, sys, glob, os

src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob('brut/serie-*.json'))[-1]
out = sys.argv[2] if len(sys.argv) > 2 else 'RESULTATS.md'
d = json.load(open(src))
M = d['mesures']

def instants(m):
    t = {}
    for e in m['log']:
        t.setdefault(e[0], []).append(e[1])
    return t

def verdict(m):
    t = instants(m)
    r, a, dcl = t.get('ready', [None])[0], t.get('avance', [None])[0], t.get('dcl', [None])[0]
    if r is None or a is None:
        return 'INCOMPLET'
    if r < a:
        return 'ready AVANT avance.js'
    return 'ready après avance.js' + (' et DCL' if dcl is not None and r >= dcl else ', avant DCL')

ATTENDU = {
    'defer-lent': 'ready AVANT avance.js',
    'defer-lent-correctif': 'ready après avance.js et DCL',
    'synchrone-lent': 'ready après avance.js',
    'synchrone-lent-correctif': 'ready après avance.js',
}

temoins = []
lents = [m for m in M if 'lent' in m['variante']]
temoins.append((f"avance.js servi {d['retard_ms']} ms ou plus après sa demande dans chaque chargement lent",
                all(m['avance_servi_ms'] is not None and m['avance_servi_ms'] >= d['retard_ms'] for m in lents)))
temoins.append(('une seule exécution de ready, aucune erreur de page, dans chaque chargement',
                all(len(instants(m).get('ready', [])) == 1 and not m['erreurs'] for m in M)))

L = ['# Résultats : jQuery ' + d['jquery'].split('.')[0] + ' en `defer`, `ready` avant les scripts différés qui le suivent\n',
     f"Série `{os.path.basename(src)}` du {d['date'][:10]} : {d['passages']} passages, avance.js retardé de {d['retard_ms']} ms, "
     f"jQuery {d['jquery']}, Playwright {d['playwright']}, navigateurs sans fenêtre. Moteurs : "
     + ', '.join(f'{k} {v}' for k, v in d['moteurs'].items()) + '.\n',
     'Fichier produit par `synthese.py` ; chaque nombre cité ailleurs vient de ce fichier.\n', '## Témoins\n']
for nom, ok in temoins:
    L.append(f"- {'OK' if ok else 'ÉCHEC'} : {nom}")
L += ['', '## Verdicts par variante et par moteur\n',
      '« DCL » : `DOMContentLoaded`. Compte des chargements par verdict sur la série ; attendu écrit avant la série (PROTOCOLE.md).\n',
      '| Variante | Moteur | Verdicts | Attendu | Conforme |', '|---|---|---|---|---|']
for v in dict.fromkeys(m['variante'] for m in M):
    for mo in d['moteurs']:
        sel = [m for m in M if m['variante'] == v and m['moteur'] == mo]
        comptes = {}
        for m in sel:
            comptes[verdict(m)] = comptes.get(verdict(m), 0) + 1
        att = ATTENDU.get(v)
        conf = '-' if att is None else ('oui' if all(verdict(m).startswith(att) for m in sel) else 'NON')
        L.append(f"| `{v}` | {mo} | " + ' ; '.join(f'{k} : {n}/{len(sel)}' for k, n in comptes.items()) + f" | {att or 'sans attendu'} | {conf} |")
L.append('')
open(out, 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
