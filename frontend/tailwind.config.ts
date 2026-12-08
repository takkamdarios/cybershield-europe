import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./src/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: {
    extend: {
      colors: {
        navy: {
          950: "#0B1220",
          900: "#111827",
          800: "#1A2332",
          700: "#243044",
        },
        surface: {
          DEFAULT: "#151D2B",
          raised: "#1C2636",
          border: "#2A3648",
        },
        accent: {
          DEFAULT: "#3B82F6",
          soft: "#1E3A5F",
        },
        healthy: "#22C55E",
        warning: "#F59E0B",
        critical: "#EF4444",
      },
      fontFamily: {
        sans: ["Source Sans 3", "Segoe UI", "Helvetica Neue", "sans-serif"],
        display: ["IBM Plex Sans", "Trebuchet MS", "Segoe UI", "sans-serif"],
      },
      boxShadow: {
        panel: "0 1px 0 rgba(255,255,255,0.04) inset, 0 12px 40px rgba(0,0,0,0.35)",
      },
    },
  },
  plugins: [],
};

export default config;
