import Link from "next/link";
const pages = ["statique", "ilot", "serveur", "client", "props-serveur", "props-client", "image", "police", "streaming"];
export default function Accueil() {
  return (
    <ul>
      {pages.map((p) => (
        <li key={p}><Link href={`/${p}`}>{p}</Link></li>
      ))}
    </ul>
  );
}
