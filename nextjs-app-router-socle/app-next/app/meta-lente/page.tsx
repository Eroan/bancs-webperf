import { Suspense } from "react";
import { connection } from "next/server";
import type { Metadata } from "next";
export async function generateMetadata(): Promise<Metadata> {
  await connection();
  await new Promise((r) => setTimeout(r, 1500));
  return { title: "Titre calculé à la requête" };
}
async function Lent() {
  await connection();
  await new Promise((r) => setTimeout(r, 3000));
  return <p id="lent">Contenu rendu à la requête, après 3 s.</p>;
}
export default function Page() {
  return (
    <main>
      <h1>meta-lente</h1>
      <p>Coquille statique.</p>
      <Suspense fallback={<p>Chargement…</p>}>
        <Lent />
      </Suspense>
    </main>
  );
}
