"""Synthèse du banc ICP : verdict par cas contre l'attendu écrit dans PROTOCOLE.md, RESULTATS.md. Sortie 1 sur témoin ou attendu en échec."""
import json, sys, statistics, pathlib, math

def js_round(x):
    """Math.round de JavaScript (demi vers le haut) ; round() de Python arrondit au pair."""
    return math.floor(x + 0.5)

nom = sys.argv[1] if len(sys.argv) > 1 else 'serie-p10'
d = json.load(open(pathlib.Path(__file__).with_name('brut') / f'{nom}.json', encoding='utf-8'))
echecs, lignes = [], []

def entrees(m):
    j = m['j']
    clic = [e for e in j['ev'] if e['name'] == 'click' and e['cible'] == 'BUTTON#bouton']
    if not clic:
        return None, [], j
    iid = clic[0]['interactionId']
    return clic[0], [e for e in j['icp'] if e['interactionId'] == iid], j

def instant(e):
    return e['presentationTime'] if e.get('presentationTime') else e['paintTime']

# Attendu par cas : fonction (mesure, clic, icp, journal) -> (conforme, résumé du passage)
def a_synchrone(m, c, icp, j):
    ok = len(icp) >= 1 and abs(icp[0]['startTime'] - c['startTime']) <= 1 and all(abs(e['duration'] - (instant(e) - e['startTime'])) <= 0.1 for e in icp) \
        and all(e['name'] == '' for e in icp) and not j['sn']
    return ok, f"{len(icp)} entrée(s), écart startTime {icp[0]['startTime'] - c['startTime']:.2f} ms" if icp else '0 entrée'
def a_charger_plus(m, c, icp, j):
    der = icp[-1] if icp else None
    ok = len(icp) >= 2 and der['lcp']['el'] == 'IMG#image' and der['duration'] >= 600 and not j['sn'] \
        and m['affichages'] != 'ABSENT' and len(m['affichages']) == 1 and m['affichages'][0][1] == js_round(der['duration'])
    return ok, f"{len(icp)} entrées, dernière {der['lcp']['el'] if der else '-'} à {der['duration']:.0f} ms, extrait {m['affichages']}" if der else f"0 entrée, extrait {m['affichages']}"
def a_minuterie(m, c, icp, j):
    peint = m['grand'] is not None and m['grand']['hauteur'] > 0
    ok = len(icp) == 0 and peint and m['affichages'] == []
    return ok, f"{len(icp)} entrée(s), paragraphe peint : {peint}, extrait {m['affichages']}"
def a_couleur(m, c, icp, j):
    return len(icp) == 0, f"{len(icp)} entrée(s)"
def a_decroissante(m, c, icp, j):
    ok = len(icp) == 1 and icp[0]['lcp']['el'] == 'P#grand'
    return ok, f"{len(icp)} entrée(s) : {[e['lcp']['el'] for e in icp]}"
def a_croissante(m, c, icp, j):
    ok = len(icp) == 2 and icp[0]['lcp']['size'] < icp[1]['lcp']['size'] and icp[1]['lcp']['el'] == 'P#grand'
    return ok, f"{len(icp)} entrée(s) : {[(e['lcp']['el'], e['lcp']['size']) for e in icp]}"
def a_une_petite(m, c, icp, j):
    ok = len(icp) == 1 and icp[0]['lcp']['el'] == 'P#petit'
    return ok, f"{len(icp)} entrée(s) : {[e['lcp']['el'] for e in icp]}"
def a_molette(m, c, icp, j):
    ok, r = a_une_petite(m, c, icp, j)
    recu = any(s['isTrusted'] and s['y'] > 0 for s in j['scroll'])
    return ok and recu, f"{r}, défilement reçu : {recu} (scrollY {m['scrollY']})"
def a_programme(m, c, icp, j):
    ok, r = a_croissante(m, c, icp, j)
    return ok and m['scrollY'] == 100, f"{r}, scrollY {m['scrollY']}"
def a_avant(m, c, icp, j):
    ok = len(icp) == 1 and icp[0]['lcp']['el'] == 'P#grand'
    return ok, f"{len(icp)} entrée(s) : {[e['lcp']['el'] for e in icp]}"
def a_classe(m, c, icp, j):
    return len(icp) == 1, f"{len(icp)} entrée(s) : {[e['lcp']['el'] for e in icp]}, paragraphe visible : {m['grand']['visible']}"
