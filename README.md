# Página personal

Código de [madridmoreno.com](https://madridmoreno.com): una página estática en español e inglés, servida con Nginx en Docker.

## Cambiar el contenido

1. Edita los textos en `build.py` (cada uno está en los dos idiomas). Los estilos están en `public/assets/site.css`.
2. Genera las páginas: `python3 build.py`
3. Publica en el servidor: `sudo docker compose up -d --build`

`public/index.html` y `public/en/index.html` se generan; no los edites a mano.

## Créditos

- Mapa: © colaboradores de [OpenStreetMap](https://www.openstreetmap.org/copyright).
- Tipografía: [Archivo](https://github.com/Omnibus-Type/Archivo), licencia SIL OFL 1.1.
