import { hydrateRoot } from 'react-dom/client';
import { useEffect } from 'react';
import { App } from './react-app.jsx';
const { cas, n } = window.__p; window.__err = [];
function Fin({ children }) { useEffect(() => { window.__fin = performance.now(); }, []); return children; }
window.__t0 = performance.now();
hydrateRoot(document.getElementById('r'), <Fin><App cas={cas} n={n} /></Fin>, { onRecoverableError: (e) => window.__err.push(String(e.message).slice(0, 160)) });
