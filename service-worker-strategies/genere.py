"""genere.py <dossier> : une page par variante, avec son service worker"""
import gzip, json, os, random, subprocess, sys
d = sys.argv[1]; random.seed(11)
mots = [m.strip().lower() for m in open('/usr/share/dict/words') if 4 < len(m) < 12]
phrase = lambda n: ' '.join(random.choice(mots) for _ in range(n)).capitalize() + '.'
gz = lambda t: len(gzip.compress(t.encode(), 6))
def rempli(t, cible, bout):
    while gz(t) < cible: t += ''.join(bout() for _ in range(8))
    return t
js = lambda: f'function {random.choice(mots)}{random.randint(0, 9**6)}(a){{return a+{random.random()}}}\n'
regle = lambda: f".{random.choice(mots)} .{random.choice(mots)}{{margin:{random.randint(0, 90)}px;color:#{random.randint(0, 0xffffff):06x}}}\n"
CSS = rempli('body{font:400 18px/1.5 sans-serif;margin:0 16px}h1{font-size:34px;line-height:1.15}img{display:block;max-width:100%;height:auto}\n', 14 * 1024, regle)
JS = [rempli('', 60 * 1024, js) for _ in range(2)]; BIBLIO = rempli('', 30 * 1024, js)
subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '60', '--resampleWidth', '780', os.environ['IMAGE'], '--out', f'{d}/hero.jpg'], check=True, capture_output=True)
photo = open(f'{d}/hero.jpg', 'rb').read(); os.remove(f'{d}/hero.jpg')
S = ['s.css', 'd0.js', 'd1.js', 'hero.jpg']
PRE = lambda L: f"const C='v1';addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll({json.dumps(L)})).then(()=>skipWaiting())));"
ACT = "addEventListener('activate',e=>e.waitUntil(clients.claim()));"
ACTP = "addEventListener('activate',e=>e.waitUntil(self.registration.navigationPreload.enable().then(()=>clients.claim())));"
ST = "const statique=r=>/\\.(css|js|jpg)$/.test(new URL(r.url).pathname);const cache=e=>e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)));"
RD = "e.respondWith(fetch(e.request).then(r=>{const k=r.clone();e.waitUntil(caches.open(C).then(c=>c.put(e.request,k)));return r}).catch(()=>caches.match(e.request)))"
RDP = "e.respondWith((async()=>{const r=await e.preloadResponse||await fetch(e.request);const k=r.clone();e.waitUntil(caches.open(C).then(c=>c.put(e.request,k)));return r})())"
CD = "{const n=fetch(e.request.url).then(r=>{const k=r.clone();return caches.open(C).then(c=>c.put(e.request,k)).then(()=>r)});e.waitUntil(n.catch(()=>0));e.respondWith(caches.match(e.request).then(r=>r||n))}"
F = lambda nav: ST + "addEventListener('fetch',e=>{if(e.request.mode==='navigate'){" + nav + "}else if(statique(e.request))cache(e)});"
SW = {'sans': None, 'court': None, 'muet': PRE([]) + ACT, 'relais': PRE([]) + ACT + "addEventListener('fetch',e=>e.respondWith(fetch(e.request)));",
      'statiques': PRE(S) + ACT + F(''), 'statiques-court': PRE(S) + ACT + F(''), 'reseau': PRE(S) + ACT + F(RD), 'reseau-precharge': PRE(S) + ACTP + F(RDP), 'cache': PRE(S + ['b.html']) + ACT + F(CD)}
def page(sw, nom):
    tete = f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Titre</title><link rel="stylesheet" href="s.css"><script defer src="d0.js"></script><script defer src="d1.js"></script></head><body><h1>Titre principal de la page {nom}</h1><img src="hero.jpg" width="780" height="585" alt="" fetchpriority="high">'
    return rempli(tete + ('<script>navigator.serviceWorker.register("sw.js")</script>' if sw else ''), 20 * 1024, lambda: f'<p>{phrase(20)}</p>') + '</body></html>'
for v, sw in SW.items():
    os.makedirs(f'{d}/{v}'); ecris = lambda n, t: open(f'{d}/{v}/{n}', 'w').write(t)
    ecris('s.css', CSS); ecris('d0.js', JS[0]); ecris('d1.js', JS[1]); open(f'{d}/{v}/hero.jpg', 'wb').write(photo)
    for p in 'ab': ecris(p + '.html', page(sw, p))
    if sw: ecris('sw.js', sw + '\n' + BIBLIO)
