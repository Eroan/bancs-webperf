const dormir = (ms) => new Promise((r) => setTimeout(r, ms));
export async function run(page, base) {
  const ev = (fn, a) => page.evaluate(fn, a);
  await page.goto(base + '/ancrage.html'); await dormir(100);
  const r = (id) => ev((id) => { const b = document.getElementById(id).getBoundingClientRect(); return { top: Math.round(b.top), bottom: Math.round(b.bottom), left: Math.round(b.left), right: Math.round(b.right) }; }, id);
  const R = {};
  R.vh = await ev(() => innerHeight);
  R.explicite = { ancre: await r('a1'), positionne: await r('t1') };
  await page.click('#a2'); await dormir(100);
  R.avecRepli = { ancre: await r('a2'), bulle: await r('t2') };
  await ev(() => t2.hidePopover());
  await page.click('#a3'); await dormir(100);
  R.sansRepli = { ancre: await r('a3'), bulle: await r('t3') };
  await ev(() => t3.hidePopover());
  await ev(() => t4.showPopover()); await dormir(100);
  const av = { ancre: await r('a4'), bulle: await r('t4') };
  await ev(() => { sc.scrollTop = 40; }); await dormir(200);
  const ap = { ancre: await r('a4'), bulle: await r('t4') };
  await ev(() => { sc.scrollTop = 400; }); await dormir(200);
  const horsVue = await ev(() => getComputedStyle(t4).visibility + ' / elementFromPoint=' + (() => { const b = t4.getBoundingClientRect(); const e = document.elementFromPoint(b.left + 5, b.top + 5); return e?.id || e?.tagName; })());
  R.defilement = { avant: av, apres40: ap, ancreSortie: horsVue };
  return R;
}
