import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./lib/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        low: "#22c55e",
        medium: "#eab308",
        high: "#f97316",
        critical: "#ef4444",
      },
      boxShadow: {
        panel: "0 20px 45px -24px rgba(0, 0, 0, 0.35)",
      },
      fontFamily: {
        sans: ["Space Grotesk", "ui-sans-serif", "system-ui"],
      },
    },
  },
  plugins: [],
};

export default config;
