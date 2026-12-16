#!/usr/bin/env python3
"""Synthèse du banc dictionnaire-compression-html : imprime chaque nombre cité dans RESULTATS.md.

Lit brut/corpus.tsv, brut/tailles.tsv, le dernier brut/durees-*.tsv et le dernier brut/navigateur-*.json.
Sortie 1 si un contrôle du protocole échoue (le RESULTATS.md est écrit quand même, avec la ligne d'échec).
"""
import csv, glob, json, os, statistics, sys

ICI = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(ICI, 'brut')
lire = lambda f: list(csv.DictReader(open(os.path.join(B, f), encoding='utf-8'), delimiter='\t'))
med = statistics.median
pc = lambda x: f"{x * 100:.1f} %".replace('.', ',')
nb = lambda x: f"{x:,.0f}".replace(',', ' ')
L, echecs = [], []

corpus = lire('corpus.tsv')
tailles = lire('tailles.tsv')
sites = sorted({r['site'] for r in corpus})
L.append('# Résultats : dictionnaire de compression pour le HTML d\'un site WordPress\n')
L.append('Produit par `synthese.py` ; protocole et attendus dans `PROTOCOLE.md`.\n')
ver = dict(l.split(' ', 1) for l in open(os.path.join(B, 'versions.txt'), encoding='utf-8').read().split('\n') if l)
L.append(f"Compression : zlib de Node {ver['node']} (Brotli {ver['brotli']}, Zstandard {ver['zstd']}).\n")
L.append('## Corpus\n')
L.append('| Site | Pages de test | Taille médiane brute | Captures de l\'accueil (date réelle) |')
L.append('|---|---|---|---|')
for s in sites:
    t = [int(r['taille']) for r in corpus if r['site'] == s and r['role'] == 'test']
    caps = ', '.join(f"{r['role']} : {r['url_finale'].split('/web/')[1][:8]}" for r in corpus if r['site'] == s and r['role'].startswith('accueil-'))
    L.append(f"| {s} | {len(t)} | {nb(med(t))} octets | {caps} |")
L.append('')

# ---- tailles ----
idx = {}
for r in tailles:
    idx[(r['site'], r['page'], r['variante'], r['dictionnaire'])] = int(r['octets'])
pages = {s: sorted({r['page'] for r in tailles if r['site'] == s}) for s in sites}
attendu = sum(len(p) for p in pages.values()) * (3 + 3 * 7)
L.append(f"Complétude : {len(tailles)} mesures sur {attendu} attendues ; aller-retour contrôlé par compresser.mjs.\n")
if len(tailles) != attendu:
    echecs.append('complétude des tailles')

