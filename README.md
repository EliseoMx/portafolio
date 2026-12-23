# Página personal

Código de [madridmoreno.com](https://madridmoreno.com): una página estática en español e inglés, servida con Nginx en Docker.

## Publicar cambios

1. **Textos:** edita `build.py` (cada uno está en los dos idiomas). Los estilos están en `public/assets/site.css`.
2. **CV:** guarda el PDF nuevo en `../CV`, con "CV" en el nombre. Se usa el más reciente y se le quita el teléfono.
3. Ejecuta `./publicar.sh "qué cambió"`: genera las páginas, actualiza el servidor y sube los cambios a GitHub.

`public/index.html` (inglés) y `public/es/index.html` (español) se generan; no los edites a mano.

## Créditos

- Mapa: © colaboradores de [OpenStreetMap](https://www.openstreetmap.org/copyright).
- Diplomas e insignias: emitidos por Databricks Academy, Udemy, Oracle University y CUCEI.
- Íconos de herramientas: [Devicon](https://github.com/devicons/devicon), [Simple Icons](https://simpleicons.org), [icon-collection](https://github.com/benc-uk/icon-collection), delta.io y bmc.com; los genéricos son propios.
- Tipografía: [Archivo](https://github.com/Omnibus-Type/Archivo), licencia SIL OFL 1.1.
- Los logos e insignias pertenecen a sus respectivas empresas y se muestran solo para identificarlas.
