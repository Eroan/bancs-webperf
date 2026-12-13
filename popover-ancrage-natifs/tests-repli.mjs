const dormir = (ms) => new Promise((r) => setTimeout(r, ms));
export async function run(page, base) {
  const ev = (fn, a) => page.evaluate(fn, a);
  const r = (id) => ev((id) => { const b = document.getElementById(id).getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top), Math.round(b.right), Math.round(b.bottom)]; }, id);
  await page.goto(base + '/repli.html'); await dormir(100);
  const R = { vue: await ev(() => [innerWidth, innerHeight]) };
  await page.click('#b'); await dormir(100); R.ancre = { bouton: await r('b'), popover: await r('p') };
  await ev(() => p.hidePopover());
  await page.click('#b2'); await dormir(100); R.simulationSansAncrage = { popover: await r('p2') };
  await ev(() => p2.hidePopover());
  if (await ev(() => Object.hasOwn(HTMLButtonElement.prototype, 'interestForElement'))) {
    const c = await ev(() => { const b = bi.getBoundingClientRect(); return { x: b.left + 4, y: b.top + 4 }; });
    await page.mouse.move(c.x, c.y);
    const t = []; for (const ms of [100, 200, 300, 400, 500, 600, 800]) { await dormir(ms - (t.length ? [100, 200, 300, 400, 500, 600, 800][t.length - 1] : 0)); t.push([ms, await ev(() => pi.matches(':popover-open'))]); }
    R.delaiInteret = t;
    R.interestDelayCalcule = await ev(() => getComputedStyle(bi).getPropertyValue('interest-delay') || getComputedStyle(bi).getPropertyValue('interest-delay-start'));
    await page.mouse.move(600, 500);
    const u = []; let prev = 0; for (const ms of [100, 300, 500, 700, 900]) { await dormir(ms - prev); prev = ms; u.push([ms, await ev(() => pi.matches(':popover-open'))]); }
    R.delaiPerte = u;
  }
  return R;
}
