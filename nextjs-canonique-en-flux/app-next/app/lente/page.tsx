import { Suspense } from "react";
import { connection } from "next/server";
import type { Metadata } from "next";
export async function generateMetadata(): Promise<Metadata> {
  await connection();
  await new Promise((r) => setTimeout(r, 2000));
  return { title: "TITRE-BANC", description: "DESC-BANC", robots: { index: false }, alternates: { canonical: "https://exemple.com/canonique-banc" } };
}
async function Requete() { await connection(); return <p id="requete">Contenu rendu à la requête.</p>; }
export default function Page() {
  return (<main><h1>lente</h1><Suspense fallback={<p>Chargement</p>}><Requete /></Suspense></main>);
}
