import Image from "next/image";
import hero from "../../../hero.jpg";
export default function P() { return <main><h1>img-preload</h1><div style={{ position: "relative", width: 600, height: 300 }}><Image src={hero} alt="visuel" width={1200} height={600} preload /></div></main>; }
