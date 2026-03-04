import type { Config } from 'tailwindcss'

const config: Config = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        flamingo: {
          primary:    '#A32121',
          accent:     '#45523E',
          background: '#FCFBF6',
          text:       '#45523E',
          link:       '#45523E',
          cream:      '#F5F0E8',
          tan:        '#D4C5A9',
        },
      },
      fontFamily: {
        heading: ['Exposure', 'Georgia', 'serif'],
        body:    ['Maison Neue', 'Helvetica', 'Arial', 'sans-serif'],
        sans:    ['Maison Neue', 'Helvetica', 'Arial', 'sans-serif'],
      },
      fontSize: {
        'display': ['clamp(2.5rem, 6vw, 5rem)', { lineHeight: '1.05', letterSpacing: '-0.02em' }],
        'h1':      ['2.25rem', { lineHeight: '1.1', letterSpacing: '-0.01em' }],
        'h2':      ['1.5rem',  { lineHeight: '1.2' }],
        'h3':      ['1.125rem',{ lineHeight: '1.3' }],
        'label':   ['0.6875rem',{ lineHeight: '1.4', letterSpacing: '0.12em' }],
        'body':    ['1.1875rem',{ lineHeight: '1.6' }],
        'sm':      ['0.875rem', { lineHeight: '1.5' }],
      },
      spacing: {
        '1':  '4px',
        '2':  '8px',
        '3':  '12px',
        '4':  '16px',
        '6':  '24px',
        '8':  '32px',
        '12': '48px',
        '16': '64px',
        '20': '80px',
        '24': '96px',
        '32': '128px',
      },
      borderRadius: {
        DEFAULT: '10px',
        sm:      '6px',
        lg:      '16px',
        full:    '9999px',
      },
      maxWidth: {
        'content': '1280px',
        'prose':   '720px',
      },
    },
  },
  plugins: [],
}

export default config
