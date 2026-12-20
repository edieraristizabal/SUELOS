# Meteorización y formación de suelos en ambientes tropicales

Libro web (Jupyter Book, en español) para geólogos de pregrado avanzado y posgrado.

Publicado en https://edieraristizabal.github.io/SUELOS/

## Compilar localmente

```bash
pip install -r libro/requirements.txt
jupyter-book build libro
```

La salida queda en `libro/_build/html`. Cada cambio en `main` se publica automáticamente mediante GitHub Actions (rama `gh-pages`).

## Estructura

- `libro/`: capítulos (`01_…` a `18_…`), configuración, bibliografía e imágenes.
- `libro/figuras/`: scripts que generan las figuras (`figuras.py`, `figuras2.py`, `figuras3.py`) y datos del Valle de Aburrá tomados de la Tabla 1 de Aristizábal et al. (2005).
- `libro/images/web/`: fotografías y figuras de Wikimedia Commons con licencia Creative Commons; autor y licencia en cada pie de figura.
