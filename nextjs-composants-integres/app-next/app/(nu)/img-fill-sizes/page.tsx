import Image from "next/image";
import hero from "../../../hero.jpg";
export default function P() { return <main><h1>img-fill-sizes</h1><div style={{ position: "relative", width: 600, height: 300 }}><Image src={hero} alt="visuel" fill sizes="50vw" /></div></main>; }
