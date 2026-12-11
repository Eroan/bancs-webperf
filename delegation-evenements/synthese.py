#!/usr/bin/env python3
"""Synthèse du banc delegation-evenements : imprime RESULTATS.md depuis une série brute (attendus du PROTOCOLE.md)."""
import json, sys, glob, os

src = sys.argv[1] if len(sys.argv) > 1 else sorted(glob.glob('brut/serie-*.json'))[-1]
out = sys.argv[2] if len(sys.argv) > 2 else 'RESULTATS.md'
d = json.load(open(src))
M = d['mesures']
MOTEURS = list(d['moteurs'])

def evts(m, t=None):
    return [x for x in (m['journal'] or []) if isinstance(x, dict) and (t is None or x.get('type') == t)]
def noms(m):
    return [x for x in (m['journal'] or []) if isinstance(x, str) and not x.startswith('temoin-')]
def un(m, t):
    e = evts(m, t)
    return e[0] if len(e) == 1 else None

# Attendus écrits avant la série (PROTOCOLE.md) ; chaque fonction rend (conforme, constat)
ORDRE = 'window-c document-c html-c body-c parent-c cible-c cible-b parent-b body-b html-b document-b window-b'.split()
ATTENDUS = {
    'ordre-phases': ('ordre capture, cible (capture puis remontée), remontée', lambda m: (noms(m) == ORDRE, ' '.join(noms(m)))),
    'ordre-inscription': ('`H A B`', lambda m: (noms(m) == ['H', 'A', 'B'], ' '.join(noms(m)))),
    'stop-html': ('capture de `document` seule appelée hors `html`', lambda m: (noms(m) == ['document-c', 'html-b'], ' '.join(noms(m)))),
    'stop-immediat': ('`html-1` seul', lambda m: (noms(m) == ['html-1'], ' '.join(noms(m)))),
    'stop-simple-meme-noeud': ('`html-1 html-2`, pas `document`', lambda m: (noms(m) == ['html-1', 'html-2'], ' '.join(noms(m)))),
    'ajout-pendant-envoi': ('`document-c ajoute-cible ajoute-document-b`', lambda m: (noms(m) == ['document-c', 'ajoute-cible', 'ajoute-document-b'], ' '.join(noms(m)))),
    'annule-par-ancetre': ('`defaultPrevented` vrai sur `html`, pas de navigation',
                           lambda m: (noms(m) == ['parent-annule', 'html-defaultPrevented-true'] and m['url'].startswith('/page.html'), f"{' '.join(noms(m))} url={m['url']}")),
    'temoin-navigation': ('navigation vers `/autre`', lambda m: (m['url'] == '/autre', f"url={m['url']}")),
    'clic-milieu': ('`auxclick` 1 (bouton 1), `click` 0', lambda m: (len(evts(m, 'click')) == 0 and un(m, 'auxclick') is not None and un(m, 'auxclick')['button'] == 1,
                                                              f"click={len(evts(m, 'click'))} auxclick={len(evts(m, 'auxclick'))}")),
    'clic-ctrl-meta': ('`click` 1, `ctrlKey` ou `metaKey`, bouton 0', lambda m: (un(m, 'click') is not None and (un(m, 'click')['ctrl'] or un(m, 'click')['meta']) and un(m, 'click')['button'] == 0,
                                                                            json.dumps(evts(m), ensure_ascii=False))),
    'clic-maj': ('`click` 1, `shiftKey`', lambda m: (un(m, 'click') is not None and un(m, 'click')['shift'], json.dumps(evts(m), ensure_ascii=False))),
    'entree-lien': ('`click` 1, bouton 0, `detail` 0, `isTrusted`', lambda m: (un(m, 'click') is not None and un(m, 'click')['button'] == 0 and un(m, 'click')['detail'] == 0 and un(m, 'click')['trusted'],
                                                                          f"click={len(evts(m, 'click'))} detail={[e['detail'] for e in evts(m, 'click')]}")),
    'espace-lien': ('`click` 0', lambda m: (len(evts(m, 'click')) == 0, f"click={len(evts(m, 'click'))}")),
    'bouton-desactive': ('`click` 0', lambda m: (len(evts(m, 'click')) == 0, f"click={len(evts(m, 'click'))}")),
    'span-bouton-desactive': (None, lambda m: (None, f"click={len(evts(m, 'click'))} {json.dumps(evts(m), ensure_ascii=False)}")),
    'focus-ne-remonte-pas': ('aucun `focus` du champ en remontée, `focusin` et `focus` en capture du champ',
                             lambda m: ('focus-b:champ' not in noms(m) and 'focusin-b:champ' in noms(m) and 'focus-c' in noms(m), ' '.join(noms(m)))),
    'erreur-image': ('`error` en capture seulement', lambda m: (noms(m) == ['error-c'], ' '.join(noms(m)))),
    'shadow-ouvert': ('`target` hôte, `composedPath()[0]` bouton interne', lambda m: ((m['journal'] or [None])[-1] == {'target': 'hote-ouvert', 'chemin0': 'interne'}, json.dumps([x for x in m['journal'] or [] if isinstance(x, dict)]))),
    'shadow-ferme': ('`target` et `composedPath()[0]` hôte', lambda m: ((m['journal'] or [None])[-1] == {'target': 'hote-ferme', 'chemin0': 'hote-ferme'}, json.dumps([x for x in m['journal'] or [] if isinstance(x, dict)]))),
    'lien-svg': ('lien trouvé, `href` objet, `new URL` lève, attribut `/svg`',
                 lambda m: (bool(evts(m)) and evts(m)[0].get('trouve') == 'lien-svg' and evts(m)[0].get('typeHref') == 'object' and evts(m)[0].get('url', '').startswith('lève') and evts(m)[0].get('attr') == '/svg',
                            json.dumps(evts(m), ensure_ascii=False))),
    'lien-ajoute': ('écouteur délégué appelé pour le lien inséré', lambda m: ('delegue-lien-tardif' in noms(m), ' '.join(noms(m)))),
}
TEMOIN_POINT = {'ordre-phases': 'cible', 'ordre-inscription': 'cible', 'stop-html': 'cible', 'stop-immediat': 'cible', 'stop-simple-meme-noeud': 'cible',
                'ajout-pendant-envoi': 'cible', 'annule-par-ancetre': 'lien', 'temoin-navigation': 'lien', 'clic-milieu': 'lien', 'clic-ctrl-meta': 'lien',
                'clic-maj': 'lien', 'entree-lien': 'lien', 'espace-lien': 'lien', 'bouton-desactive': 'off', 'span-bouton-desactive': 'off-span',
                'focus-ne-remonte-pas': 'champ', 'shadow-ouvert': 'hote-ouvert', 'shadow-ferme': 'hote-ferme', 'lien-svg': 'rect', 'lien-ajoute': 'lien-tardif'}

