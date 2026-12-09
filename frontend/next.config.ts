import type { NextConfig } from "next";
const config: NextConfig = { output: "export", poweredByHeader: false, productionBrowserSourceMaps: false, images: { unoptimized: true }, turbopack: { root: process.cwd() }, outputFileTracingRoot: process.cwd() };
export default config;
