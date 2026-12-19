import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Stops `next dev` from writing an AGENTS.md; CLAUDE.md is the only agent guide here.
  agentRules: false,
  experimental: { agentUpgrade: false },
  poweredByHeader: false,
  turbopack: { root: import.meta.dirname },
};

export default nextConfig;
