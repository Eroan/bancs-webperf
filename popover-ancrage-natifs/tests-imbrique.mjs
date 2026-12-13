const dormir = (ms) => new Promise((r) => setTimeout(r, ms));
export async function run(page, base) {
  const ev = (fn, a) => page.evaluate(fn, a);
  const actif = () => ev(() => document.activeElement?.id || document.activeElement?.tagName);
  const ouverts = () => ev(() => [...document.querySelectorAll(':popover-open')].map((p) => p.id).join(','));
  const R = {};
  await page.goto(base + '/imbrique.html');
  // tout par focus() + Entrée, pour neutraliser les réglages de tabulation
  await ev(() => m.focus()); await page.keyboard.press('Enter'); await dormir(80);
  await ev(() => bs.focus()); await page.keyboard.press('Enter'); await dormir(80);
  R.ouvertsApresSousMenu = await ouverts();
  await ev(() => s1.focus());
  await page.keyboard.press('Escape'); await dormir(100);
  R.echap1 = { focus: await actif(), ouverts: await ouverts() };
  await page.keyboard.press('Escape'); await dormir(100);
  R.echap2 = { focus: await actif(), ouverts: await ouverts() };
  // variante : focus dans le sous-menu par Tab depuis le bouton du sous-menu
  await page.goto(base + '/imbrique.html');
  await ev(() => m.focus()); await page.keyboard.press('Enter'); await dormir(80);
  await ev(() => bs.focus()); await page.keyboard.press('Enter'); await dormir(80);
  await page.keyboard.press('Tab'); R.tabDepuisBs = await actif();
  await page.keyboard.press('Escape'); await dormir(100);
  R.echapApresTab = { focus: await actif(), ouverts: await ouverts() };
  // suite de tabulation depuis m ouvert (popover déplacé dans l'ordre de tabulation ?)
  await page.goto(base + '/imbrique.html');
  await ev(() => m.focus()); await page.keyboard.press('Enter'); await dormir(80);
  const suite = []; for (let i = 0; i < 4; i++) { await page.keyboard.press('Tab'); suite.push(await actif()); }
  R.suiteTab = suite;
  return R;
}
