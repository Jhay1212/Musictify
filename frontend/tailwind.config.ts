export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}"
    ],
    theme: {
        extend: {
            colors: {
                bg: {
                    main: '#05070F',
                    surface: '#0B1020',
                    elevated: '#111827',
                },
                neon: {
                    blue: '#00E5FF',
                    blueSoft: '#38BDF8',
                    blueDark: '#0284C7',
                    purple: '#7C3AED',
                    pink: '#EC4899',
                },
            },
        },
    },
    plugins: [],
}
