/*
 * Observateurs Core Web Vitals à injecter AVANT tout script de la page (paramètre `initScript` de
 * l’outil d’automatisation (Chrome DevTools Protocol : Page.addScriptToEvaluateOnNewDocument), ou DevTools → Sources → Snippets / override). Expose sur window :
 *
 *   __cwv.cls      entrées layout-shift : t (ms), value, hadRecentInput, scrollY, sources (nœud, rect avant/après)
 *   __cwv.clsTotal somme des shifts sans input récent (≈ CLS de session, sans fenêtrage)
 *   __cwv.clsWindows CLS par fenêtre de session (1 s d'écart / 5 s max, comme Chrome) → max = CLS reporté
 *   summary().clsBrut / .ecartes  somme de TOUS les décalages, et ceux que hadRecentInput écarte (avec l'écart au FCP) :
 *                  sous émulation mobile, un décalage sans aucun geste peut être écarté dans les 500 ms qui suivent le
 *                  premier rendu ; un clsTotal à 0 avec un clsBrut non nul se relit avant d'être cru
 *   __cwv.lcp      candidats LCP successifs : t, size, url, élément
 *   __cwv.events   interactions (Event Timing, durée ≥ 16 ms) : type, cible, inputDelay / processing / presentation
 *   __cwv.inp      pire interaction (approximation de l'INP : 98e centile ≈ max sur peu d'interactions)
 *   __cwv.loaf     Long Animation Frames : durée, blocage, scripts attribués (source, fonction, invoker, durée)
 *   __cwv.longtasks tâches longues avec attribution (iframe / script) quand disponible
 *   __cwv.summary() résumé JSON prêt à lire via evaluate_script (() => window.__cwv.summary())
 *
 * Le fichier est du JS pur : lire son contenu et le passer tel quel en `initScript`. Avec une automatisation DevTools,
 * `initScript` et `evaluate_script` s'exécutent dans le MÊME monde : le monde principal avec chrome-devtools-mcp et
 * Puppeteer, qui ne demandent pas de monde isolé (mesuré le 2026-10-02, Chrome 154) ; `() => window.__cwv.summary()`
 * suffit pour lire. Les PerformanceObserver voient toutes les entrées de la page, dans un monde isolé aussi. Un monde
 * isolé (CDP avec worldName) ne voit pas les objets JS de la page (jQuery, instances de plugins…) : pour patcher du
 * code de la page, injecter un <script> dans le DOM (voir l’article « Simuler un correctif CSS ou JavaScript sur un
 * site en ligne sans le modifier »). Les données sont aussi copiées dans document.documentElement.dataset.cwv
 * (JSON) pour être lisibles depuis n'importe quel monde, y compris la console du navigateur de l'utilisateur.
 */
