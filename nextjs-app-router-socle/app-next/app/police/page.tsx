import { Geist } from "next/font/google";
const geist = Geist({ subsets: ["latin"] });
export default function Page() {
  return <main className={geist.className}><h1>police</h1><p>Texte rendu dans la police Geist.</p></main>;
}
