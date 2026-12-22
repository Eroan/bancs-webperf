import json, pathlib, statistics as st
ici = pathlib.Path(__file__).parent
d = json.loads((ici / 'brut/boutique-reelle-2026-12-22.json').read_text(encoding='utf-8'))
L = ['# Résultats : règle d\'opacité sur la fiche produit d\'une boutique réelle', '',
     f"Relevé du {d['date']}. {d['contexte']}. Script : `boutique-reelle.js`.", '',
     '| Galerie | Passages | Image produit visible, médiane (ms) | Étendue (ms) | Attente après lecture de la galerie, médiane (ms) | LCP, médiane (ms) | LCP sur la bannière | Image produit candidate au LCP |',
     '|---|---|---|---|---|---|---|---|']
for k, n in (('sans', "d'origine"), ('avec', 'avec la règle')):
    x = d[k]; v = x['visible']; a = [b - c for b, c in zip(v, x['galerie_lue'])]
    assert len(v) == len(x['galerie_lue']) == len(x['lcp']) == 6
    L.append(f"| {n} | {len(v)} | {st.median(v):.0f} | {min(v)} à {max(v)} | {st.median(a):.0f} | {st.median(x['lcp']):.0f} | {x['lcp_banniere']} sur {len(v)} | {x['image_produit_candidate']} sur {len(v)} |")
e = st.median(d['sans']['visible']) - st.median(d['avec']['visible'])
L += ['', f'Écart des médianes de visibilité : {e:.0f} ms.', '',
      "Limites : une seule boutique, une seule fiche, aucun bridage, cadre dans une page et non navigation directe ; le LCP de cette fiche est une bannière placée au-dessus de la galerie, la règle ne le vise donc pas.", '']
(ici / 'RESULTATS-BOUTIQUE-REELLE.md').write_text('\n'.join(L), encoding='utf-8'); print('\n'.join(L))
