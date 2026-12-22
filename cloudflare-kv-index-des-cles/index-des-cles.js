// Index des clés existantes d'un espace Workers KV : une clé absente n'est plus lue, donc plus facturée.
// Écriture (tâche de synchronisation) : await kv.put(CLE_INDEX, construireIndex(cles));
// Lecture (Worker)                    : const lire = creerLecteur(); … await lire(env.ESPACE, cle, ctx);
export const CLE_INDEX = '__index-des-cles';
const MAGIE = 0x31584449, ENTETE = 20;

function empreintes(cle) {
  let a = 0xdeadbeef, b = 0x41c6ce57;
  for (let i = 0; i < cle.length; i++) {
    const c = cle.charCodeAt(i);
    a = Math.imul(a ^ c, 2654435761);
    b = Math.imul(b ^ c, 1597334677);
  }
  a = Math.imul(a ^ (a >>> 16), 2246822507) ^ Math.imul(b ^ (b >>> 13), 3266489909);
  b = Math.imul(b ^ (b >>> 16), 2246822507) ^ Math.imul(a ^ (a >>> 13), 3266489909);
  return [a >>> 0, (b | 1) >>> 0]; // non signés : une position négative serait ignorée sans erreur
}

// Filtre de Bloom : jamais de faux « absent » pour une clé de la liste, `fauxPositifs` de faux « présent ».
export function construireIndex(cles, { fauxPositifs = 0.01, maintenant = Date.now() } = {}) {
  const n = Math.max(1, cles.length);
  const bits = Math.ceil((-n * Math.log(fauxPositifs)) / Math.LN2 ** 2 / 8) * 8;
  const k = Math.max(1, Math.round((bits / n) * Math.LN2));
  const tampon = new ArrayBuffer(ENTETE + bits / 8);
  const vue = new DataView(tampon), octets = new Uint8Array(tampon, ENTETE);
  [MAGIE, k, bits, cles.length, Math.floor(maintenant / 1000)].forEach((v, i) => vue.setUint32(i * 4, v, true));
  for (const cle of cles) {
    const [a, b] = empreintes(cle);
    for (let i = 0; i < k; i++) { const p = (a + i * b) % bits; octets[p >>> 3] |= 1 << (p & 7); }
  }
  // Une clé de la liste refusée par le filtre deviendrait une page absente : l'index n'est pas publié.
  const { contient } = lireIndex(tampon);
  if (!cles.every(contient)) throw new Error('index incohérent : une clé de la liste est refusée');
  return tampon;
}

export function lireIndex(tampon) {
  if (!tampon || tampon.byteLength < ENTETE) return null;
  const vue = new DataView(tampon);
  const [magie, k, bits, nombre, creeA] = [0, 4, 8, 12, 16].map((o) => vue.getUint32(o, true));
  if (magie !== MAGIE || tampon.byteLength !== ENTETE + bits / 8) return null; // tronqué ou autre format
  const octets = new Uint8Array(tampon, ENTETE);
  return {
    nombre, creeA,
    contient(cle) {
      const [a, b] = empreintes(cle);
      for (let i = 0; i < k; i++) { const p = (a + i * b) % bits; if (!(octets[p >>> 3] & (1 << (p & 7)))) return false; }
      return true;
    },
  };
}

// Une instance par espace, créée au niveau du module : l'index vit dans la mémoire de l'isolat.
export function creerLecteur({ rafraichir = 60, ageMax = 86400 } = {}) {
  let index = null, prochain = 0;
  return async function lire(kv, cle, ctx, options) {
    const t = Date.now();
    if (t >= prochain) {
      prochain = t + rafraichir * 1000; // posé avant l'attente : une seule requête recharge
      ctx.waitUntil(kv.get(CLE_INDEX, { type: 'arrayBuffer' }).then((b) => { index = lireIndex(b); }, () => {}));
    }
    // Index pas encore chargé, illisible ou trop ancien : lecture ordinaire.
    if (index && t / 1000 - index.creeA < ageMax && !index.contient(cle)) return null;
    return kv.get(cle, options);
  };
}
