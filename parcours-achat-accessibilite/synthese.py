#!/usr/bin/env python3
"""Imprime RESULTATS.md à partir d'un relevé brut : python3 synthese.py brut/<série>.json"""
import json, os, sys
d = json.load(open(sys.argv[1])); S = d['sites']; q = lambda x: ' '.join(str(x).split()).replace('|', '\\|')
L = ["# Résultats : parcours d'achat au clavier, thèmes d'origine", '', f"Série : `{os.path.basename(sys.argv[1])}`, {d['date']} UTC, Chrome {d['chrome']}, axe-core 4.14.1, 1280 × 900, mouvement réduit."]
for n, s in S.items():
    L += ['', f"## {n}", '', f"- Version relevée : {q(s.get('version', 'inconnue'))}."]
    if s.get('erreur'): L.append(f"- **Relevé incomplet** : {q(s['erreur'])}")
    if s.get('tab'): L.append('- Trois premiers Tab de la fiche produit : ' + ' → '.join(f'`{q(x)}`' for x in s['tab']) + '.')
    if s.get('annonce_variante'): L.append('- Variante choisie, régions modifiées : ' + ' ; '.join(f'`{q(x)}`' for x in s['annonce_variante']) + '.')
    for k, nom in (('ajout', 'Ajout depuis la fiche produit'), ('ajout_liste', 'Ajout depuis la liste')):
        a = s.get(k, {}).get('apres')
        if not a: continue
        L += ['', f'### {nom}, par la touche Entrée', '', '| Relevé | Valeur |', '|---|---|', f"| Élément actif ensuite | `{q(a['actif'])}` |", f"| Page | `{a['url']}` |",
              '| Dialogues visibles | ' + ('<br>'.join(f'`{q(x)}`' for x in a['dialogues']) or 'aucun') + ' |', '| Texte écrit dans une région annoncée | ' + ('<br>'.join(f'`{q(x)}`' for x in a['annonces']) or 'aucun') + ' |',
              '| Quatre Tab suivants | ' + '<br>'.join(f'`{q(x)}`' for x in a['tab']) + ' |', f"| Après Échap | `{q(a['echap']['actif'])}`, dialogues : {len(a['echap']['dialogues'])} |"]
    pages = [k for k in ('accueil', 'produit', 'liste', 'panier', 'commande') if k in s]
    if pages:
        L += ['', '### Règles axe-core en erreur', '', '| Page | Règle | Éléments | Exemple |', '|---|---|---|---|']
        for k in pages:
            for v in s[k] or [{'regle': 'aucune', 'nb': 0, 'exemple': ''}]: L.append(f"| {k} | {v['regle']} | {v['nb']} | {'`' + q(v['exemple']).replace('`', '') + '`' if v['exemple'] else ''} |")
T = 'brut/sans-mouvement-reduit-2026-12-22.json'
if os.path.exists(T):
    n = lambda s, k: sum(v['nb'] for v in s[k] if v['regle'] == 'color-contrast')
    avant = json.load(open(T))['sites']['shopify-dawn']; ap = S['shopify-dawn']
    L += ['', '## Contrastes de Dawn, selon les animations', '', '| Page | Sans mouvement réduit | Avec mouvement réduit |', '|---|---|---|'] + [f"| {k} | {n(avant, k)} | {n(ap, k)} |" for k in ('produit', 'liste', 'panier')]
open('RESULTATS.md', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
