import Image from "next/image";
import hero from "../lib/hero.jpg";
export default function Page() {
  return (
    <main>
      <h1>image</h1>
      <Image src={hero} alt="Visuel principal" preload sizes="(max-width: 768px) 100vw, 50vw" />
      <div style={{ height: 2000 }} />
      <Image src={hero} alt="Visuel secondaire" width={600} />
    </main>
  );
}
