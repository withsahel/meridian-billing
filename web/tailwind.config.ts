import type { Config } from "tailwindcss";

const config: Config = {
  content: ["./app/**/*.{js,ts,jsx,tsx,mdx}", "./components/**/*.{js,ts,jsx,tsx,mdx}"],
  theme: {
    extend: {
      fontFamily: {
        sans: ["var(--font-geist-sans)", "system-ui", "sans-serif"],
        mono: ["var(--font-geist-mono)", "ui-monospace", "monospace"],
      },
      keyframes: {
        /* Two identical rows + uniform gap-8: -50% lands mid-gap; subtract half a gap for a seamless loop. */
        "logo-marquee": {
          "0%": { transform: "translateX(0)" },
          "100%": {
            transform: "translateX(calc(-50% - 0.5 * theme(spacing.8)))",
          },
        },
      },
      animation: {
        "logo-marquee": "logo-marquee 45s linear infinite",
      },
      colors: {
        meridian: {
          50: "#f4f9f7",
          100: "#dceee8",
          200: "#b8dcd0",
          300: "#8ac4b0",
          400: "#5aa88d",
          500: "#3d8b72",
          600: "#2f6f5b",
          700: "#27594a",
          800: "#21463d",
          900: "#1d3a34",
          950: "#0f211e",
        },
      },
    },
  },
  plugins: [],
};

export default config;
