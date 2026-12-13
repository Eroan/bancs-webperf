import { marked } from "marked";
import { markdown } from "../lib/contenu";
export default function Page() {
  return <main><h1>serveur</h1><article dangerouslySetInnerHTML={{ __html: marked.parse(markdown, { async: false }) as string }} /></main>;
}
