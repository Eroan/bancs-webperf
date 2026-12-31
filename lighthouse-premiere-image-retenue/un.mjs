// Un passage Lighthouse : node un.mjs <url> <chemin de Chrome> <122|123>. Une ligne JSON sur la sortie.
// Lighthouse 13.6.0 dans tous les cas (même calcul du score) ; seul change le lanceur, donc ses drapeaux par défaut.
import lighthouse from 'lighthouse';
import * as l122 from 'chrome-launcher';
import * as l123 from 'launcher123';
const [url, chromePath, lanceur] = process.argv.slice(2);
const L = { 122: l122, 123: l123 }[lanceur]; if (!L) throw new Error('lanceur 122 ou 123');
const coupe = L.Launcher.defaultFlags().some(f => f.startsWith('--disable-features=') && f.includes('RenderDocument'));
if (coupe !== (lanceur === '122')) throw new Error('drapeaux du lanceur inattendus');
const chrome = await L.launch({ chromePath, chromeFlags: ['--headless=new'], logLevel: 'silent' });
try {
  const r = (await lighthouse(url, { port: chrome.port, logLevel: 'silent', onlyCategories: ['performance'] })).lhr;
  if (r.runtimeError) throw new Error(r.runtimeError.message);
  const m = r.audits.metrics.details.items[0], a = r.audits;
  const v = await (await fetch(`http://127.0.0.1:${chrome.port}/json/version`)).json();
  console.log(JSON.stringify({ lh: r.lighthouseVersion, chrome: v.Browser, renderDocumentCoupe: coupe, score: Math.round(r.categories.performance.score * 100),
    fcp: Math.round(a['first-contentful-paint'].numericValue), lcp: Math.round(a['largest-contentful-paint'].numericValue),
    ofp: m.observedFirstPaint, ofcp: m.observedFirstContentfulPaint, olcp: m.observedLargestContentfulPaint, oload: m.observedLoad, odcl: m.observedDomContentLoaded }));
} finally { await chrome.kill(); }
