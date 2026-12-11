// Conteneurs GTM minimaux, au format compilé lu dans un gtm.js réel (macros, tags, predicates, rules),
// injectés à la place de data.resource dans le gtm.js récupéré par vendor/recuperer.sh.
// Formes relevées dans GTM-PZ7GMV9 le 2026-12-11 : __jsm {vtp_javascript:["template","(function(){…})();"]},
// __html {vtp_html: [...] , once_per_event, tag_id}, __cl {tag_id}, __v {vtp_name, vtp_dataLayerVersion:2},
// prédicats {_eq|_re, arg0:["macro",n], arg1}, règles [["if",p…],["add",t…]], prédicat d'événement en premier.
import fs from 'node:fs';

export const GTM_SRC = fs.readFileSync(new URL('./vendor/tiers/gtm.js', import.meta.url), 'utf8');

// Variable « JavaScript personnalisée » qui compte ses exécutions dans window.__n[nom].
// corps : instructions exécutées avant le return (travail de la variable).
export const jsm = (nom, corps = '', retour = "'ok'") => ({
  function: '__jsm',
  vtp_javascript: ['template', `(function(){window.__n=window.__n||{};window.__n.${nom}=(window.__n.${nom}||0)+1;${corps}return ${retour};})();`],
});
const evt = { function: '__e' };                         // macro 0 : nom de l'événement
const esc = m => ['escape', ['macro', m], 8, 16];        // référence {{var}} dans un script de balise HTML
const html = (code, id) => ({ function: '__html', once_per_event: true, vtp_html: code,
  vtp_supportDocumentWrite: false, vtp_enableIframeMode: false, vtp_enableEditJsMacroBehavior: false, tag_id: id });
const eq = (m, v) => ({ function: '_eq', arg0: ['macro', m], arg1: v });

// Corps des variables du billet et d'une variable qui lit la page.
export const WEBVIEW = "var r=!!(window.AnalyticsWebInterface||window.MobileNativeAnalyticsInterface||(window.webkit&&window.webkit.messageHandlers&&window.webkit.messageHandlers.firebase));";
export const LIT_PAGE = "var l=document.querySelectorAll('#liens a'),t=0;for(var i=0;i<l.length;i++){t+=l[i].textContent.length;}";

// ---------- Partie A : comptes d'exécution (sans bridage) ----------
export const COMPTES = {
  // A1 : balise HTML personnalisée qui cite trois fois la même variable (forme d'origine du billet).
  'A1-html-3-citations': { version: '1', macros: [evt, jsm('A')],
    tags: [html(['template', '<script type="text/gtmscript">window.__lu=[', esc(1), ',', esc(1), ',', esc(1), '];</script>'], 1)],
    predicates: [eq(0, 'gtm.js')], rules: [[['if', 0], ['add', 0]]] },
  // A2 : même balise réécrite comme le propose le billet (variable lue une fois dans une variable locale).
  'A2-html-1-citation': { version: '1', macros: [evt, jsm('A')],
    tags: [html(['template', '<script type="text/gtmscript">var v=', esc(1), ';window.__lu=[v,v,v];</script>'], 1)],
    predicates: [eq(0, 'gtm.js')], rules: [[['if', 0], ['add', 0]]] },
  // A3 : une variable dans la condition de 10 déclencheurs (10 balises) sur gtm.js.
  'A3-10-declencheurs': (() => { const r = { version: '1', macros: [evt, jsm('B')], tags: [], predicates: [eq(0, 'gtm.js')], rules: [] };
    for (let i = 1; i <= 10; i++) { r.tags.push(html('<script type="text/gtmscript">window.__t=(window.__t||0)+1;</script>', i)); r.predicates.push(eq(1, 'ok')); r.rules.push([['if', 0, i], ['add', i - 1]]); }
    return r; })(),
  // A4 : variable citée nulle part, une balise sur gtm.js (le conteneur n'est pas vide).
  'A4-non-citee': { version: '1', macros: [evt, jsm('C')],
    tags: [html('<script type="text/gtmscript">window.__t=(window.__t||0)+1;</script>', 1)],
    predicates: [eq(0, 'gtm.js')], rules: [[['if', 0], ['add', 0]]] },
  // A5 : variable dans la condition d'un déclencheur d'événement personnalisé « e1 ».
  'A5-declencheur-e1': { version: '1', macros: [evt, jsm('D')],
    tags: [html('<script type="text/gtmscript">window.__t=(window.__t||0)+1;</script>', 1)],
    predicates: [eq(0, 'e1'), eq(1, 'ok')], rules: [[['if', 0, 1], ['add', 0]]] },
  // A6 : variable dans la condition d'un déclencheur « tous les événements » (événement personnalisé, regex .*).
  'A6-tous-evenements': { version: '1', macros: [evt, jsm('E')],
    tags: [html(['template', '<script type="text/gtmscript">window.__t=(window.__t||0)+1;(window.__ev=window.__ev||[]).push(', esc(0), ');</script>'], 1)],
    predicates: [{ function: '_re', arg0: ['macro', 0], arg1: '.*' }, eq(1, 'ok')], rules: [[['if', 0, 1], ['add', 0]]] },
};

