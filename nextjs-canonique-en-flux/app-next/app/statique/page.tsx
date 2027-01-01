import type { Metadata } from "next";
export const metadata: Metadata = { title: "TITRE-BANC", description: "DESC-BANC", robots: { index: false }, alternates: { canonical: "https://exemple.com/canonique-banc" } };
export default function Page() { return (<main><h1>statique</h1></main>); }
