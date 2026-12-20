# Índices de meteorización química

Un índice de meteorización resume en un número los cambios químicos entre la roca y su producto. Ninguno es universal: cada uno supone qué elementos se mueven y cuáles permanecen {cite:p}`price2003,duzgorenaydin2002`.

El capítulo avanza de los índices que solo necesitan el análisis de la muestra (CIA, WIP, Ki) a los métodos que exigen un protolito y, además, densidades (τ, ε). Cada paso añade información y supuestos. Los índices del primer grupo sirven para ordenar muestras; solo el balance de masa permite decir cuánta materia se ha perdido y cuál.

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

El fundamento es que los feldespatos son el grupo mineral más abundante de la corteza expuesta y que su alteración expulsa Ca, Na y K y conserva Al. El índice fue propuesto para lutitas proterozoicas como registro del clima de la fuente, por lo que su uso en perfiles in situ es una extensión. Valores entre 50 y 60 indican alteración incipiente; entre 60 y 80, moderada; por encima de 80, intensa. Estos intervalos son convencionales y deben leerse en relación con el valor de la roca fresca local y no como umbrales universales.

### Ejemplo de cálculo

Para la tonalita fresca M55B del Valle de Aburrá (Al₂O₃ 16,76; CaO 5,21; Na₂O 3,61; K₂O 1,67; P₂O₅ 0,15 % en peso) {cite:p}`aristizabal2005`:

| | Al₂O₃ | CaO | CaO\* | Na₂O | K₂O |
|---|---|---|---|---|---|
| Moles | 0,1644 | 0,0929 | 0,0894 | 0,0582 | 0,0177 |

$$\mathrm{CIA} = 100 \times \frac{0{,}1644}{0{,}1644 + 0{,}0894 + 0{,}0582 + 0{,}0177} = 50$$

El saprolito M09A de la misma suite (24,53; 0,04; 0,08; 0,07) da CIA = 99: las plagioclasas y el feldespato potásico han desaparecido.

El procedimiento, paso a paso, es: Al₂O₃ = 16,76/101,96 = 0,1644 mol; CaO = 5,21/56,08 = 0,0929 mol; P₂O₅ = 0,15/141,94 = 0,0011 mol; corrección por apatita 0,0929 − (10/3)(0,0011) = 0,0894; Na₂O = 3,61/61,98 = 0,0582; K₂O = 1,67/94,20 = 0,0177. Como las proporciones son relativas, no importa que el análisis incluya o no la pérdida por ignición: se cancela en el cociente.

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

En la práctica, la heterogeneidad se detecta antes de calcular: se grafican relaciones de elementos inmóviles (Al/Ti, Ti/Zr) contra la profundidad y en muestras frescas. Si hay dos o más poblaciones, cada tramo del perfil debe compararse con su propio protolito. Cuando no es posible, conviene informar el intervalo de resultados obtenido con los distintos protolitos en lugar de un único valor.

### Qué mide cada índice y cuándo falla

```{figure} images/cia_vs_tau.png
:name: fig-cia-tau
:width: 75%

Respuesta del CIA frente a la pérdida de Ca y Na en una composición granítica ilustrativa. El índice no es proporcional a la masa perdida: parte de 50 en la roca fresca y comprime su escala al acercarse a 100. Cálculo con valores supuestos.
```

Tres efectos deben controlarse antes de interpretar:

- **Saturación.** Cerca de 100 el CIA no distingue un saprolito completamente alterado de una laterita con gibbsita; se necesitan WIP, Ki o τ.
- **Herencia.** Sedimentos y rocas sedimentarias reciclan material ya meteorizado; su CIA no mide la meteorización actual.
- **Transporte y selección.** El agua separa minerales por tamaño y densidad: las fracciones finas tienen CIA mayor que las arenas de la misma fuente.

### Sensibilidad al CaO\*

En una roca máfica, asignar CaO\* = Na₂O en lugar del CaO total corregido por apatita reduce mucho el denominador y eleva artificialmente el CIA de la roca fresca. Siempre debe informarse el criterio y, si hay dudas, presentar los dos cálculos.

La carbonatación secundaria, frecuente en la base de perfiles en climas estacionales y en rocas máficas, introduce Ca que no está en silicatos y reduce el CIA. El metasomatismo potásico hace lo mismo con el K. Ambos se reconocen en lámina y en los diagramas ternarios. La materia orgánica y los sulfatos aportan otras complicaciones menores que deben considerarse en horizontes superficiales y en materiales con sulfuros.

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

En este diagrama, la biotita, el anfíbol y el piroxeno se proyectan hacia el vértice FM y los feldespatos sobre el lado A–CNK. La trayectoria de un basalto muestra primero pérdida de CNK y de Mg, y por ello un movimiento hacia A, y en estadios avanzados, al separarse Fe y Al, dos ramas: hacia A con gibbsita o hacia FM con óxidos de hierro. La segunda rama es la que hace que el CIA infravalore la alteración de lateritas ferruginosas.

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

El razonamiento es una conservación de masa. Si una masa de roca conserva todo su Zr y pierde otros componentes, la concentración de Zr aumenta en la misma proporción en que disminuyó la masa total. Comparar cada elemento con el Zr elimina ese efecto de cierre y revela ganancias y pérdidas reales.

### Factor de transferencia de masa τ

$$\tau_{i,j} = \frac{C_{j,w}\;C_{i,p}}{C_{j,p}\;C_{i,w}} - 1$$

donde $C$ es concentración, $j$ el elemento móvil, $w$ el material meteorizado y $p$ el protolito. τ = 0 indica que no hubo cambio relativo; τ = −1, pérdida total; τ = −0,5, pérdida de la mitad; τ > 0, ganancia externa o redistribución.

