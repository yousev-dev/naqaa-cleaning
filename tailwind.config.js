/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./index.html', './*.html', './parts/*.html', './services/**/*.html', './districts/**/*.html'],
  theme: {
    extend: {
      colors: {
        ink: '#0e1b2c',
        ink2: '#5b6b80',
        brand: '#0b5fa5',
        branddark: '#094a80',
        branddeep: '#072f52',
        brandlight: '#edf3fa',
        sand: '#f6f9fc',
        amber: '#ef9f0f',
        amberdark: '#c97f04',
        wa: '#1faa53',
        wadark: '#178a43',
        line: '#e3e9f0',
      },
      fontFamily: { sans: ['Tajawal', 'system-ui', 'sans-serif'] },
      fontWeight: { 400: '400', 500: '500', 600: '600', 700: '700' },
      maxWidth: { page: '1220px' },
      boxShadow: {
        card: '0 1px 2px rgba(14,27,44,.05), 0 10px 26px -18px rgba(14,27,44,.35)',
        lift: '0 20px 48px -24px rgba(7,47,82,.45)',
        panel: '0 30px 70px -30px rgba(7,47,82,.55)',
      },
    },
  },
  plugins: [],
};
