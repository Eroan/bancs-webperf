// Banc popover / dialog : logique commune Playwright (chromium, webkit) et Puppeteer (Firefox BiDi)
const dormir = (ms) => new Promise((r) => setTimeout(r, ms));
export async function run(page, base, { cdp } = {}) {
  const R = {};
  const ev = (fn, arg) => page.evaluate(fn, arg);
  const etat = () => ev(() => Object.fromEntries(['p1','p1n','p2','h1','h2','pm','pi'].map((id) => [id, document.getElementById(id).matches(':popover-open')])));
  const actif = () => ev(() => document.activeElement?.id || document.activeElement?.tagName);
  const ferme = () => ev(() => { document.querySelectorAll(':popover-open').forEach((p) => { try { p.hidePopover(); } catch (e) {} }); document.querySelectorAll('dialog[open]').forEach((d) => d.close()); document.activeElement?.blur(); });
  await page.goto(base + '/popover.html');
  R.support = await ev(() => ({
    popover: Object.hasOwn(HTMLElement.prototype, 'popover'),
    hint: (() => { const d = document.createElement('div'); d.popover = 'hint'; return d.popover; })(),
    interestfor: Object.hasOwn(HTMLButtonElement.prototype, 'interestForElement'),
    commandfor: Object.hasOwn(HTMLButtonElement.prototype, 'commandForElement'),
    closedby: 'closedBy' in HTMLDialogElement.prototype,
    anchor: CSS.supports('anchor-name: --a'),
    positionArea: CSS.supports('position-area: bottom'),
    ariaExpandedAttr: document.getElementById('b1').getAttribute('aria-expanded'),
  }));
  // T1-T2 : couche supérieure — témoin : avant ouverture, le point est couvert par #couvercle
  const pt = await ev(() => { const r = document.getElementById('b1').getBoundingClientRect(); return { x: r.left + 20, y: r.bottom + 12 }; });
  R.temoinAvant = await ev((p) => document.elementFromPoint(p.x, p.y)?.id, pt);
  await page.click('#b1');
  await dormir(100);
  R.ouvertApresClic = (await etat()).p1;
  R.pointApres = await ev((p) => { const e = document.elementFromPoint(p.x, p.y); return e?.closest('#p1') ? 'p1' : e?.id; }, pt);
  R.rects = await ev(() => { const b = document.getElementById('b1').getBoundingClientRect(), p = document.getElementById('p1').getBoundingClientRect(); return { boutonBas: Math.round(b.bottom), popoverHaut: Math.round(p.top), boutonGauche: Math.round(b.left), popoverGauche: Math.round(p.left), boutonCentre: Math.round(b.left + b.width / 2), popoverCentre: Math.round(p.left + p.width / 2) }; });
  // T3 : focus
  R.focusApresClic = await actif();
  if (cdp) R.axOuvert = await ax(cdp);
  await page.keyboard.press('Tab');
  R.focusApresTab = await actif();
  // T4 : imbrication
  await page.click('#b1n'); await dormir(100);
  R.imbrique = await etat();
  // T5 : Échap successifs
  await page.click('#p1na'); await dormir(50);
  await page.keyboard.press('Escape'); await dormir(100);
  R.echap1 = { ...(await etat()), focus: await actif() };
  await page.keyboard.press('Escape'); await dormir(100);
  R.echap2 = { ...(await etat()), focus: await actif() };
  // T6 : light dismiss par clic extérieur
  await ferme();
  if (cdp) R.axFerme = await ax(cdp);
  await page.click('#b1'); await dormir(100);
  await page.mouse.click(700, 500); await dormir(150);
  R.lightDismiss = !(await etat()).p1;
  // T7 : exclusivité auto par script
  await ferme();
  R.exclusivite = await ev(() => { p1.showPopover(); p2.showPopover(); return { p1: p1.matches(':popover-open'), p2: p2.matches(':popover-open') }; });
  // T8 : hint
  await ferme();
  R.hint = await ev(() => { p2.showPopover(); h1.showPopover({ source: bh }); const a = { p2: p2.matches(':popover-open'), h1: h1.matches(':popover-open') }; h2.showPopover({ source: bh }); return { ...a, apresH2: { p2: p2.matches(':popover-open'), h1: h1.matches(':popover-open'), h2: h2.matches(':popover-open') }, valeur: h1.popover }; });
  // T9 : manual
  await ferme();
  await page.click('#bm'); await dormir(100);
  await page.mouse.click(700, 500); await dormir(100);
  const m1 = (await etat()).pm;
  await page.keyboard.press('Escape'); await dormir(100);
  const m2 = (await etat()).pm;
  R.manual = { apresClicExterieur: m1, apresEchap: m2 };
  // T10 : sortie au Tab d'un popover (non modal) vs dialog modal
  await ferme();
  await page.click('#b1'); await dormir(100);
  const suite = [];
  for (let i = 0; i < 6; i++) { await page.keyboard.press('Tab'); suite.push(await actif()); }
  R.tabPopover = { suite, p1Ouvert: (await etat()).p1 };
  await ferme();
  await page.click('#bd'); await dormir(150);
  const suiteD = [await actif()];
  for (let i = 0; i < 4; i++) { await page.keyboard.press('Tab'); suiteD.push(await actif()); }
  const av = await ev(() => { const r = avant.getBoundingClientRect(); return { x: r.left + 5, y: r.top + 5 }; });
  await page.mouse.click(av.x, av.y); await dormir(100);
  R.dialogModal = { suite: suiteD, clicsAvant: await ev(() => clicsAvant), ouvertApresClicFond: await ev(() => d1.open) };
  await page.keyboard.press('Escape'); await dormir(150);
  R.dialogEchap = { ouvert: await ev(() => d1.open), focus: await actif() };
  // T11 : closedby=any
  await ferme();
  await ev(() => d2.showModal()); await dormir(100);
  await page.mouse.click(5, 700); await dormir(150);
  R.closedbyAny = { fermeApresClicExterieur: !(await ev(() => d2.open)) };
  // T13 : interestfor
  await ferme();
  const bi = await ev(() => { const r = document.getElementById('bi').getBoundingClientRect(); return { x: r.left + 5, y: r.top + 5 }; });
  await page.mouse.move(bi.x, bi.y);
  await dormir(1200);
  R.interestSurvol = (await etat()).pi;
  if (cdp && R.interestSurvol) R.axInterest = await ax(cdp, ['bi', 'pi']);
  await page.mouse.move(700, 600);
  await dormir(1500);
  R.interestApresSortie = (await etat()).pi;
  await ferme();
  await ev(() => document.getElementById('bm').focus());
  await page.keyboard.press('Tab'); // focus clavier sur #bi
  await dormir(1200);
  R.interestFocusClavier = { focus: await actif(), ouvert: (await etat()).pi };
  return R;
}
// Arbre d'accessibilité du navigateur (Chromium, CDP) : rôle, expanded, relations
async function ax(cdp, ids = ['b1', 'p1', 'b2', 'p2']) {
  const out = {};
  const { root } = await cdp.send('DOM.getDocument', { depth: -1 });
  for (const id of ids) {
    const { nodeId } = await cdp.send('DOM.querySelector', { nodeId: root.nodeId, selector: '#' + id });
    const { nodes } = await cdp.send('Accessibility.getPartialAXTree', { nodeId, fetchRelatives: false });
    const n = nodes[0];
    out[id] = { role: n.role?.value, name: n.name?.value, ignored: n.ignored, props: Object.fromEntries((n.properties || []).map((p) => [p.name, p.value.value ?? p.value.relatedNodes?.map((r) => r.idref || r.backendDOMNodeId)])) };
  }
  return out;
}
