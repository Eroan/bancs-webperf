// navigateurs.mjs <décalage s35> <décalage s30> : une page par liste et par navigateur ; le groupe se lit dans le journal de nginx (?c=<nom>)
import { chromium, firefox, webkit } from 'playwright';
const [d35, d30] = process.argv.slice(2).map(Number);
const P384 = '--enable-features=TLSKeyExchangeECCPreferP384';
const CAS = [
  ['chrome', () => chromium.launch({ channel: 'chrome' })],
  ['chrome-p384', () => chromium.launch({ channel: 'chrome', args: [P384] })],
  ['firefox', () => firefox.launch()],
  ['firefox-sans-hybride', () => firefox.launch({ firefoxUserPrefs: { 'security.tls.enable_kyber': false } })],
  ['webkit', () => webkit.launch()],
];
const PORTS = [...[8440, 8441, 8442, 8443].map((p) => d35 + p), ...[8450, 8451, 8452, 8453, 8454].map((p) => d30 + p)];
for (const [nom, lancer] of CAS) {
  const nav = await lancer(); console.error(nom, nav.version());
  for (const port of PORTS) {
    const ctx = await nav.newContext({ ignoreHTTPSErrors: true }); const page = await ctx.newPage();
    const r = await page.goto(`https://localhost:${port}/?c=${nom}`); if (r.status() !== 200) throw new Error(`${nom} ${port} ${r.status()}`);
    await ctx.close();
  }
  await nav.close();
}
