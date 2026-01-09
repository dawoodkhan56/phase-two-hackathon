/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx,mdx}",
    "./pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        // Base theme colors using CSS variables
        primary: 'var(--color-primary)',
        secondary: 'var(--color-secondary)',
        surface: 'var(--color-surface)',
        background: 'var(--color-background)',
        accent: 'var(--color-accent)',
        // Neon theme colors
        neon: {
          blue: '#00f0ff',
          pink: '#ff00cc',
          purple: '#9d00ff',
          green: '#00ff9d',
          yellow: '#fff000',
          orange: '#ff9d00',
        },
        // Dark theme (fallback values)
        dark: {
          background: '#0a0a0a',
          surface: '#121212',
          primary: '#ffffff',
          secondary: '#aaaaaa',
        },
        // Light theme (fallback values)
        light: {
          background: '#ffffff',
          surface: '#f5f5f5',
          primary: '#0a0a0a',
          secondary: '#555555',
        }
      },
      boxShadow: {
        neon: '0 0 8px rgba(0, 240, 255, 0.7), 0 0 16px rgba(0, 240, 255, 0.4)',
        'neon-blue': '0 0 8px rgba(0, 240, 255, 0.7), 0 0 16px rgba(0, 240, 255, 0.4)',
        'neon-pink': '0 0 8px rgba(255, 0, 204, 0.7), 0 0 16px rgba(255, 0, 204, 0.4)',
        'neon-purple': '0 0 8px rgba(157, 0, 255, 0.7), 0 0 16px rgba(157, 0, 255, 0.4)',
      },
      animation: {
        'pulse-neon': 'pulse-neon 2s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'glow-neon': 'glow-neon 1.5s ease-in-out infinite alternate',
      },
      keyframes: {
        'pulse-neon': {
          '0%, 100%': { boxShadow: '0 0 0 0 rgba(0, 240, 255, 0.7)' },
          '50%': { boxShadow: '0 0 0 8px rgba(0, 240, 255, 0)' },
        },
        'glow-neon': {
          '0%': { textShadow: '0 0 5px currentColor, 0 0 10px currentColor' },
          '100%': { textShadow: '0 0 10px currentColor, 0 0 20px currentColor' },
        },
      },
    },
  },
  plugins: [],
  darkMode: 'class', // Enable dark mode with 'dark' class
};