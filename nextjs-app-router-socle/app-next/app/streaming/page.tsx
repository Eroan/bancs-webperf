import { Suspense } from "react";
import { connection } from "next/server";
async function Lent() {
  await connection();
  await new Promise((r) => setTimeout(r, 1500));
  return <p id="lent">Contenu rendu à la requête, après 1,5 s.</p>;
}
export default function Page() {
  return (
    <main>
      <h1>streaming</h1>
      <p>Coquille statique.</p>
      <Suspense fallback={<p>Chargement…</p>}>
        <Lent />
      </Suspense>
    </main>
  );
}
