import type { NextConfig } from "next";
// Liste par défaut de Next.js 16.5.3 (packages/next/src/shared/lib/router/utils/html-bots.ts), complétée de Googlebot.
const COMPLETE =
  /Googlebot|[\w-]-Google|Google-[\w-]|Chrome-Lighthouse|Slurp|DuckDuckBot|baiduspider|yandex|sogou|bitlybot|tumblr|vkShare|quora link preview|redditbot|ia_archiver|Bingbot|BingPreview|applebot|facebookexternalhit|facebookcatalog|Twitterbot|LinkedInBot|Slackbot|Discordbot|WhatsApp|SkypeUriPreview|Yeti|googleweblight/i;
const bots = process.env.BOTS ?? "defaut";
const cc = process.env.CC === "1";
const nextConfig: NextConfig = {
  distDir: `.next-${cc ? 1 : 0}-${bots}`,
  cacheComponents: cc,
  typescript: { ignoreBuildErrors: true }, // types générés des constructions à trois pages relus par celles à deux
  ...(bots === "remplace" ? { htmlLimitedBots: /Googlebot/ } : {}),
  ...(bots === "complete" ? { htmlLimitedBots: COMPLETE } : {}),
};
export default nextConfig;
