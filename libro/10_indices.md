# Índices de meteorización química

Un índice de meteorización resume en un número los cambios químicos entre la roca y su producto. Ninguno es universal: cada uno supone qué elementos se mueven y cuáles permanecen {cite:p}`price2003,duzgorenaydin2002`.

## Preparación de los datos

1. Trabajar con análisis de elementos mayores (fluorescencia de rayos X o ICP) y las pérdidas por ignición (LOI).
2. Recalcular en base anhidra cuando se comparen composiciones en % en peso.
3. Convertir a **moles**: dividir cada óxido por su masa molar.

```{table} Masas molares (g/mol)
:name: tab-masas

| SiO₂ | TiO₂ | Al₂O₃ | Fe₂O₃ | MgO | CaO | Na₂O | K₂O | P₂O₅ |
|---|---|---|---|---|---|---|---|---|
| 60,08 | 79,87 | 101,96 | 159,69 | 40,30 | 56,08 | 61,98 | 94,20 | 141,94 |
```

4. Obtener **CaO\***, el calcio contenido en silicatos. Se descuenta el de la apatita ($\mathrm{CaO^* = CaO - \tfrac{10}{3}P_2O_5}$, en moles) y el de los carbonatos, a partir del CO₂. Si no hay dato de CO₂, una convención usada en sedimentos silicoclásticos es limitar CaO\* al valor de Na₂O. Esa convención no es apropiada para rocas máficas frescas, donde el Ca en silicatos excede ampliamente al Na: el criterio adoptado debe declararse.

## Chemical Index of Alteration (CIA)

$$\mathrm{CIA} = 100\,\frac{\mathrm{Al_2O_3}}{\mathrm{Al_2O_3 + CaO^* + Na_2O + K_2O}}$$

en proporciones molares {cite:p}`nesbitt1982`. Mide esencialmente la conversión de feldespatos en arcillas. Los feldespatos frescos tienen CIA = 50; las rocas ígneas frescas, aproximadamente 35 a 55; la ilita y la moscovita, 70 a 85; la caolinita y la gibbsita, 100.

### Ejemplo de cálculo

Para la tonalita fresca M55B del Valle de Aburrá (Al₂O₃ 16,76; CaO 5,21; Na₂O 3,61; K₂O 1,67; P₂O₅ 0,15 % en peso) {cite:p}`aristizabal2005`:

| | Al₂O₃ | CaO | CaO\* | Na₂O | K₂O |
|---|---|---|---|---|---|
| Moles | 0,1644 | 0,0929 | 0,0894 | 0,0582 | 0,0177 |

$$\mathrm{CIA} = 100 \times \frac{0{,}1644}{0{,}1644 + 0{,}0894 + 0{,}0582 + 0{,}0177} = 50$$

El saprolito M09A de la misma suite (24,53; 0,04; 0,08; 0,07) da CIA = 99: las plagioclasas y el feldespato potásico han desaparecido.

## Otros índices

```{table} Índices de uso común (proporciones molares)
:name: tab-indices

| Índice | Expresión | Roca fresca → producto extremo | Observaciones | Fuente |
|---|---|---|---|---|
| CIA | 100 A/(A + C\* + N + K) | ~50 → 100 | Sensible a metasomatismo de K | {cite:t}`nesbitt1982` |
| CIW | 100 A/(A + C\* + N) | mayor de 50 → 100 | Excluye K; alto en rocas con feldespato K | {cite:t}`harnois1988` |
| PIA | 100 (A − K)/(A − K + C\* + N) | 50 → 100 | Meteorización de plagioclasa | {cite:t}`fedo1995` |
| WIP | 100 (2N/0,35 + Mg/0,9 + 2K/0,25 + C\*/0,7) | mayor de 100 → ~0 | No supone Al inmóvil; útil con lavado extremo | {cite:t}`parker1970` |
| Ki (sílice–alúmina) | SiO₂/Al₂O₃ | 6–10 → menor de 2 | Ki ≈ 2 corresponde a caolinita | Uso clásico en suelos tropicales |
| LOI | % de masa perdido a ~1000 °C | ~1 → 10–30 | Agua estructural y materia orgánica | |
| Imob | (Mob fresca − Mob meteorizada)/Mob fresca | 0 → 1 | Mob = K₂O + Na₂O + CaO; requiere protolito | {cite:t}`duzgorenaydin2002` |
```

