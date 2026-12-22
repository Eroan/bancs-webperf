import { Suspense, useState } from 'react';
const cote = () => typeof window === 'undefined' ? 'serveur' : 'client';
const Liste = ({ n }) => <ul id="liste">{Array.from({ length: n }, (_, i) => <li key={i} className="l"><a href={'#' + i}>Produit {i}</a></li>)}</ul>;
function Bouton() { const [n, s] = useState(0); return <button id="b" onClick={() => s(n + 1)}>{n}</button>; }
export function App({ cas, n }) {
  const texte = <p id="e">{cas === 'temoin' || cas === 'attribut' ? 'fixe' : cote()}</p>;
  return <main id="m">
    <h1 id="t">Titre</h1><Liste n={n} /><Bouton />
    {cas === 'suspense' ? <Suspense fallback={null}><section id="s">{texte}</section></Suspense>
      : cas === 'supprime' ? <p id="e" suppressHydrationWarning>{cote()}</p>
      : cas === 'attribut' ? <p id="e" className={'c-' + cote()} data-x={cote()}>fixe</p>
      : texte}
  </main>;
}
