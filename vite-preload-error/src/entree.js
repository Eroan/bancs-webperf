const mode = new URLSearchParams(location.search).get('mode');
window.__evenements = [];
addEventListener('vite:preloadError', (e) => __evenements.push(String(e.payload)));
if (mode === 'naif') addEventListener('vite:preloadError', () => location.reload());
if (mode === 'annule') addEventListener('vite:preloadError', (e) => e.preventDefault());
if (mode === 'borne') await import('../extrait.js');
window.charger = async () => { try { const m = await import('./panier.js'); return m ? m.ouvrir() : 'module ' + m; } catch (e) { return 'rejet ' + e.name + ' : ' + e.message; } };
window.chaine = () => import('./panier.js').then((m) => m.ouvrir(), (e) => 'repli local ' + e.name);   // Vite déplace ce then dans son préchargeur
if (mode === 'naif' || mode === 'borne') window.__resultat = await charger();