// ---------- Partie B : démarrage et clic (bridé) ----------
// 10 déclencheurs de clic (événement gtm.click) dont la condition porte sur la variable m et reste FAUSSE :
// aucune balise ne part, seul le coût d'évaluation des déclencheurs est mesuré.
function clic10(variable) {
  const r = { version: '1', macros: [evt, variable], tags: [{ function: '__cl', tag_id: 100 }], predicates: [eq(0, 'gtm.js'), eq(0, 'gtm.click')], rules: [[['if', 0], ['add', 0]]] };
  for (let i = 1; i <= 10; i++) { r.tags.push(html('<script type="text/gtmscript">window.__t=(window.__t||0)+1;</script>', i)); r.predicates.push(eq(1, 'jamais')); r.rules.push([['if', 1, r.predicates.length - 1], ['add', i]]); }
  return r;
}
export const VARIANTES = {
  'sans-gtm': null,                                                    // témoin : page sans gtm.js
  'gtm-vide': { version: '1', macros: [evt], tags: [], predicates: [], rules: [] },
  'gtm-ecouteur': { version: '1', macros: [evt], tags: [{ function: '__cl', tag_id: 100 }], predicates: [eq(0, 'gtm.js')], rules: [[['if', 0], ['add', 0]]] },
  'gtm-10-webview': clic10(jsm('W', WEBVIEW, 'r')),
  'gtm-10-lit-page': clic10(jsm('P', LIT_PAGE, 't')),
  'gtm-10-datalayer': clic10({ function: '__v', vtp_dataLayerVersion: 2, vtp_setDefaultValue: false, vtp_name: 'isWebView' }),
  'gtm-reel': 'reel',                                                  // configuration d'origine du conteneur
};
// Exécutions attendues de la variable de la variante par clic (contrôle de complétude).
export const ATTENDU_PAR_CLIC = { 'gtm-10-webview': ['W', 10], 'gtm-10-lit-page': ['P', 10] };

export function gtmJs(resource) {
  if (resource === 'reel') return GTM_SRC;
  const i = GTM_SRC.indexOf('var l,aa=');
  if (i < 0) throw new Error("point d'insertion absent");
  return GTM_SRC.slice(0, i) + 'data.resource=' + JSON.stringify(resource) + ';\n' + GTM_SRC.slice(i);
}

// Page : snippet officiel de GTM en tête (async), 1 000 liens, un bouton d'action, un bouton témoin.
export function page({ gtm = true, liens = 1000 } = {}) {
  const l = Array.from({ length: liens }, (_, i) => `<li><a href="#p${i}">Produit ${i}</a></li>`).join('');
  return `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>banc gtm</title>
<script>window.dataLayer=window.dataLayer||[];window.dataLayer.push({isWebView:false});</script>
${gtm ? `<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);})(window,document,'script','dataLayer','GTM-PZ7GMV9');</script>` : ''}
<style>body{font:16px sans-serif;margin:20px}button{font-size:20px;padding:12px 20px;margin:8px}#liens{columns:6;font-size:12px}</style>
</head><body>
<button id="action" type="button">Action</button><button id="temoin" type="button">Témoin</button><span id="etat">0</span>
<ul id="liens">${l}</ul>
<script>
document.getElementById('action').addEventListener('click',function(){var e=document.getElementById('etat');e.textContent=String(+e.textContent+1);});
document.getElementById('temoin').addEventListener('click',function(){var t=performance.now();while(performance.now()-t<50){}document.getElementById('etat').textContent='t';});
</script>
</body></html>`;
}
