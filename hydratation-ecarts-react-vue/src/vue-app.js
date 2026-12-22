import { h, ref, createSSRApp, defineComponent, onMounted } from 'vue';
const cote = () => typeof window === 'undefined' ? 'serveur' : 'client';
export const creer = (cas, n) => createSSRApp(defineComponent({ setup() {
  const c = ref(0); onMounted(() => { if (typeof window !== 'undefined') window.__fin = performance.now(); });
  return () => h('main', { id: 'm' }, [ h('h1', { id: 't' }, 'Titre'),
    h('ul', { id: 'liste' }, Array.from({ length: n }, (_, i) => h('li', { class: 'l', key: i }, [h('a', { href: '#' + i }, 'Produit ' + i)]))),
    h('button', { id: 'b', onClick: () => c.value++ }, String(c.value)),
    cas === 'attribut' ? h('p', { id: 'e', class: 'c-' + cote(), 'data-x': cote() }, 'fixe')
      : cas === 'supprime' ? h('p', { id: 'e', 'data-allow-mismatch': 'text' }, cote())
      : cas === 'structure' ? (cote() === 'serveur' ? h('p', { id: 'e' }, 'serveur') : h('section', { id: 'e' }, 'client'))
      : h('p', { id: 'e' }, cas === 'temoin' ? 'fixe' : cote()) ]);
} }));
