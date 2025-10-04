/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './templates/**/*.{html,js}',
    './templates/**/**/*.{html,js}',
    './videos/templates/**/*.{html,js}',
    './static/vendor/flowbite-pro/**/*.{js,css,html}',
    './node_modules/flowbite/**/*.js',
  ],
  theme: {
    extend: {
      colors: {
        surface: '#181818',
        background: '#0f0f0f',
      },
    },
  },
  plugins: [
    require('flowbite/plugin')
  ],
}

