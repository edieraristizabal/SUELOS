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
- No incluir material del Valle de Aburrá distinto del publicado en Aristizábal et al. (2005); de Aristizábal et al. (2011) solo definiciones, historia y método de descripción.
- Registrar cada cambio en la sección siguiente.

## Pendientes
- Contrastar con los originales los umbrales de la tabla de Deere y Patton (1971) (la CIC de horizontes ferrálicos ya se contrastó con la WRB 2022: < 16 cmol(c)/kg de arcilla).
- Releer en el original Tardy y Nahon (1985): el visor no dio texto y solo se usaron ideas cualitativas.
- El CIA publicado de la muestra M69B (9) parece errata; el cálculo da ~49.

## Registro de cambios
- 2026-12-24: capítulo 13: las cavidades de las rocas ultramáficas del Valle de Aburrá se tratan como pseudokarst (proceso dominante: hidrólisis y erosión interna; disolución solo de carbonatos secundarios), por indicación del autor; sustituye el ajuste anterior del mismo día.
- 2026-12-24: definiciones de karst (proceso de disolución, sin importar la litología) y pseudokarst (formas semejantes por procesos no disolutivos) ajustadas en los capítulos 7 y 13.
- 2026-12-24: capítulo 1: figura de la distribución del manto de meteorización por zonas climáticas (`images/web/perfil_zonas_climaticas.png`), aportada por el autor al inicio del capítulo; PENDIENTE identificar la fuente original y citarla en el pie.
- 2026-12-24: capítulo 3: figura de los grados I–VI de Ehlen (2005, Geomorphology 67:7–21; DOI 10.1016/j.geomorph.2004.09.026), aportada por el autor, en `images/web/ehlen2005_grados.png`. Es la única figura de un artículo con derechos de terceros; se reproduce con crédito y por indicación del autor.
- 2026-12-24: capítulo 3: figura original `dearman_talud` (corte de talud con los grados I–VI de Dearman) en la sección «Clasificación de Dearman»; se generó en `figuras.py`. No se encontró una figura de Dearman o Little con licencia abierta; el esquema de Little (1969) no se dibujó porque el libro no recoge sus seis clases.
- 2026-12-24: capítulo 1: se distingue «depósito de vertiente» (gravedad) de «coluvial» (erosión y lavado de ladera) en texto, tablas y figura `insitu_transportado`. 
- 2026-12-24: «coluvión/coluvial» revisado en los capítulos 2, 3, 14, 15 y 16: lo generado por gravedad pasa a «depósito de vertiente»; se conserva «coluvial» donde se habla de lavado y acumulación al pie de ladera (catena, tabla 16 y figuras).
- 2026-12-20: definición del protón (H⁺, hidronio, pH) en `intro.md` y en el capítulo 5, donde se usa «ataque protónico».
- 2026-12-20: fotografías de Wikimedia Commons (licencias en cada pie) junto a los esquemas de los capítulos 1, 3 y 11 (saprolito, monolito de Alisol, bloques graníticos). Los gráficos cuantitativos (Eh-pH, CIA, cinética, CIC, etc.) se mantienen porque no tienen equivalente fotográfico.
- 2026-12-20: capítulo 4: el esquema de mecanismos de meteorización física se sustituye por cuatro fotografías de Wikimedia Commons (gelifracción, exfoliación, tafoni, raíces) con créditos y licencias en el pie; se retira `images/meteorizacion_fisica.png`. Las figuras de Pinterest del curso de Geomorfología no se usaron porque son de terceros con marca de agua.
- 2026-12-20: definiciones e historia de las clasificaciones de perfiles a partir de Aristizábal et al. (2011), aportado por el autor (capítulos 1, 3, 4 y 15; 14 referencias). De ese artículo no se incluyeron los datos de laboratorio.
- 2026-12-20: se oculta la barra superior con buscador; queda el buscador del menú lateral (`_static/custom.css`).
- 2026-12-20: nombre SUELOS en el menú lateral, encima del logo (`_config.yml` y `_static/custom.css`).
- 2026-12-20: ampliación en profundidad de los 18 capítulos (de ~23.000 a ~43.000 palabras): mecanismos, criterios WRB 2022, cinética, biota, protocolos de DRX y balance de masa; 6 referencias nuevas; figuras calculadas en `libro/figuras/figuras3.py`.
- 2026-12-20: ampliación de catena, materiales volcánicos y suelos lateríticos, con figuras (`figuras2.py`) y fotografías de licencia abierta en `libro/images/web/` (créditos en cada pie de figura).
- 2026-12-20: se incorporan al libro fuentes del cuaderno NotebookLM «Meteorización» (capítulos 5, 6, 7, 10, 15, 17 y 18; 9 referencias nuevas).
- 2026-12-20: creación del libro (presentación, 18 capítulos, referencias, figuras, despliegue a GitHub Pages).
