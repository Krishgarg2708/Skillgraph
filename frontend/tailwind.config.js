/** @type {import('tailwindcss').Config} */
const v = (name) => `rgb(var(--${name}) / <alpha-value>)`;
export default {
  darkMode: "class",
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        bg: v("bg"), surface: v("surface"), raised: v("raised"), line: v("line"), ink: v("ink"), muted: v("muted"), faint: v("faint"),
        accent: v("accent"), "accent-ink": v("accent-ink"), info: v("info"), warn: v("warn"), danger: v("danger"), ok: v("ok"),
      },
      fontFamily: {
        sans: ['"Geist Variable"', "system-ui", "sans-serif"],
        serif: ['"Instrument Serif"', "Georgia", "serif"],
        mono: ['"Geist Mono Variable"', "ui-monospace", "monospace"],
      },
      fontSize: { "2xs": ["0.6875rem", "1rem"] },
      borderRadius: { lg: "10px", md: "7px", sm: "5px" },
      keyframes: { pulse2: { "0%,100%": { opacity: 0.45 }, "50%": { opacity: 1 } } },
      animation: { pulse2: "pulse2 1.6s ease-in-out infinite" },
    },
  },
  plugins: [],
};
