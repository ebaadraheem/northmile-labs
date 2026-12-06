import type { NextConfig } from "next";

// Static export: the whole site is plain files, hosted on Cloudflare Pages.
// Security headers live in public/_headers (Cloudflare reads that file).
const nextConfig: NextConfig = {
  output: "export",
  reactStrictMode: true,
  poweredByHeader: false,
  images: { unoptimized: true },
};

export default nextConfig;
