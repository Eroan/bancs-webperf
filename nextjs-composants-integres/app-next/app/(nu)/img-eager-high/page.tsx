import Image from "next/image";
import hero from "../../../hero.jpg";
export default function P() { return <main><h1>img-eager-high</h1><div style={{ position: "relative", width: 600, height: 300 }}><Image src={hero} alt="visuel" width={1200} height={600} loading="eager" fetchPriority="high" /></div></main>; }
