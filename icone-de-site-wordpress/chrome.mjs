import {createRequire} from 'module'; const {chromium} = createRequire(process.env.PW || process.cwd() + '/')('playwright');
const b = await chromium.launch({channel: 'chrome'}); const c = await b.newContext(); const p = await c.newPage(); const cdp = await c.newCDPSession(p); const l = [];
await cdp.send('Network.enable'); cdp.on('Network.requestWillBeSent', e => l.push(e.request.url)); c.on('request', r => l.push(r.url()));
await p.goto(process.argv[2]); await p.waitForTimeout(3000); console.log('Chrome', b.version(), 'demandes CDP :', [...new Set(l)].filter(u => /icon|ico$|logo/.test(u)).join(' ') || '(aucune vue)'); await b.close();
