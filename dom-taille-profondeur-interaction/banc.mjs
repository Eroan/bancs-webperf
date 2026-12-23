// banc.mjs <passages> : même quantité de contenu visible en tête, reste de la page variable en nombre, profondeur ou enfants par parent. Voir PROTOCOLE.md
import { chromium } from 'playwright'; import { writeFileSync, appendFileSync } from 'node:fs';
const P = +(process.argv[2] || 5);
// n : éléments ; prof : profondeur des feuilles ; enfants : enfants directs du plus grand parent
const V = [
  ...[400, 800, 1400, 3000, 6000, 12000].map((n) => ({ serie: 'nombre', n, prof: 8, enfants: 20 })),
  ...[4, 8, 16, 32, 64].map((prof) => ({ serie: 'profondeur', n: 3000, prof, enfants: 20 })),
  ...[20, 60, 200, 600, 1400].map((enfants) => ({ serie: 'enfants', n: 3000, prof: 8, enfants })),
];
const page = () => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>banc</title><style>
body{margin:0;font:16px/1.4 sans-serif}header{display:flex;gap:8px;padding:8px}.menu{display:none;padding:8px;background:#eee}.ouvert .menu{display:block}.bloc{padding:1px}.liste{display:grid;grid-template-columns:repeat(auto-fill,minmax(80px,1fr))}.liste>*{margin:1px}.grand{padding:12px}.gros{font-size:18px}
.sombre{background:#111;color:#eee}.sombre .carte{border-color:#555}.carte{border:1px solid #ccc}.x .y .z{color:red}.liste .bloc span{color:#333}.sombre .liste .bloc span{color:#ddd}
${Array.from({ length: 1200 }, (_, i) => `.r${i} .s${i % 90}{margin:${i % 9}px;color:#${(i * 7919 % 0xffffff).toString(16).padStart(6, '0')}}`).join('\n')}</style></head><body>
<header><button id="menu">Menu</button><button id="theme">Thème</button><button id="ajout">Ajouter</button><button id="carte">Carte</button><button id="police">Texte</button><button id="vide">Rien</button></header><div class="menu"><a href="#">Lien</a></div><div id="alerte"></div><main id="m"></main><script>
document.getElementById('menu').onclick=()=>document.documentElement.classList.toggle('ouvert');
document.getElementById('theme').onclick=()=>document.body.classList.toggle('sombre');
document.getElementById('ajout').onclick=()=>{const d=document.createElement('p');d.textContent='Produit ajouté';document.getElementById('alerte').append(d)};
document.getElementById('police').onclick=()=>document.body.classList.toggle('gros');
document.getElementById('carte').onclick=()=>window.__plus.classList.toggle('grand');
document.getElementById('vide').onclick=()=>{};
window.__e=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(e.name==='click')__e.push(Math.round(e.duration))})).observe({type:'event',durationThreshold:16,buffered:true});
window.construit=(n,prof,enfants)=>{const m=document.getElementById('m');let total=0;const f=document.createDocumentFragment();const creuse=(p,k)=>{let c=p;for(let i=0;i<k;i++){const d=document.createElement('div');d.className='bloc s'+(total%90);c.append(d);c=d;total++}return c};
 // un groupe : une liste de « enfants » feuilles, sous assez d'enveloppes pour que chaque feuille soit à la profondeur « prof »
 while(total<n){const c=creuse(f,prof-3);const l=document.createElement('div');l.className='liste carte r'+(total%1200);c.append(l);total++;for(let i=0;i<enfants&&total<n;i++){const s=document.createElement('span');s.className='s'+(i%90);s.textContent='Texte '+i;l.append(s);total++}}
 m.append(f);
 window.__plus=[...m.querySelectorAll('.liste')].reduce((a,b)=>b.children.length>a.children.length?b:a).firstElementChild;const els=[...m.querySelectorAll('*')],pr=e=>{let d=0;while((e=e.parentElement))d++;return d};return{total:document.body.querySelectorAll('*').length,prof:Math.max(...els.map(pr)),enfants:window.__plus.parentElement.children.length}};
</script></body></html>`;
const b = await chromium.launch({ channel: 'chrome', headless: true }); const sortie = 'brut/mesures.jsonl'; writeFileSync(sortie, '');
const M = async (cdp) => Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map((m) => [m.name, m.value]));
for (let i = 0; i < P; i++) for (const v of V.toSorted(() => Math.random() - .5)) {
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: false }); const p = await c.newPage(); const cdp = await c.newCDPSession(p);
  await p.setContent(page()); const forme = await p.evaluate(([n, q, e]) => construit(n, q, e), [v.n, v.prof, v.enfants]); await p.waitForTimeout(300);
  await cdp.send('Performance.enable', { timeDomain: 'threadTicks' }); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
  const r = { ...v, forme };
  await p.click('#vide'); await p.waitForTimeout(150);
  for (const g of ['vide', 'menu', 'ajout', 'carte', 'theme', 'police']) {
    const D = [], S = [], L = [];
    for (let k = 0; k < 3; k++) { await p.evaluate(() => { __e.length = 0; }); const a = await M(cdp); await p.mouse.move(1, 700); await p.click('#' + g); await p.waitForTimeout(120 + Math.min(300, v.n / 30)); const z = await M(cdp); D.push(await p.evaluate(() => __e[0] ?? 0)); S.push((z.RecalcStyleDuration - a.RecalcStyleDuration) * 1000); L.push((z.LayoutDuration - a.LayoutDuration) * 1000); }
    const med = (t) => { t.sort((x, y) => x - y); return +t[1].toFixed(2); };
    r[g] = { clic: med(D), style: med(S), layout: med(L) };
  }
  appendFileSync(sortie, JSON.stringify(r) + '\n'); await c.close();
}
writeFileSync('brut/versions.txt', `chrome ${b.version()}\n`); await b.close();