El índice de móviles (Imob), propuesto por Irfan y aplicado en el Valle de Aburrá, compara los álcalis y el calcio del material con los de la roca de referencia {cite:p}`aristizabal2005,duzgorenaydin2002`.

### Rocas parentales heterogéneas

Cuando el protolito varía de una capa a otra, como en secuencias metasedimentarias o gneises bandeados, las diferencias entre rocas pueden confundirse con meteorización. {cite:t}`price2003` compararon varios índices en perfiles sobre rocas metamórficas félsicas heterogéneas y concluyeron que el WIP es el más apropiado, porque usa solo álcalis y alcalinotérreos, muy móviles, y no supone que el aluminio sea inmóvil.

## Diagramas ternarios

### A–CN–K

Los vértices son A = Al₂O₃, CN = CaO\* + Na₂O y K = K₂O, en proporciones molares normalizadas a 100 {cite:p}`nesbitt1984,nesbitt1989`. La altura sobre la base CN–K es el CIA. Permite ver no solo cuánto se ha meteorizado un material, sino **por qué camino**:

- Al comienzo, la trayectoria es aproximadamente paralela al lado A–CN, porque la plagioclasa pierde Ca y Na antes de que el feldespato K pierda K.
- Alcanzado el lado A–K, la trayectoria gira hacia A al destruirse el feldespato potásico y la ilita.
- Desplazamientos hacia K que no siguen la tendencia de meteorización sugieren **metasomatismo potásico** u otros procesos, y la tendencia esperada permite corregirlos {cite:p}`fedo1995`.

```{figure} images/acnk_aburra.png
:name: fig-acnk
:width: 98%

Diagrama A–CN–K de las 98 muestras del Valle de Aburrá, calculado a partir de la Tabla 1 de {cite:t}`aristizabal2005`.
```

En la {numref}`fig-acnk` las rocas frescas se agrupan con CIA de 37 a 50, los saprolitos y bloques moderadamente alterados entre 60 y 85, y las matrices y saprolitos completamente meteorizados entre 85 y 100. Las muestras de fuentes máficas y ultramáficas parten más cerca del vértice CN y casi no tienen K.

### A–CNK–FM

Agrupa A = Al₂O₃, CNK = CaO\* + Na₂O + K₂O y FM = FeO(t) + MgO. Muestra el comportamiento del Fe y el Mg, invisible en A–CN–K.

```{figure} images/acnkfm_aburra.png
:name: fig-acnkfm
:width: 98%

Diagrama A–CNK–FM de las mismas muestras (Fe total como FeO = 2 moles por mol de Fe₂O₃).
```

La tendencia es subparalela al lado A–CNK hasta interceptar el lado A–FM y continuar por él hacia A. La dispersión de las muestras ofiolíticas y metamórficas indica que Fe y Mg pueden ser muy móviles en esas suites, y que la heterogeneidad del protolito pesa tanto como el grado de meteorización {cite:p}`aristizabal2005`.

## Lectura conjunta

```{figure} images/cia_loi_aburra.png
:name: fig-cialoi
:width: 85%

CIA frente a LOI para las muestras del Valle de Aburrá (valores publicados).
```

El CIA y la LOI aumentan juntos, con un cambio de pendiente cerca de CIA 65: por encima, la ganancia de agua estructural se acelera al dominar las arcillas. Las muestras ofiolíticas y metamórficas alcanzan LOI mayores a igual CIA; los valores extremos (28 a 30 %) corresponden a materiales ricos en gibbsita {cite:p}`aristizabal2005`.

:::{important}
Tres muestras de ese estudio con muy bajo Al₂O₃ y mucho Fe y Mg tienen un CIA inferior al que corresponde a su alteración, aunque su Imob y su LOI indican meteorización avanzada; proyectadas sobre la tendencia general, su CIA sería de 87 a 94. El CIA deja de funcionar cuando el Al no domina el residuo, como ocurre en ultramáficas y en materiales con acumulación de sesquióxidos.

La muestra M69B figura en la tabla publicada con CIA 9; el cálculo con sus óxidos da cerca de 49, por lo que ese valor parece una errata.
:::

