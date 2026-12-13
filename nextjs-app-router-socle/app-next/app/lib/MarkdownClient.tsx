"use client";
import { marked } from "marked";
import { useEffect } from "react";
export default function MarkdownClient({ source }: { source: string }) {
  useEffect(() => {
    (window as any).__hydrate = Math.round(performance.now());
  }, []);
  return <article dangerouslySetInnerHTML={{ __html: marked.parse(source, { async: false }) as string }} />;
}
