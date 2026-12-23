import Script from "next/script";
export const metadata = { title: "banc" };
export default function L({ children }: { children: React.ReactNode }) {
  return <html lang="fr"><body>{children}<Script src="/ext-avant.js" strategy="beforeInteractive" /></body></html>;
}
