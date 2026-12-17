# Entrenar para correr

Web-libro hecha con Astro Starlight. Cada capítulo es un archivo Markdown en `src/content/docs/capitulos/`.

## Primeros pasos
1. Instala Node.js 20 o superior.
2. `npm install`
3. `npm run dev` y abre http://localhost:4321

## Importar el documento de reflexiones
1. Descarga el documento como Markdown y guárdalo como `reflexiones.md` en esta carpeta.
2. `python3 scripts/dividir.py reflexiones.md --limpiar`

Se crea un capítulo por cada título `##`. Puedes editar los archivos a mano después.

## Añadir una reflexión nueva
Crea un archivo `NN-titulo.md` en `src/content/docs/capitulos/` con este encabezado:

    ---
    title: Título del capítulo
    ---

El número del nombre fija el orden en el índice lateral.

## Fichas interactivas
Los capítulos `.mdx` pueden usar componentes. Ejemplo en `capitulos/00-umbrales.mdx` con `src/components/Ficha.astro`.

## Publicar
`npm run build` genera la web en `dist/`. Sube la carpeta a GitHub Pages, Cloudflare Pages o Netlify, o sírvela con cualquier servidor web. En GitHub Pages añade `site` y `base` en `astro.config.mjs`.
