/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                cream: '#FAF7F2',
                rust: {
                    DEFAULT: '#D85A26',
                    dark: '#B0461B',
                    light: '#F47D4C'
                }
            }
        },
    },
    plugins: [],
}
