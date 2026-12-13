"use client";
import { useEffect, useState } from "react";
export default function Compteur({ libelle }: { libelle: string }) {
  const [n, setN] = useState(0);
  useEffect(() => {
    (window as any).__hydrate = Math.round(performance.now());
  }, []);
  return <button onClick={() => setN(n + 1)}>{libelle} : {n}</button>;
}
