"""genere.py <dossier> <police d'icônes.woff2> : 40 icônes Phosphor (MIT) sorties de la police, posées de six façons, une fois ou dix fois chacune."""
import brotli, gzip, json, os, random, sys
from fontTools import subset
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
d, police = sys.argv[1:]; os.makedirs(f'{d}/i', exist_ok=True); random.seed(7)
F = TTFont(police); cmap = F.getBestCmap(); gs = F.getGlyphSet(); upm = F['head'].unitsPerEm; haut = F['hhea'].ascent
pua = sorted(c for c in cmap if c >= 0xE000); choix = pua[:: len(pua) // 40][:40]; traces = []
for c in choix:
    p = SVGPathPen(gs, ntos=lambda v: str(round(v))); gs[cmap[c]].draw(TransformPen(p, (256 / upm, 0, 0, -256 / upm, 0, haut * 256 / upm))); traces.append(p.getCommands())
o = subset.Options(); o.flavor = 'woff2'; o.layout_features = []; s = subset.Subsetter(o); s.populate(unicodes=choix); s.subset(F); F.flavor = 'woff2'; F.save(f'{d}/icones.woff2')
VB = 'viewBox="0 0 256 256"'; mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize()
for i, t in enumerate(traces): open(f'{d}/i/{i}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" {VB}><path d="{t}"/></svg>')
sym = ''.join(f'<symbol id="i{i}" {VB}><path d="{t}"/></symbol>' for i, t in enumerate(traces))
open(f'{d}/sprite.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg">{sym}</svg>')
css = 'body{font:400 16px/1.5 sans-serif;margin:0 16px}li{display:flex;gap:8px;align-items:center;list-style:none}ul{padding:0}.i{width:24px;height:24px;flex:none;fill:currentColor}'
masque = '.i{background:currentColor;mask:var(--m) center/contain no-repeat}' + ''.join(f'.i{i}{{--m:url(/i/{i}.svg)}}' for i in range(40))
fonte = "@font-face{font-family:I;src:url(/icones.woff2) format('woff2');font-display:block}.i{font:24px/1 I}" + ''.join(f'.i{i}::before{{content:"\\{c:x}"}}' for i, c in enumerate(choix))
M = {'aucune': ('', '', lambda i: '<span class="i"></span>'), 'en-ligne': ('', '', lambda i: f'<svg class="i" {VB} aria-hidden="true"><path d="{traces[i]}"/></svg>'),
     'sprite-page': ('', f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{sym}</svg>', lambda i: f'<svg class="i" aria-hidden="true"><use href="#i{i}"/></svg>'),
     'sprite-fichier': ('', '', lambda i: f'<svg class="i" aria-hidden="true"><use href="/sprite.svg#i{i}"/></svg>'), 'img': ('', '', lambda i: f'<img class="i" src="/i/{i}.svg" width="24" height="24" alt="">'),
     'masque': (masque, '', lambda i: f'<span class="i i{i}"></span>'), 'police': (fonte, '', lambda i: f'<span class="i i{i}"></span>')}
gz = lambda t: len(gzip.compress(t.encode(), 6)); T = {}
for n in (40, 400):
    textes = [phrase(4) for _ in range(n)]
    for m, (c, corps, ic) in M.items():
        for k in (1, 2):
            h = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width"><style>{css}{c}</style></head><body>{corps}<h1>Liste {k}</h1><ul>' + ''.join(f'<li>{ic(j % 40)}{textes[j]}</li>' for j in range(n)) + '</ul></body></html>'
            open(f'{d}/{m}-{n}-{k}.html', 'w').write(h)
        T[f'{m}-{n}'] = {'html': gz(h), 'br': len(brotli.compress(h.encode(), quality=5)), 'brut': len(h)}
T['police'] = os.path.getsize(f'{d}/icones.woff2'); T['sprite'] = gz(open(f'{d}/sprite.svg').read()); T['fichiers'] = sum(gz(open(f'{d}/i/{i}.svg').read()) for i in range(40))
json.dump({'pages': [f'{m}-{n}' for n in (40, 400) for m in M], 'poids': T}, open(f'{d}/variantes.json', 'w'))
