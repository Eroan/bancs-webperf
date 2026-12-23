import Script from "next/script";
export default function P() { return <main><h1>script-repos</h1><Script src="/ext-repos.js" strategy="lazyOnload" /></main>; }
