// Exécute conversion-page.js dans l'éditeur, puis enregistre et compte ce qui reste
import { chromium } from 'playwright';
import { readFileSync } from 'node:fs';
const [,, base, passe, id] = process.argv; const nav = await chromium.launch({ channel: 'chrome' }); const page = await nav.newPage();
await page.goto(`${base}/wp-login.php`); await page.fill('#user_login', 'banc'); await page.fill('#user_pass', passe); await page.click('#wp-submit'); await page.waitForURL(/wp-admin/);
await page.goto(`${base}/wp-admin/post.php?post=${id}&action=edit`);
await page.waitForFunction(() => window.wp?.data?.select('core/block-editor')?.getBlocks().length > 1, null, { timeout: 60000 }); await page.waitForTimeout(3000);
const journal = []; page.on('console', m => { if (m.text().startsWith('refusés')) journal.push(m.text()); });
await page.evaluate(`(async () => {${readFileSync('conversion-page.js', 'utf8')}})()`);
console.log(journal.join(' ') + await page.evaluate(async () => {
  const S = wp.data.select('core/block-editor'), plat = l => l.flatMap(b => [b, ...plat(b.innerBlocks)]), tous = plat(S.getBlocks());
  await wp.data.dispatch('core/editor').savePost();
  const v1 = /^generateblocks\/(container|grid|headline|button|button-container|image|query-loop)$/;
  return ` ; reste en 1.x : ${tous.filter(b => v1.test(b.name)).map(b => b.name + ' ' + b.attributes.uniqueId).join(', ') || 'rien'} ; blocs 2.x : ${tous.filter(b => /^generateblocks\/(element|text|media)$/.test(b.name)).length} ; blocs invalides ${tous.filter(b => !b.isValid).length} ; enregistré ${wp.data.select('core/editor').didPostSaveRequestSucceed()}`;
}));
await nav.close();