DICTS = ['article', 'commun', 'accueil', 'accueil-1m', 'accueil-6m', 'aleatoire', 'soi-meme']
L.append('## Questions 1 à 3 : octets transférés, rapportés à Brotli 5 sans dictionnaire\n')
L.append('Médiane, sur les pages de test, du rapport (taille compressée) / (Brotli 5 sans dictionnaire) ; `dcb` et `dcz` comptent leur en-tête de 36 et 40 octets.\n')
for s in sites:
    taille_dict = {r['dictionnaire']: int(r['taille_dict']) for r in tailles if r['site'] == s and r['dictionnaire'] != '-' and r['dictionnaire'] != 'soi-meme'}
    ref = {p: idx[(s, p, 'br5', '-')] for p in pages[s]}
    L.append(f"### {s}\n")
    L.append(f"Brotli 5 sans dictionnaire : médiane {nb(med(ref.values()))} octets par page ; Brotli 11 sans : {pc(med(idx[(s, p, 'br11', '-')] / ref[p] for p in pages[s]))} ; Zstandard 3 sans : {pc(med(idx[(s, p, 'zstd3', '-')] / ref[p] for p in pages[s]))}.\n")
    L.append('| Dictionnaire | Taille | dcb Brotli 5 | dcb Brotli 3 | dcz Zstandard 3 | Octets gagnés par page (dcb 5, médiane) |')
    L.append('|---|---|---|---|---|---|')
    for d in DICTS:
        r5 = [idx[(s, p, 'dcb5', d)] / ref[p] for p in pages[s]]
        r3 = [idx[(s, p, 'dcb3', d)] / ref[p] for p in pages[s]]
        rz = [idx[(s, p, 'dcz3', d)] / ref[p] for p in pages[s]]
        gain = med(ref[p] - idx[(s, p, 'dcb5', d)] for p in pages[s])
        L.append(f"| `{d}` | {nb(taille_dict[d]) + ' octets' if d in taille_dict else 'la page'} | {pc(med(r5))} | {pc(med(r3))} | {pc(med(rz))} | {nb(gain)} |")
        if d == 'aleatoire' and not (0.99 <= med(r5) <= 1.01 + 36 / med(ref.values())):
            echecs.append(f'témoin négatif {s} : {pc(med(r5))}')
        if d == 'soi-meme' and not med(r5) < 0.02:
            echecs.append(f'témoin positif {s} : {pc(med(r5))}')
    # plage du dictionnaire commun, page par page
    rc = sorted(idx[(s, p, 'dcb5', 'commun')] / ref[p] for p in pages[s])
    L.append(f"\n`commun`, dcb Brotli 5 : de {pc(rc[0])} à {pc(rc[-1])} selon la page.\n")

# ---- qualités ----
if os.path.exists(os.path.join(B, 'qualites.tsv')):
    qu = lire('qualites.tsv')
    L.append('### Effet du dictionnaire `commun` selon la qualité Brotli et le niveau Zstandard\n')
    L.append('Médiane, sur les pages de test, du rapport (avec dictionnaire, en-tête compris) / (sans dictionnaire, même niveau).\n')
    niv = [('brotli', str(q)) for q in range(12)] + [('zstd', str(l)) for l in (1, 3, 6, 9, 19)]
    L.append('| Site | ' + ' | '.join(f"{a[0].upper()}{n}" for a, n in niv) + ' |')
    L.append('|---|' + '---|' * len(niv))
    for s_ in sites:
        cell = []
        for a, n in niv:
            r = [int(x['avec']) / int(x['sans']) for x in qu if x['site'] == s_ and x['algo'] == a and x['niveau'] == n]
            cell.append(pc(med(r)))
        L.append(f"| {s_} | " + ' | '.join(cell) + ' |')
    L.append('')
    sans_effet = [q for q in range(12) if all(med([int(x['avec']) / int(x['sans']) for x in qu if x['site'] == s_ and x['algo'] == 'brotli' and x['niveau'] == str(q)]) >= 0.99 for s_ in sites)]
    L.append(f"Qualités Brotli sans gain du dictionnaire (rapport médian ≥ 99 % sur les deux sites) : {', '.join(map(str, sans_effet))}.\n")

# ---- durées ----
fd = sorted(glob.glob(os.path.join(B, 'durees-*.tsv')))
L.append('## Question 4 : temps de compression, rapport avec / sans dictionnaire au même niveau\n')
if fd:
    du = list(csv.DictReader(open(fd[-1], encoding='utf-8'), delimiter='\t'))
    L.append(f"Fichier : `brut/{os.path.basename(fd[-1])}` ; médiane de 15 compressions par page, puis médiane des rapports par page.\n")
    t = {(r['site'], r['page'], r['mesure'], r['dictionnaire']): int(r['mediane_ns']) for r in du}
    L.append('| Site | Témoin br5 / br5 | dcb 5 / br 5 (`article`) | dcb 5 / br 5 (`commun`) | dcb 3 (`commun`) / br 5 | dcz 3 / zstd 3 (`commun`) |')
    L.append('|---|---|---|---|---|---|')
    for s in sites:
        ps = sorted({k[1] for k in t if k[0] == s})
        q = lambda a, b: med(t[(s, p) + a] / t[(s, p) + b] for p in ps)
        tem = q(('br5-bis', '-'), ('br5', '-'))
        if not 0.95 <= tem <= 1.05:
            echecs.append(f'témoin de durée {s} : {tem:.2f}')
        f2 = lambda x: f"{x:.2f}".replace('.', ',')
        L.append(f"| {s} | {f2(tem)} | {f2(q(('dcb5', 'article'), ('br5', '-')))} | {f2(q(('dcb5', 'commun'), ('br5', '-')))} | {f2(q(('dcb3', 'commun'), ('br5', '-')))} | {f2(q(('dcz3', 'commun'), ('zstd3', '-')))} |")
    L.append('')