## Enriquecimiento y empobrecimiento respecto a un elemento inmóvil

El porcentaje en peso de un elemento puede subir solo porque otros salen. Para separar ambos efectos se normaliza a un elemento inmóvil $i$, habitualmente **Zr** (alojado en circón), a veces Ti o Nb {cite:p}`brimhall1987,chadwick1990,anderson2002`.

### Factor de transferencia de masa τ

$$\tau_{i,j} = \frac{C_{j,w}\;C_{i,p}}{C_{j,p}\;C_{i,w}} - 1$$

donde $C$ es concentración, $j$ el elemento móvil, $w$ el material meteorizado y $p$ el protolito. τ = 0 indica que no hubo cambio relativo; τ = −1, pérdida total; τ = −0,5, pérdida de la mitad; τ > 0, ganancia externa o redistribución.

### Cambio de volumen (deformación)

$$\varepsilon_{i,w} = \frac{\rho_p\,C_{i,p}}{\rho_w\,C_{i,w}} - 1$$

con $\rho$ la densidad seca. ε ≈ 0 es meteorización isovolumétrica (saprolito); ε < 0, colapso; ε > 0, dilatación por bioturbación, aportes o expansión.

### Fracción de agotamiento químico

$$\mathrm{CDF} = 1 - \frac{\mathrm{Zr}_p}{\mathrm{Zr}_w}$$

Es la fracción de la masa original perdida por disolución. Multiplicada por la tasa de denudación total $D$, da la tasa de meteorización química, $W = D \times \mathrm{CDF}$ {cite:p}`riebe2001`.

### Ejemplo ilustrativo

Valores supuestos para mostrar el cálculo (no son datos medidos).

| | Zr (ppm) | SiO₂ | Al₂O₃ | Na₂O |
|---|---|---|---|---|
| Protolito | 150 | 64,6 | 16,8 | 3,6 |
| Saprolito | 250 | 50,0 | 25,2 | 0,2 |
| τ respecto a Zr | — | −0,54 | −0,10 | −0,97 |

CDF = 1 − 150/250 = 0,40. Aunque el Al₂O₃ aumentó de 16,8 a 25,2 %, su τ es ligeramente negativo: no se ganó aluminio, se perdieron otras cosas.

```{figure} images/tau_perfil.png
:name: fig-tau
:width: 85%

Formas típicas de perfiles de τ: agotamiento con frente profundo, agotamiento parcial, adición superficial y redistribución. Esquema sin datos.
```

### Supuestos que deben comprobarse

El elemento de referencia puede no ser inmóvil, y el protolito puede no ser homogéneo. En Puerto Rico, el Ti no se conserva en los perfiles sobre rocas volcaniclásticas, mientras que el Zr es efectivamente inmóvil salvo cerca de la superficie, donde el polvo aporta Zr adicional {cite:p}`buss2017`. Conviene comparar relaciones Ti/Zr en todo el perfil, muestrear varias rocas frescas y evitar aplicar τ a depósitos transportados de fuentes mezcladas.

### Selección de partículas y fauna

En una ladera, el enriquecimiento aparente de un elemento en la parte baja puede no ser químico. {cite:t}`wackett2018` muestran que la excavación biológica de cuarzo y la posterior selección de partículas por el flujo superficial producen gradientes mineralógicos y geoquímicos que pueden interpretarse erróneamente como cambios en la tasa de meteorización. Antes de aplicar un balance de masa conviene revisar la granulometría y separar las posiciones que erosionan de las que acumulan.

## Qué índice usar

```{table} Guía de selección
:name: tab-guia

| Situación | Recomendación |
|---|---|
| Granitoides y gneises, grado bajo a alto | CIA, PIA, A–CN–K |
| Lavado extremo, lateritas | WIP, Ki, τ; el CIA se satura en 100 |
| Ultramáficas | τ de Mg y Si, LOI, A–CNK–FM o ternario SiO₂–MgO–Fe₂O₃; el CIA no es informativo |
| Perfil in situ con Zr medido | τ, ε, CDF |
| Depósitos y sedimentos | CIA y A–CN–K, con control de procedencia, selección y metasomatismo |
```
