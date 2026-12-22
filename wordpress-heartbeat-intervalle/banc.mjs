// Compte les requêtes action=heartbeat pendant 45 s sur chaque écran, page au premier plan
import { chromium } from 'playwright';
import { execFileSync } from 'node:child_process';
import { writeFileSync } from 'node:fs';
const base = process.env.BASE, web = process.env.WEB, duree = 45000;
const nav = await chromium.launch({ channel: 'chrome' });
const ctx = await nav.newContext(); const p = await ctx.newPage();
await p.goto(base + '/wp-login.php'); await p.fill('#user_login', 'banc'); await p.fill('#user_pass', 'banc');
await p.click('#wp-submit'); await p.waitForURL('**/wp-admin/**'); await p.close();
const anonyme = await nav.newContext();
const ecrans = { 'tableau de bord': '/wp-admin/index.php', 'liste des articles': '/wp-admin/edit.php',
  'éditeur de blocs': '/wp-admin/post.php?post=1&action=edit', 'site, connecté': '/', 'site, anonyme': '/' };
const res = [];
for (const cas of ['defaut', 'interval', 'minimal', 'retire']) {
  execFileSync('docker', ['exec', web, 'sh', '-c', 'echo ' + cas + ' > /var/www/html/wp-content/cas.txt']);
  const lot = await Promise.all(Object.entries(ecrans).map(async ([nom, url]) => {
    const q = await (nom.endsWith('anonyme') ? anonyme : ctx).newPage(); const t = [], err = [];
    q.on('request', r => { if (r.url().includes('admin-ajax.php') && (r.postData() || '').includes('action=heartbeat')) t.push(Date.now()); });
    q.on('pageerror', e => err.push(String(e).slice(0, 160)));
    await q.goto(base + url, { waitUntil: 'load' }); await q.waitForTimeout(3000); const t0 = Date.now();
    await q.waitForTimeout(duree);
    const etat = await q.evaluate(() => { const h = window.wp && wp.heartbeat, s = window.heartbeatSettings;
      return { intervalle: h ? h.interval() : null, focus: h ? h.hasFocus() : null, interval: s ? s.interval : null, minimalInterval: s ? s.minimalInterval : null }; });
    await q.close();
    return { cas, ecran: nom, ...etat, requetes: t.filter(x => x >= t0).length, ecarts_s: t.slice(1).map((x, i) => Math.round((x - t[i]) / 1000)), erreurs: err };
  }));
  res.push(...lot); for (const l of lot) console.log(JSON.stringify(l));
}
writeFileSync('brut/resultats.json', JSON.stringify({ navigateur: nav.version(), duree_s: duree / 1000, res }, null, 1) + '\n');
await nav.close();
