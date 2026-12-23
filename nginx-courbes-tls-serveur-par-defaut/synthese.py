"""Lit brut/*.txt et écrit RESULTATS.md."""
import glob, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
G = ['X25519', 'prime256v1', 'secp384r1', 'X448', 'ffdhe2048', 'X25519MLKEM768']
C = {'site-seul': '`server` du site seulement', 'http': '`http { }`',
     'serveur-par-defaut': '`server` par défaut et `server` du site', 'serveur-unique': '`server` du site, seul serveur du port'}
VOULU = {'X25519', 'prime256v1'}
out = ['# Résultats', '', 'Produit par `synthese.py` à partir de `brut/`. Liste demandée partout : `ssl_ecdh_curve X25519:prime256v1`.', '']
for f in sorted(glob.glob('brut/*.txt')):
    r = {}; v = None; t = {}
    for l in open(f, encoding='utf-8').read().splitlines():
        p = l.split('|')
        if p[0] == 'version': v = p[1:]
        if p[0] == 'test': t[p[1]] = p[2]
        if p[0] == 'groupe': r[p[1], p[2]] = p[3]
    assert v and len(r) == len(G) * len(C), (f, len(r))
    out += [f'## nginx {v[0]}, OpenSSL {v[1]}', '', '| Directive posée dans | ' + ' | '.join(G) + ' | Liste respectée |', '|' + '---|' * (len(G) + 2)]
    for c, lib in C.items():
        ok = all((r[c, g] == 'accepté') == (g in VOULU) for g in G)
        out.append(f'| {lib} | ' + ' | '.join(r[c, g] for g in G) + f' | {"oui" if ok else "**non**"} |')
    out += ['', '`nginx -t` : ' + ', '.join(f'{C[c]} {t[c]}' for c in C) + '.', '']
open('RESULTATS.md', 'w', encoding='utf-8').write('\n'.join(out))
print('\n'.join(out))