Con los valores de la tabla del ejemplo, para el Na₂O: τ = (0,2 × 150)/(3,6 × 250) − 1 = −0,97. Para la SiO₂: (50,0 × 150)/(64,6 × 250) − 1 = −0,54. τ se expresa a veces en porcentaje, y τ = +1 significa que la masa del elemento se duplicó. La incertidumbre de τ crece mucho para elementos poco abundantes en el protolito, porque el denominador es pequeño.

### Cambio de volumen (deformación)

$$\varepsilon_{i,w} = \frac{\rho_p\,C_{i,p}}{\rho_w\,C_{i,w}} - 1$$

con $\rho$ la densidad seca. ε ≈ 0 es meteorización isovolumétrica (saprolito); ε < 0, colapso; ε > 0, dilatación por bioturbación, aportes o expansión.

La densidad que se usa es la seca aparente, incluida la porosidad. Para el ejemplo, con ρ del protolito de 2,70 g/cm³ y del saprolito de 1,60 g/cm³, ε = (2,70 × 150)/(1,60 × 250) − 1 = +0,01: el saprolito conserva el volumen aunque perdió 40 % de la masa. Sin medir densidades no puede distinguirse un material isovolumétrico y poroso de uno colapsado, por lo que τ sin ε describe solo la química relativa.

### Fracción de agotamiento químico

$$\mathrm{CDF} = 1 - \frac{\mathrm{Zr}_p}{\mathrm{Zr}_w}$$

Es la fracción de la masa original perdida por disolución. Multiplicada por la tasa de denudación total $D$, da la tasa de meteorización química, $W = D \times \mathrm{CDF}$ {cite:p}`riebe2001`.

La ecuación supone estado estacionario: el material que entra desde la roca iguala al que sale por erosión y disolución. No incluye la disolución que ocurre bajo la profundidad muestreada; si el saprolito ya está agotado y solo se muestrea el suelo móvil con Zr del saprolito como referencia, se obtiene solo la parte de la meteorización que sucede en el suelo. Además, los minerales resistentes permanecen más tiempo en el suelo que los solubles, lo que sesga las muestras de cuarzo usadas para medir D y requiere una corrección cuando la CDF es alta {cite:p}`riebe2001`.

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

El circón se hereda en granos de tamaño de limo y arena fina, de modo que la selección granulométrica por agua o fauna modifica el Zr sin reacción química. El Ti puede migrar como coloide y el Zr puede liberarse de minerales secundarios que no son circón en algunas rocas volcánicas vítreas. Cuando dos elementos candidatos dan resultados distintos, la diferencia es una estimación del error del método.

### Selección de partículas y fauna

En una ladera, el enriquecimiento aparente de un elemento en la parte baja puede no ser químico. {cite:t}`wackett2018` muestran que la excavación biológica de cuarzo y la posterior selección de partículas por el flujo superficial producen gradientes mineralógicos y geoquímicos que pueden interpretarse erróneamente como cambios en la tasa de meteorización. Antes de aplicar un balance de masa conviene revisar la granulometría y separar las posiciones que erosionan de las que acumulan.

La comprobación práctica consiste en separar la tierra fina de la fracción gruesa, analizar ambas y ponderar por masa, y en comparar posiciones de cima y de pie con el mismo protolito. Si la relación Zr/Ti cambia con la granulometría, la referencia elegida no es neutra frente a la selección.

### Procedimiento completo de un balance de masa

1. Elegir el protolito: varias muestras frescas, con su media y dispersión.
2. Medir densidad seca (método de la parafina o del cilindro) en todas las muestras.
3. Verificar la inmovilidad relativa: graficar Ti frente a Zr; las muestras deben alinearse sobre una recta que pasa por el origen y por el protolito.
4. Calcular τ para cada elemento y ε para cada muestra.
5. Integrar en profundidad para obtener la masa perdida por unidad de área,

$$m_j = \rho_p \frac{C_{j,p}}{100} \int_0^{z_f} \tau_{i,j}(z)\,\frac{1}{1+\varepsilon(z)}\, dz$$

donde $z_f$ es la profundidad del frente y $C_{j,p}$ se expresa en porcentaje.
6. Dividir por la edad o multiplicar la CDF por la tasa de denudación para obtener el flujo de meteorización.
7. Propagar la incertidumbre del protolito, que suele dominar sobre la analítica.

La formulación se basa en los trabajos de {cite:t}`brimhall1987`, {cite:t}`chadwick1990` y {cite:t}`anderson2002`.

### Tipos de perfil de τ

Los perfiles se clasifican por su forma: de **agotamiento** completo desde un frente (la mayoría de Na en granitoides), de agotamiento **parcial** con gradiente hasta la superficie, de **adición** superficial (polvo, ceniza, ciclado biológico) y de **agotamiento y enriquecimiento** (Fe o Al redistribuidos). La pendiente del frente informa sobre la relación entre velocidad de reacción y de avance: un frente abrupto indica reacción rápida respecto al transporte.

Un frente de agotamiento puede caracterizarse por su profundidad media (donde τ alcanza la mitad del valor superficial) y por su espesor. Perfiles con frentes anidados a distinta profundidad para Na, Ca, Mg y K reflejan el orden de disolución de sus minerales portadores y permiten estimar la tasa de cada uno cuando se conoce la edad.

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

En cualquier caso se recomienda informar la tabla de datos originales, el método analítico, el criterio de CaO\*, el protolito adoptado y las densidades. Con esos elementos, otro investigador puede recalcular cualquier índice. Una figura de índices contra profundidad, junto con la columna de grados de meteorización y la mineralogía, comunica más que una tabla de valores aislados.