def a_hidden(m, c, icp, j):
    return len(icp) == 0 and m['grand']['visible'], f"{len(icp)} entrée(s), paragraphe visible : {m['grand']['visible']}"
def a_douce(m, c, icp, j):
    sn = j['sn']
    ok = len(icp) >= 1 and len(sn) == 1 and sn[0]['interactionId'] == icp[0]['interactionId'] and sn[0]['plusGrande'] and sn[0]['plusGrande']['interactionId'] == icp[0]['interactionId']
    return ok, f"{len(icp)} entrée(s), {len(sn)} soft-navigation, chemin {m['chemin']}, plus grande {sn[0]['plusGrande'] if sn else None}"

ATTENDUS = {
    'synchrone': a_synchrone, 'charger-plus': a_charger_plus, 'minuterie-anterieure': a_minuterie, 'couleur': a_couleur,
    'decroissante': a_decroissante, 'croissante': a_croissante, 'geste-apres-peinture': a_une_petite,
    'defilement-apres-peinture': a_molette, 'defilement-programme': a_programme, 'geste-avant-peinture': a_avant,
    'revele-classe': a_classe, 'revele-hidden': a_hidden, 'navigation-douce': a_douce,
}

sup = d['support'] or []
temoin = 'interaction-contentful-paint' in sup and 'soft-navigation' in sup
if not temoin:
    echecs.append('témoin de support')
out = [f"# Résultats : {nom}", '', f"Série du {d['date'][:10]}, Chrome {d['chrome']} sans fenêtre, Playwright {d['playwright']}, {d['passages']} passage(s) par cas.",
       f"Charge du poste (loadavg 1 min) : {d['charge']['debut'][0]:.2f} au début, {d['charge']['fin'][0]:.2f} à la fin.",
       f"Témoin de support (`supportedEntryTypes`) : {'conforme' if temoin else 'ÉCHEC'}.", '',
       '| Cas | Conformes | Passage type |', '|---|---|---|']
for cas, f in ATTENDUS.items():
    ms = [m for m in d['mesures'] if m['cas'] == cas]
    if not ms:
        continue
    bons, exemple, details = 0, '', []
    for m in ms:
        if 'echec' in m or m['erreursPage'] or m['j']['erreurs']:
            echecs.append(f"{cas} passage {m['passage']} : échec ou erreur de page"); details.append('échec'); continue
        c, icp, j = entrees(m)
        if c is None:
            echecs.append(f"{cas} passage {m['passage']} : entrée click absente"); details.append('sans click'); continue
        ok, r = f(m, c, icp, j)
        bons += ok
        details.append(r)
        if not exemple:
            exemple = r
    if bons != len(ms):
        echecs.append(f"{cas} : {bons}/{len(ms)} conformes")
        exemple = ' ; '.join(sorted(set(details)))
    out.append(f"| `{cas}` | {bons}/{len(ms)} | {exemple} |")

# Durées du cas charger-plus (relevé, sans attendu de valeur)
cp = [entrees(m)[1][-1]['duration'] for m in d['mesures'] if m['cas'] == 'charger-plus' and 'echec' not in m and entrees(m)[1]]
ext = [(entrees(m)[1][-1]['duration'], m['affichages'][0][1]) for m in d['mesures'] if m['cas'] == 'charger-plus' and 'echec' not in m and entrees(m)[1] and m['affichages'] not in ('ABSENT', [])]
if ext:
    out += ['', f"Comparateur de l'extrait corrigé après la série (PROTOCOLE.md, « Correction après la série ») : valeur de l'extrait égale à `Math.round(duration)` dans {sum(v == js_round(x) for x, v in ext)}/{len(ext)} passages ; avec `round()` de Python, premier comparateur, {sum(v == round(x) for x, v in ext)}/{len(ext)} ; durées à ,5 exact : {[x for x, v in ext if x % 1 == 0.5]}."]
if cp:
    out += ['', f"`charger-plus`, `duration` de la dernière entrée (image servie après 300 ms, JSON après 300 ms) : médiane {statistics.median(cp):.0f} ms [{min(cp):.0f}, {max(cp):.0f}], n = {len(cp)}."]
out += ['', 'Verdict : ' + ('tous les cas conformes à l\'attendu écrit avant la série.' if not echecs else 'ÉCARTS À L\'ATTENDU : ' + ' ; '.join(echecs))]
pathlib.Path(__file__).with_name('RESULTATS.md' if nom.startswith('serie') else f'RESULTATS-{nom}.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('\n'.join(out))
sys.exit(1 if echecs else 0)
