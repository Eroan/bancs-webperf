import Link from "next/link";
export default function P() { return <main><h1>liens-false</h1><ul>{Array.from({ length: 20 }, (_, i) => <li key={i}><Link href={`/produit/${i + 1}`} prefetch={false}>Produit {i + 1}</Link></li>)}</ul></main>; }
