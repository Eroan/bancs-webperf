import Image from "next/image";
import hero from "../../../hero.jpg";
export default function P() { return <main><h1>img-sizes</h1><div style={{ position: "relative", width: 600, height: 300 }}><Image src={hero} alt="visuel" width={1200} height={600} sizes="(max-width: 768px) 100vw, 50vw" /></div></main>; }
