import { creerLecteur, CLE_INDEX } from './index-des-cles.js';
const compte = { index: 0, cles: 0, vides: 0 };
const compter = (kv) => ({ async get(cle, o) { if (cle === CLE_INDEX) compte.index++; else compte.cles++; const v = await kv.get(cle, o); if (v === null && cle !== CLE_INDEX) compte.vides++; return v; } });
let lire, partagee;
export default {
  async fetch(requete, env, ctx) {
    const u = new URL(requete.url), cle = u.searchParams.get('cle');
    if (u.pathname === '/compte') return Response.json(compte);
    const kv = compter(env.ESPACE);
    if (u.pathname === '/direct') return Response.json({ v: await kv.get(cle) });
    if (u.pathname === '/partagee') { // variante : promesse de chargement partagée entre requêtes
      partagee ??= kv.get(CLE_INDEX, { type: 'arrayBuffer' });
      const b = await partagee; return Response.json({ octets: b ? b.byteLength : null });
    }
    lire ??= creerLecteur({ rafraichir: Number(env.RAFRAICHIR), ageMax: Number(env.AGE_MAX) });
    return Response.json({ v: await lire(kv, cle, ctx) });
  },
};
