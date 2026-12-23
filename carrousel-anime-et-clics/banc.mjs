// banc.mjs <passages> <image.jpg> : un carrousel de cinq photos bouge sans arrêt pendant qu'on clique ailleurs. Voir PROTOCOLE.md
import { chromium } from 'playwright'; import { writeFileSync, appendFileSync, readFileSync } from 'node:fs';
const P = +(process.argv[2] || 5), IMG = 'data:image/jpeg;base64,' + readFileSync(process.argv[3]).toString('base64');
const V = ['aucun', 'fixe', 'css-transform', 'css-left', 'js-transform', 'js-left', 'js-left-lecture'];
const page = (n) => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>banc</title><style>
body{margin:0;font:16px/1.4 sans-serif}.menu{display:none;padding:8px;background:#eee}.ouvert .menu{display:block}.cadre{overflow:hidden;height:260px;position:relative}.piste{display:flex;position:absolute;left:0;top:0;width:500%}.piste figure{margin:0;width:20%}.piste img{width:100%;height:220px;object-fit:cover;display:block}
.liste{display:grid;grid-template-columns:repeat(auto-fill,minmax(80px,1fr))}.liste span{margin:1px;border:1px solid #ccc}
@keyframes t{from{transform:translateX(0)}to{transform:translateX(-80%)}}@keyframes l{from{left:0}to{left:-400%}}.css-transform .piste{animation:t 8s linear infinite alternate}.css-left .piste{animation:l 8s linear infinite alternate}
</style></head><body><button id="b">Menu</button><div class="menu"><a href="#">Lien</a></div>
${n === 'aucun' ? '' : `<div class="cadre ${n}"><div class="piste">${[1, 2, 3, 4, 5].map((i) => `<figure><img src="${IMG}" alt=""><figcaption>Photo ${i}</figcaption></figure>`).join('')}</div></div>`}<main></main><script>
const m=document.querySelector('main');for(let g=0;g<70;g++){const l=document.createElement('div');l.className='liste';for(let i=0;i<20;i++){const s=document.createElement('span');s.textContent='Texte '+i;l.append(s)}m.append(l)}
document.getElementById('b').onclick=()=>{const f=performance.now()+4;while(performance.now()<f);document.documentElement.classList.toggle('ouvert')};
window.__e=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>{if(e.name==='click')__e.push(Math.round(e.duration))})).observe({type:'event',durationThreshold:16,buffered:true});
const p=document.querySelector('.piste'),n='${n}';if(n.startsWith('js-')){const d=performance.now();window.__i=0;(function a(){__i++;const x=(performance.now()-d)/8000%2,k=x>1?2-x:x;if(n==='js-transform')p.style.transform='translateX('+-80*k+'%)';else if(n==='js-left')p.style.left=-400*k+'%';else{for(const f of p.children){f.style.width=(20+(f.offsetWidth>1e4?1:0))+'%'}p.style.left=-p.parentElement.offsetWidth*4*k+'px'}requestAnimationFrame(a)})()}
</script></body></html>`;
const b = await chromium.launch({ channel: 'chrome', headless: true }); const sortie = 'brut/mesures.jsonl'; writeFileSync(sortie, '');
const M = async (c) => Object.fromEntries((await c.send('Performance.getMetrics')).metrics.map((m) => [m.name, m.value]));
for (let i = 0; i < P; i++) for (const cpu of [4, 10]) for (const v of V.toSorted(() => Math.random() - .5)) {
  const c = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: false }); const p = await c.newPage(); const cdp = await c.newCDPSession(p);
  await p.setContent(page(v)); await p.waitForTimeout(400); await cdp.send('Performance.enable', { timeDomain: 'timeTicks' }); await cdp.send('Emulation.setCPUThrottlingRate', { rate: cpu }); await p.waitForTimeout(300);
  const a = await M(cdp); const ia = await p.evaluate(() => [window.__i || 0, performance.now()]); await p.waitForTimeout(1500); const z = await M(cdp); const iz = await p.evaluate(() => [window.__i || 0, performance.now()]);
  const s = z.Timestamp - a.Timestamp, part = (k) => +(((z[k] - a[k]) / s) * 100).toFixed(1); const bouge = await p.evaluate(async () => { const f = document.querySelector('.piste'); if (!f) return null; const x = f.getBoundingClientRect().x; await new Promise((r) => setTimeout(r, 200)); return Math.abs(f.getBoundingClientRect().x - x) > 1; });
  await p.click('#b'); await p.waitForTimeout(200); await p.evaluate(() => { __e.length = 0; });
  for (let k = 0; k < 20; k++) { await p.click('#b'); await p.waitForTimeout(90 + Math.random() * 60); } await p.waitForTimeout(200);
  const D = (await p.evaluate(() => __e)).sort((x, y) => x - y);
  appendFileSync(sortie, JSON.stringify({ v, cpu, bouge, images_js: +((iz[0] - ia[0]) / (iz[1] - ia[1]) * 1000).toFixed(1), taches: part('TaskDuration'), script: part('ScriptDuration'), style: part('RecalcStyleDuration'), page: part('LayoutDuration'), clics: D }) + '\n'); await c.close();
}
writeFileSync('brut/versions.txt', `chrome ${b.version()}\n`); await b.close();
