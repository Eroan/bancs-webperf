"use client";
import { useEffect } from "react";
import type { Article } from "./contenu";
export default function ListeClient({ articles }: { articles: Article[] }) {
  useEffect(() => {
    (window as any).__hydrate = Math.round(performance.now());
  }, []);
  return <ul>{articles.map((a) => <li key={a.id}>{a.titre}</li>)}</ul>;
}
