import { articles } from "../lib/contenu";
export default function Page() {
  return <main><h1>props-serveur</h1><ul>{articles.map((a) => <li key={a.id}>{a.titre}</li>)}</ul></main>;
}