# Témoins du banc
temoins = []
CONSTATS = []
def temoin(nom, ok): temoins.append((nom, ok))
temoin('aucune erreur de page ni du banc', all(not m['erreurs'] for m in M))
temoin('chaque entrée souris ou clavier visait l\'élément attendu (élément sous le point, ou focus)',
       all(m['temoin'] == TEMOIN_POINT[m['cas']] for m in M if m['cas'] in TEMOIN_POINT))
temoin('témoin d\'entrée reçu dans chaque cas à entrée (pointerdown, mousedown ou keydown en capture sur window)',
       all(any(x in ('temoin-pointerdown', 'temoin-mousedown', 'temoin-keydown') for x in (m['journal'] or [])) for m in M if m['cas'] in TEMOIN_POINT and m['journal'] is not None))
# Constat annexe : mousedown reçu par window sur un contrôle désactivé ?
for mo in MOTEURS:
    for cas in ('bouton-desactive', 'span-bouton-desactive'):
        ms = [m for m in M if m['cas'] == cas and m['moteur'] == mo]
        pd = sum(1 for m in ms if 'temoin-pointerdown' in (m['journal'] or []))
        md = sum(1 for m in ms if 'temoin-mousedown' in (m['journal'] or []))
        CONSTATS.append(f"- {mo} `{cas}` : pointerdown reçu {pd}/{len(ms)}, mousedown reçu {md}/{len(ms)}")
temoin('image absente en échec de chargement (complete, naturalWidth 0)', all(m['temoin'] == 'complete=true naturalWidth=0' for m in M if m['cas'] == 'erreur-image'))
temoin('témoin positif de navigation : `temoin-navigation` navigue dans chaque passage', all(m['url'] == '/autre' for m in M if m['cas'] == 'temoin-navigation'))
# Constat annexe : journal du cas focus par moteur (focus du document lui-même, à la cible)
for mo in MOTEURS:
    ms = [m for m in M if m['cas'] == 'focus-ne-remonte-pas' and m['moteur'] == mo]
    vus = {}
    for m in ms:
        k = ' '.join(noms(m)); vus[k] = vus.get(k, 0) + 1
    CONSTATS.append(f"- {mo} `focus-ne-remonte-pas`, journal : " + ' ; '.join(f"`{k}` {v}/{len(ms)}" for k, v in vus.items()))
n_attendu = len(ATTENDUS) * len(MOTEURS) * d['passages']
temoin(f'série complète : {n_attendu} mesures attendues', len(M) == n_attendu)

L = ['# Résultats : délégation d\'événements, ordre de propagation, annulation et entrées réelles\n']
L.append(f"Série `{os.path.basename(src)}` du {d['date'][:10]} : {d['passages']} passages par cas et par moteur, Playwright {d['playwright']}, "
         + ', '.join(f"{k} {v}" for k, v in d['moteurs'].items()) + '. Attendus : PROTOCOLE.md (écrits avant la série).\n')
L.append('## Témoins\n')
for nom, ok in temoins:
    L.append(f"- {'OK' if ok else 'ÉCHEC'} : {nom}")
L.append('')
L.append('## Conformité aux attendus (conformes / passages)\n')
L.append('| Cas | Attendu | ' + ' | '.join(MOTEURS) + ' |')
L.append('|---|---|' + '---|' * len(MOTEURS))
ecarts = []
for cas, (attendu, f) in ATTENDUS.items():
    cellules = []
    for mo in MOTEURS:
        ms = [m for m in M if m['cas'] == cas and m['moteur'] == mo]
        res = [f(m) for m in ms]
        if attendu is None:
            constats = sorted(set(r[1] for r in res))
            cellules.append('constaté : ' + ' ; '.join(constats))
        else:
            ok = sum(1 for r in res if r[0])
            cellules.append(f"{ok}/{len(ms)}")
            for m, r in zip(ms, res):
                if not r[0]:
                    ecarts.append(f"- {mo} p{m['passage']} `{cas}` : {r[1]}")
    L.append(f"| `{cas}` | {attendu or '(sans attendu)'} | " + ' | '.join(cellules) + ' |')
L.append('')
L.append('## Constats annexes (sans attendu)\n')
L.extend(CONSTATS)
L.append('')
L.append('## Écarts à l\'attendu, passage par passage\n')
L.extend(ecarts or ['Aucun.'])
L.append('')
open(out, 'w', encoding='utf-8').write('\n'.join(L))
print('\n'.join(L))
sys.exit(0 if all(ok for _, ok in temoins) else 1)
