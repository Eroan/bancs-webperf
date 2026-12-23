import { Suspense } from "react";
import { lire } from "../../../lire";
async function Fiche({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const p = await lire(id);
  return <section><h2>{p.nom}</h2><p>{p.texte}</p></section>;
}
export default function P({ params }: { params: Promise<{ id: string }> }) {
  return <main><h1>Fiche produit</h1><Suspense fallback={<p>Chargement</p>}><Fiche params={params} /></Suspense></main>;
}
