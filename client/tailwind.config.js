/** @type {import('tailwindcss').Config} */
export default {
  darkMode: "class", // ← THIS IS MANDATORY
  content: [
    "./index.html",
    "./src/**/*.{js,jsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: "#E95918",
      },
    },
  },
  plugins: [],
};
