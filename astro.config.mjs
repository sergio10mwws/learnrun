// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// Para GitHub Pages añade: site: 'https://TU-USUARIO.github.io', base: '/NOMBRE-DEL-REPO'
export default defineConfig({
	integrations: [
		starlight({
			title: 'Entrenar para correr',
			description: 'Reflexiones sobre entrenamiento en corredores: hábito, progresión, recuperación, nutrición, lesiones y mente.',
			defaultLocale: 'root',
			locales: { root: { label: 'Español', lang: 'es' } },
			customCss: ['./src/styles/custom.css'],
			sidebar: [{ label: 'Capítulos', items: [{ autogenerate: { directory: 'capitulos' } }] }],
		}),
	],
});