(() => {
  const S = { cls: [], clsTotal: 0, clsWindows: [], fcp: null, lcp: [], events: [], inp: null, loaf: [], longtasks: [], err: [] };
  const desc = (n) => {
    if (!n || n.nodeType !== 1) return n && n.nodeName ? n.nodeName : '?';
    const cls = typeof n.className === 'string' ? n.className.trim().split(/\s+/).filter(Boolean).slice(0, 3).join('.') : '';
    return n.tagName.toLowerCase() + (n.id ? '#' + n.id : '') + (cls ? '.' + cls : '');
  };
  const rect = (r) => [Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)];
  let win = null; // fenêtre de session CLS courante
  const sync = () => { try { document.documentElement.dataset.cwv = JSON.stringify(S); } catch (e) {} };
  const obs = (type, fn, extra) => {
    try { new PerformanceObserver((l) => { for (const e of l.getEntries()) fn(e); sync(); }).observe(Object.assign({ type, buffered: true }, extra || {})); }
    catch (e) { S.err.push(type + ': ' + e); }
  };

  obs('layout-shift', (e) => {
    const srcs = (e.sources || []).map((s) => ({ node: desc(s.node), prev: rect(s.previousRect), cur: rect(s.currentRect) }));
    S.cls.push({ t: Math.round(e.startTime), value: +e.value.toFixed(4), input: e.hadRecentInput, scrollY: Math.round(scrollY), srcs });
    if (e.hadRecentInput) return;
    S.clsTotal = +(S.clsTotal + e.value).toFixed(4);
    if (!win || e.startTime - win.last > 1000 || e.startTime - win.first > 5000) { win = { first: e.startTime, last: e.startTime, value: 0 }; S.clsWindows.push(win); }
    win.last = e.startTime; win.value = +(win.value + e.value).toFixed(4);
  });

  obs('paint', (e) => { if (e.name === 'first-contentful-paint') S.fcp = Math.round(e.startTime); });

  obs('largest-contentful-paint', (e) => {
    S.lcp.push({ t: Math.round(e.startTime), renderTime: Math.round(e.renderTime || 0), loadTime: Math.round(e.loadTime || 0), size: e.size, url: (e.url || '').slice(-80), el: desc(e.element) });
  });

  obs('event', (e) => {
    if (!e.interactionId) return;
    const it = { t: Math.round(e.startTime), type: e.name, dur: Math.round(e.duration), inputDelay: Math.round(e.processingStart - e.startTime),
      processing: Math.round(e.processingEnd - e.processingStart), presentation: Math.round(e.startTime + e.duration - e.processingEnd), id: e.interactionId, target: desc(e.target) };
    S.events.push(it);
    if (!S.inp || it.dur > S.inp.dur) S.inp = it;
  }, { durationThreshold: 16 });

  obs('long-animation-frame', (e) => {
    S.loaf.push({ t: Math.round(e.startTime), dur: Math.round(e.duration), blocking: Math.round(e.blockingDuration),
      renderStart: e.renderStart ? Math.round(e.renderStart - e.startTime) : null,
      styleLayout: e.styleAndLayoutStart ? Math.round(e.startTime + e.duration - e.styleAndLayoutStart) : null,
      scripts: (e.scripts || []).map((s) => ({ src: (s.sourceURL || '').replace(/^https?:\/\//, '').split('?')[0].slice(0, 80), fn: (s.sourceFunctionName || '').slice(0, 40),
        invoker: (s.invoker || '').slice(0, 60), type: s.invokerType, dur: Math.round(s.duration), forced: Math.round(s.forcedStyleAndLayoutDuration || 0) }))
        .sort((a, b) => b.dur - a.dur).slice(0, 5) });
  });

  obs('longtask', (e) => {
    S.longtasks.push({ t: Math.round(e.startTime), dur: Math.round(e.duration), attr: (e.attribution || []).map((a) => a.containerSrc || a.containerName || a.name).join(',').slice(0, 80) });
  });

  S.summary = () => ({
    cls: Math.max(0, ...S.clsWindows.map((w) => w.value)), clsTotal: S.clsTotal, shifts: S.cls.length,
    // Sans aucun geste, un décalage écarté vient de l'émulation mobile (cadre redimensionné) : comparer à clsBrut.
    clsBrut: +S.cls.reduce((a, c) => a + c.value, 0).toFixed(4), fcp: S.fcp,
    ecartes: S.cls.filter((c) => c.input).map((c) => ({ value: c.value, t: c.t, apresFcp: S.fcp === null ? null : c.t - S.fcp })),
    biggestShifts: S.cls.filter((c) => !c.input).sort((a, b) => b.value - a.value).slice(0, 5),
    lcp: S.lcp[S.lcp.length - 1] || null, inp: S.inp, interactions: S.events.length,
    loafTotalBlocking: S.loaf.reduce((a, l) => a + l.blocking, 0), worstLoaf: S.loaf.slice().sort((a, b) => b.dur - a.dur).slice(0, 5),
    longtasks: S.longtasks.length, err: S.err,
  });
  window.__cwv = S;
  sync();
})();
