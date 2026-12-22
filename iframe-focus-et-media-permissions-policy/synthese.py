"""Compare chaque cas à son attendu et écrit RESULTATS.md. Sortie 1 si un cas s'en écarte ou varie."""
import json, re, sys
d = json.load(open(sys.argv[1])); M = ['chrome', 'firefox', 'webkit']; ecarts = []; ralentis = []
def un(t, k, m):
    v = [{a: b for a, b in x.items()} for x in d[t][k][m]]
    v = [json.loads(re.sub(r'localhost:\d+', 'localhost', json.dumps(x))) for x in v]
    # Lecture qui continue : `script_tourne` (compteur lu à 700 ms d'écart) ne sert à aucun verdict, relevé à part.
    if t == 'media' and all(x.get('lit_une_fois_cache') for x in v):
        lents = sum(not x.pop('script_tourne') for x in v)
        if lents: ralentis.append(f"{k}, {m} : {lents} passage(s) sur {len(v)}")
    if len(v) != d['passages'] or any(x != v[0] for x in v): ecarts.append(f'{t} / {k} / {m} : VARIABLE {v}')
    if 'echec' in v[0]: ecarts.append(f'{t} / {k} / {m} : {v[0]}')
    return v[0]
# Où part « def » : attendu sous Chrome ; ailleurs les règles sont ignorées, donc « widget ».
BLOQUE = {"allow 'none'", 'en-tête (self), autre site', "allow 'none', même origine", "window.focus(), allow 'none'", "showModal(), allow 'none'", 'bouton de la page, sans iframe.focus()'}
RELEVE = {('tabulation vers le widget', 'webkit'), ('window.focus(), sans règle', 'webkit'), ("window.focus(), allow 'none'", 'webkit')}
def focus(k, m):
    v = un('focus', k, m)
    r = 'champ du widget' if v.get('widget') else 'champ de la page' if v.get('page') == 'abcdef' else 'cadre du widget, aucun champ' if v.get('focus_dans_le_widget') else 'aucun champ'
    if (k, m) not in RELEVE and (r in ('champ de la page', 'aucun champ')) != (m == 'chrome' and k in BLOQUE): ecarts.append(f'focus / {k} / {m} : {r}')
    if 'showModal' in k:
        r += ', boîte ouverte' if v['boite_ouverte'] else ', boîte fermée'
        if not v['boite_ouverte']: ecarts.append(f'{k} / {m} : boîte fermée')
    if 'console_nomme_le_widget' in v:
        r += ", console : adresse du widget" if v['console_nomme_le_widget'] else ', console muette'
        if not v['console_nomme_le_widget']: ecarts.append(f'{k} / {m} : console muette')
    return r
PAUSE = {"display: none sur l'iframe", 'display: none sur le conteneur', 'visibility: hidden', 'panneau glissé hors écran, visibility: hidden sur le conteneur', 'largeur 0', 'hauteur 0', 'dialog fermé', 'Web Audio', 'en-tête (self), autre site'}
LIBRE = {'content-visibility: hidden', 'details fermé', 'vidéo sans son'}
def media(k, m):
    v = un('media', k, m); joue = v['lit_une_fois_cache']
    if k not in LIBRE and joue == (m == 'chrome' and k in PAUSE): ecarts.append(f'media / {k} / {m} : {v}')
    if not (v['lit_au_depart'] and v['lit_apres_clic']): ecarts.append(f'media / {k} / {m} : témoin de lecture {v}')
    if joue: return 'continue'
    if not v['script_tourne'] or v['lit_apres_play_cache']: ecarts.append(f'media / {k} / {m} : {v}')
    suite = 'reprend seul une fois réaffiché' if v['lit_une_fois_remontre'] else 'reste en pause une fois réaffiché, repart au clic'
    if v['lit_une_fois_remontre'] != ('Web Audio' in k): ecarts.append(f'media / {k} / {m} : reprise {v}')
    etat = f"contexte `{v['etat_cache']}`" if 'etat_cache' in v else f"`play()` : `{v['play_cache']}`"
    return f'arrêté ; {etat} ; {suite} ; script actif'
L = ["# Résultats : focus et son d'une iframe tierce", '', f"Série : `{sys.argv[1].split('/')[-1]}` ({d['date'][:10]}), {d['passages']} passages par cas, verdicts identiques d'un passage à l'autre. Chrome {d['versions']['chrome']}, Firefox {d['versions']['firefox']}, WebKit {d['versions']['webkit']} (Firefox et WebKit de Playwright 1.65.0).", '',
     '## Où arrive le texte tapé après la tentative du widget', '', '| Cas | Chrome | Firefox | WebKit |', '|---|---|---|---|']
L += [f"| {k} | " + ' | '.join(focus(k, m) for m in M) + ' |' for k in d['focus']]
L += ['', "## Lecture une fois l'iframe cachée", '', '| Cas | Chrome | Firefox | WebKit |', '|---|---|---|---|']
L += [f"| {k} | " + ' | '.join(media(k, m) for m in M) + ' |' for k in d['media']]
L += ['', '## Extrait de contrôle (Chrome)', '', '| Cas | Rendu |', '|---|---|']
for k in d['controle']:
    v = un('controle', k, 'chrome')['rendu']; L.append(f'| {k} | `{v}` |')
    if v.count('bloqué') != (0 if k == 'sans règle' else 2): ecarts.append(f'controle / {k} : {v}')
L += ['', '## Messages de console', '']
L += [f'- {m} : {t.strip()}' for m in d['console'] for t in sorted(d['console'][m])] 
if ralentis: L += ['', '## Compteur du widget immobile pendant 700 ms, lecture en cours', ''] + [f'- {x}' for x in ralentis]
if len(ecarts) > 0: L[2] = 'SÉRIE NON CONFORME. ' + L[2]
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(ecarts) or f"conforme : {len(d['focus'])} cas de focus, {len(d['media'])} cas de son, {len(d['controle'])} contrôles"); sys.exit(bool(ecarts))
