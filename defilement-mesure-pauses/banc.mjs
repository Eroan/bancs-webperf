import { readFileSync, writeFileSync } from 'node:fs';
import { chromium } from 'playwright';
const extrait = readFileSync(new URL('./extrait.js', import.meta.url), 'utf8'), CAS = ['continu', 'pauses', 'immobile'], res = [];
const nav = await chromium.launch({ channel: 'chrome' });
for (let n = 1; n <= 5; n++) for (const cas of n % 2 ? CAS : [...CAS].reverse()) {
  const pg = await nav.newPage({ viewport: { width: 1000, height: 800 } });
  await pg.setContent('<body style="margin:0"><div style="height:200000px;background:repeating-linear-gradient(#eee 0 100px,#ccc 100px 200px)"></div><script>addEventListener("scroll",()=>{const t=performance.now();while(performance.now()-t<40);})</script>');
  const fini = new Promise((ok) => pg.on('console', async (m) => ok(await m.args()[0].jsonValue())));
  await pg.mouse.move(500, 400); await pg.evaluate(extrait); const t0 = Date.now();
  while (Date.now() - t0 < 9800) { if (cas === 'continu' || (cas === 'pauses' && (Date.now() - t0) % 2000 < 1000)) await pg.mouse.wheel(0, 60); else await pg.waitForTimeout(16); }
  res.push({ n, cas, ...(await fini), y: await pg.evaluate(() => scrollY) }); await pg.close();
}
writeFileSync(new URL('./brut/serie.json', import.meta.url), JSON.stringify({ date: new Date().toISOString(), chrome: nav.version(), res }, null, 1)); await nav.close();
