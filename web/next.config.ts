import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true,
  // Hide the default Next.js dev indicator (bottom-left "N" badge) for a production-like demo.
  devIndicators: false,
};

export default nextConfig;
