import MarkdownClient from "../lib/MarkdownClient";
import { markdown } from "../lib/contenu";
export default function Page() {
  return <main><h1>client</h1><MarkdownClient source={markdown} /></main>;
}
