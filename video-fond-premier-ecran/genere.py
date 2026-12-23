"""genere.py <dossier> : même premier écran, avec ou sans vidéo de fond."""
import gzip, os, random, shutil, subprocess, sys
d = sys.argv[1]; random.seed(7)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
gz = lambda t: len(gzip.compress(t.encode(), 6))
def rempli(t, cible, bout):
    while gz(t) < cible: t += ''.join(bout() for _ in range(8))
    return t
regle = lambda: f".{random.choice(mots)} .{random.choice(mots)}{{margin:{random.randint(0, 90)}px;color:#{random.randint(0, 0xffffff):06x}}}\n"
ecris = lambda n, t: open(f'{d}/{n}', 'w').write(t)
page = lambda tete, corps: f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc</title><meta name="viewport" content="width=device-width">{tete}</head><body>{corps}</body></html>'
ecris('s.css', rempli("body{font:400 18px/1.5 sans-serif;margin:0}.h{position:relative;aspect-ratio:16/9;overflow:hidden}.h img,.h video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}h1{font-size:34px;line-height:1.15}main{padding:0 16px}main img{width:100%;height:auto;display:block}\n", 14 * 1024, regle))
ecris('a.js', rempli('var t=[];\n', 60 * 1024, lambda: f't.push("{phrase(9)}");\n') + 'window.pret=performance.now();')
v = lambda a: f'<video {a} autoplay muted loop playsinline width="1280" height="720"></video>'; IMG = '<img src="/poster.jpg" width="1280" height="720" fetchpriority="high" alt="">'
DIFF = "<script>addEventListener('load',()=>setTimeout(()=>{const v=document.createElement('video');Object.assign(v,{muted:true,loop:true,playsInline:true,autoplay:true,src:'/v.mp4'});document.querySelector('.h').append(v)},0))</script>"
FONDU = DIFF.replace("document.querySelector","v.style.cssText='opacity:0;transition:opacity .3s';v.addEventListener('playing',()=>{v.style.opacity=1},{once:true});document.querySelector")
P = {'image': ('', IMG), 'video-poster': ('', v('src="/v.mp4" poster="/poster.jpg"')), 'video-poster-precharge': ('<link rel="preload" as="image" href="/poster.jpg" fetchpriority="high">', v('src="/v.mp4" poster="/poster.jpg"')), 'video-nue': ('', v('src="/v.mp4"')), 'video-apres-load': ('', IMG + DIFF), 'video-apres-load-fondu': ('', IMG + FONDU), 'poster-puis-source': ('<link rel="preload" as="image" href="/poster.jpg" fetchpriority="high">', v('poster="/poster.jpg"') + "<script>addEventListener('load',()=>setTimeout(()=>{document.querySelector('.h video').src='/v.mp4'},0))</script>")}
suite = '<main><h1>Titre principal de la page</h1>' + ''.join(f'<img src="/i{i}.jpg" width="1280" height="720" alt=""><p>{phrase(20)}</p>' for i in (1, 2, 3)) + '</main>'
for n, (t, h) in P.items(): ecris(n + '.html', page(t + '<link rel="stylesheet" href="/s.css"><script src="/a.js" defer></script>', f'<div class="h">{h}</div>' + suite))
ecris('vide.html', '<!doctype html><title>vide</title>')
