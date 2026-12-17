# Billytec

Sitio web de Billytec, servicios técnicos de mantenimiento industrial (San Pedro Sula, Honduras).

Es un sitio estático (HTML, CSS y un poco de JavaScript), sin dependencias. Se puede publicar tal cual en GitHub Pages, Vercel o Netlify.

## Páginas

- `index.html`: Inicio
- `nosotros.html`: historia, misión, visión y valores
- `servicios.html`: servicios, diseños CNC y torno/fresado
- `mecanizado.html`: mecanizado y CNC, maquinaria
- `proyectos.html`: galería de trabajos con filtros
- `contacto.html`: datos de contacto y formulario de cotización

## Cómo editar

Los textos de las páginas se generan con `scripts/build.py`. Edite ese archivo y ejecute:

```
python3 scripts/build.py
```

Los estilos están en `css/site.css`, el JavaScript en `js/site.js` y las fotos en `img/`.

## Ver en su computadora

Necesita [Node.js](https://nodejs.org) (versión 18 o más reciente). No hay que instalar nada más.

```
npm run dev
```

Luego abra http://localhost:3000. Para detenerlo, presione Ctrl + C.
