# SUELOS: libro de meteorización y formación de suelos tropicales

## Contenido
Libro web en español (Jupyter Book 1.x) para pregrado avanzado y posgrado en geología. 18 capítulos en 6 partes (suelo y perfil; procesos; minerales; arcillas, CIC/pH e índices; litologías; paisaje y clima). Autor: Edier V. Aristizábal G.

## Estructura
- `libro/_config.yml`, `libro/_toc.yml`, `libro/references.bib`
- `libro/NN_tema.md`: capítulos
- `libro/images/`: figuras generadas; `libro/figuras/figuras.py` las produce (ejecutar desde `libro/figuras`)
- `libro/figuras/datos_aburra.py`: extrae la Tabla 1 del artículo (el PDF no está en este repo)

## Reglas
- Antes de editar: `git pull` en `main`. Trabajar solo en `main`.
- `gh-pages` la genera la Action `deploy.yml`; no editarla a mano.
- Citar solo referencias verificables; las figuras son originales (no copiar de artículos, el sitio es público).
- No incluir material del Valle de Aburrá distinto del publicado en Aristizábal et al. (2005).
- Registrar cada cambio en la sección siguiente.

## Pendientes
- Contrastar con los originales los umbrales de la tabla de Deere y Patton (1971) y los de CIC de horizontes óxicos.
- Releer en el original Tardy y Nahon (1985): el visor no dio texto y solo se usaron ideas cualitativas.
- El CIA publicado de la muestra M69B (9) parece errata; el cálculo da ~49.

## Registro de cambios
- 2026-12-20: se incorporan al libro fuentes del cuaderno NotebookLM «Meteorización» (capítulos 5, 6, 7, 10, 15, 17 y 18; 9 referencias nuevas).
- 2026-12-20: creación del libro (presentación, 18 capítulos, referencias, figuras, despliegue a GitHub Pages).