else:
    L.append('Aucune série de durées.\n')
    echecs.append('durées absentes')

# ---- navigateur ----
fn = sorted(glob.glob(os.path.join(B, 'navigateur-*.json')))
L.append('## Question 5 : chaîne complète dans Chrome\n')
if fn:
    nv = json.load(open(fn[-1], encoding='utf-8'))
    L.append(f"Fichier : `brut/{os.path.basename(fn[-1])}` ; dictionnaire `commun` de wporg, {nb(nv['dict']['taille'])} octets ({nb(nv['dict']['grand'])} pour `grand-dict`).\n")
    L.append('| Cas | Version | Dictionnaire demandé | Requête du dictionnaire / fin de `load` de A (ms) | B : `Available-Dictionary` | B envoyée | `contentEncoding` | `encodedBodySize` | `decodedBodySize` | Titre de B | Échec du document |')
    L.append('|---|---|---|---|---|---|---|---|---|---|---|')
    par = {}
    for c in nv['cas']:
        par[c['cas']] = c
        rb = c.get('requeteB') or {}
        env = rb.get('envoi') or {}
        nb_ = c.get('navB') or {}
        doc = [e['erreur'] for e in c.get('echecsB', []) if e['type'] == 'Document']
        chrono = f"{c['dictDebut']} / {c['loadA']}" if c.get('dictDebut') is not None else 'non mesuré'
        L.append(f"| `{c['cas']}` | {c.get('version', '?').split('/')[-1]} | {'oui' if c.get('dictDemande') else 'non'} | {chrono} | {'oui' if rb.get('ad') else 'non'} | {env.get('encodage', '-')}, {env.get('octets', '-')} o | {nb_.get('contentEncoding', '-') or '(vide)'} | {nb_.get('encodedBodySize', '-')} | {nb_.get('decodedBodySize', '-')} | {'B' if c.get('titreB') == c.get('titreAttenduB') else 'autre'} | {', '.join(doc) or '-'} |")
    L.append('')
    sig = {}
    for c in nv['cas']:
        nb_ = c.get('navB') or {}
        doc = ','.join(e['erreur'] for e in c.get('echecsB', []) if e['type'] == 'Document')
        sig.setdefault(c['cas'], set()).add((nb_.get('contentEncoding'), c.get('dictApresLoadA'), doc, c.get('titreB') == c.get('titreAttenduB')))
    stables = [k for k, v in sig.items() if len(v) == 1]
    L.append(f"Passages : {nv.get('passages', 1)} ; cas au verdict identique d'un passage à l'autre (encodage, requête du dictionnaire avant ou après `load`, échec, titre) : {len(stables)} sur {len(sig)}.\n")
    if len(stables) != len(sig):
        echecs.append('verdicts navigateur variables')
    if par.get('temoin-br', {}).get('navB', {}).get('contentEncoding') != 'br' or par.get('dcb', {}).get('navB', {}).get('contentEncoding') != 'dcb':
        echecs.append('témoins navigateur')
else:
    L.append('Aucune série navigateur.\n')
    echecs.append('navigateur absent')

L.append('## Contrôles\n')
L.append('Tous les contrôles du protocole passent.' if not echecs else 'CONTRÔLES EN ÉCHEC : ' + ' ; '.join(echecs))
open(os.path.join(ICI, 'RESULTATS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L))
sys.exit(1 if echecs else 0)
