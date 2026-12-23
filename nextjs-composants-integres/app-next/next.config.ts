import type { NextConfig } from "next";
// PARTIEL=0 : modèle précédent (ni Cache Components ni Partial Prefetching)
const partiel = process.env.PARTIEL !== "0";
const nextConfig: NextConfig = {
  distDir: partiel ? ".next-partiel" : ".next-ancien",
  ...(partiel ? { cacheComponents: true, partialPrefetching: true } : {}),
};
export default nextConfig;
