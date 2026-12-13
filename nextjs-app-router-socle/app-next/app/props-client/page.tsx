import ListeClient from "../lib/ListeClient";
import { articles } from "../lib/contenu";
export default function Page() {
  return <main><h1>props-client</h1><ListeClient articles={articles} /></main>;
}
