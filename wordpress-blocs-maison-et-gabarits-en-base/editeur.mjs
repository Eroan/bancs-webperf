import { chromium } from 'playwright';
const [,, base, passe] = process.argv; const nav = await chromium.launch({ channel: 'chrome' }); const page = await nav.newPage();
await page.goto(`${base}/wp-login.php`); await page.fill('#user_login', 'banc'); await page.fill('#user_pass', passe); await page.click('#wp-submit'); await page.waitForURL(/wp-admin/);
await page.goto(`${base}/wp-admin/post-new.php?post_type=page`); await page.waitForFunction(() => window.wp?.blocks?.getBlockTypes().length > 50, null, { timeout: 60000 });
await page.waitForTimeout(3000);
console.log(JSON.stringify(await page.evaluate(() => Object.fromEntries(['banc/dynamique', 'banc/php-seul', 'acf/carte', 'generateblocks/container', 'generateblocks/element'].map(n => {
  const t = wp.blocks.getBlockType(n); return [n, t ? { connu: true, inserable: wp.blocks.hasBlockSupport(n, 'inserter', true) } : { connu: false }]; })))));
await nav.close();
