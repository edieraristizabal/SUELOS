# Meteorización y evolución del paisaje

La meteorización debilita la roca y produce material transportable; la erosión lo retira y expone roca más fresca. El relieve es el resultado de esa interacción, modulada por el levantamiento tectónico y el clima.

El capítulo une las tasas del perfil con la forma del relieve: primero el balance de espesor de suelo, después la geometría real del frente, los regímenes que limitan la meteorización, el papel del clima y de la tectónica, y por último las consecuencias para las laderas.

## Producción de suelo y balance de espesor

En un punto de una ladera, el espesor de suelo móvil $h$ cambia según

$$\rho_s\,\frac{\partial h}{\partial t} = \rho_r\,P(h) - \nabla\cdot\mathbf{q}_s - W_s$$

donde $P$ es la tasa de conversión de roca o saprolito en suelo, $\mathbf{q}_s$ el flujo de masa de suelo ladera abajo y $W_s$ la pérdida química en el suelo. Con isótopos cosmogénicos, {cite:t}`heimsath1997` mostraron que la producción disminuye exponencialmente con el espesor:

$$P(h) = P_0\,e^{-h/h^*}$$

Un suelo delgado está expuesto a las variaciones de humedad y a la biota; uno grueso las amortigua. También se ha propuesto una función «jorobada» con máximo bajo cierto espesor.

```{figure} images/produccion_suelo.png
:name: fig-produccion
:width: 80%

Funciones de producción de suelo y espesor estacionario donde la producción iguala a la erosión.
```

Si la erosión excede la producción máxima $P_0$, la ladera pierde su manto y aflora la roca. La cuestión es la **relación entre tasas**, no la tasa de meteorización por sí sola.

## La geometría del frente

El balance anterior representa un frente único que desciende. {cite:t}`phillips2019` muestran que en muchos perfiles la transición es gradual, el frente es irregular y discontinuo, y los flujos de masa no son solo descendentes: también ascienden, por capilaridad y biota, o siguen lateralmente contactos, estructuras y límites texturales. Cuando hay un espesor importante de roca meteorizada, proponen un proceso en tres etapas (roca a roca alterada, roca alterada a regolito y regolito a suelo) que ocurren simultáneamente en distintos puntos del perfil.

Los modelos de evolución del paisaje han empezado a acoplar esta evolución vertical con el transporte lateral, para que las propiedades del suelo y la topografía cambien juntas {cite:p}`minasny2015`.

Las consecuencias son prácticas. Un muestreo vertical en una sola perforación puede cruzar varias veces el frente o no alcanzarlo, y las tasas calculadas con un modelo unidimensional omiten los flujos laterales. Las tres etapas tienen velocidades distintas y pueden estar desacopladas: un saprolito grueso heredado puede convertirse rápidamente en suelo tras un cambio de vegetación, sin que el frente profundo haya respondido.

### Evolución transitoria

La ecuación de producción permite ver cómo responde el espesor a un cambio de erosión. Para un punto sin divergencia lateral de flujo,

$$\frac{dh}{dt} = P_0\,e^{-h/h^*} - E$$

con solución estacionaria $h_{ss} = h^*\ln(P_0/E)$ si $E<P_0$. Si $E \geq P_0$ no hay estado estacionario con suelo.

```{figure} images/evolucion_espesor.png
:name: fig-evolucion
:width: 85%

Solución numérica de la ecuación de espesor para cuatro tasas de erosión. Parámetros ilustrativos.
```

El tiempo de respuesta es del orden de $h^*/E$: en superficies de erosión lenta, decenas a cientos de miles de años. Por eso muchos regolitos gruesos registran condiciones que ya no existen.

### Cómo se miden las tasas

```{table} Métodos para medir erosión y meteorización
:name: tab-metodos-tasas

| Método | Qué integra | Escala de tiempo | Limitación |
|---|---|---|---|
| ¹⁰Be en cuarzo de sedimento | Denudación total de la cuenca | 10³–10⁵ años | Supone mezcla representativa; los grandes deslizamientos lo sesgan {cite:p}`west2014` |
| ¹⁰Be en saprolito bajo el suelo | Producción de suelo | 10³–10⁵ años | Puntual |
| Solutos de ríos | Meteorización química actual | Años | No distingue fuentes sin modelo; corregir lluvia y antrópicos |
| Balance de masa con Zr | Fracción química de la denudación | Tiempo de residencia | Requiere protolito homogéneo |
| Isótopos de la serie del U | Velocidad de avance del frente | 10⁴–10⁵ años | Supuestos sobre sistema cerrado {cite:p}`dosseto2012` |
| Termocronología y (U–Th)/He en óxidos | Edad de superficies y meteorización | 10⁶ años | Varias generaciones de minerales |
```

## Regímenes limitados por suministro y por cinética

```{figure} images/erosion_meteorizacion.png
:name: fig-erosion
:width: 85%

Relación conceptual entre erosión física y meteorización química.
```

- **Limitado por suministro** (o por transporte): la erosión es lenta, el regolito es grueso y los minerales solubles se agotan antes de salir del perfil. La meteorización es proporcional al suministro de roca fresca.
- **Limitado por cinética** (o por meteorización): la erosión es rápida, el mineral permanece poco tiempo y sale sin reaccionar por completo. Importan la temperatura y el agua.

Con datos de 22 cuencas graníticas montañosas, {cite:t}`riebe2001` encontraron que la meteorización química se correlaciona fuertemente con la erosión física y débilmente con el clima. {cite:t}`west2005`, con una compilación de cuencas pequeñas, mostraron que ningún parámetro controla por sí solo: a baja erosión domina el suministro; a alta erosión, la cinética, con dependencia de la escorrentía, de aproximadamente la raíz cuadrada de la erosión y una energía de activación de 74 ± 29 kJ/mol. {cite:t}`hilley2010` formalizan la idea comparando para cada mineral su tiempo de tránsito por la zona de meteorización con su tiempo de reacción.

En terrenos dominados por deslizamientos, un modelo que acopla ambos procesos predice que la meteorización crece solo como la erosión elevada a cerca de 0,6, y que si los deslizamientos grandes se vuelven más importantes puede incluso disminuir {cite:p}`gabet2007`.

### ¿Dónde ocurre la meteorización?

Un análisis inverso sugiere que el espesor efectivo de la zona activa varía relativamente poco a través de varios órdenes de magnitud de denudación, y que a medida que esta aumenta, una fracción creciente del flujo proviene de la meteorización en la roca y no en el suelo {cite:p}`west2012`. Esto exige mirar bajo el suelo: la roca fracturada profunda es parte de la zona crítica.

Para probarlo se necesitan perforaciones profundas y geofísica, además del muestreo del suelo móvil. También modifica la interpretación de los ríos: el agua de estiaje, que recorre la roca fracturada, puede transportar una parte grande de la carga disuelta anual, y sus cambios de composición con el caudal informan sobre la profundidad de las trayectorias.

### Transitorios

La relación entre erosión química $W$ y física $E$ puede ser positiva, negativa o nula según la región. Perturbaciones transitorias de $E$ producen respuestas retrasadas de $W$ y ciclos de histéresis, sin cambiar clima ni litología {cite:p}`ferrier2017`. Un perfil observado no está necesariamente en estado estacionario.

La histéresis se debe a que el regolito es un almacén. Cuando la erosión se acelera, al principio se exporta material ya meteorizado y la química cambia poco; después llega mineral fresco y la meteorización aumenta; al volver a frenarse la erosión, el exceso de mineral fresco sigue reaccionando durante un tiempo. Dos sitios con la misma tasa de erosión actual pueden así tener tasas químicas muy distintas.

## El clima en la evolución del relieve

En un transecto altitudinal de la Sierra Nevada de California, la meteorización química alcanza su máximo en elevaciones medias; la temperatura la limita arriba y el agua abajo. La erosión física es más rápida donde el saprolito se meteoriza más, y los saprolitos muy alterados están cubiertos por suelos poco alterados {cite:p}`dixon2009`.

La precipitación influye de formas distintas según el proceso dominante. En el desierto de Atacama, la erosión de laderas en roca cambia de ser controlada por sales y polvo en el extremo hiperárido a serlo por procesos ligados a la biota con más lluvia {cite:p}`owen2011`. En las Cascadas de Washington, la denudación milenaria crece linealmente con la precipitación, porque las lluvias intensas disparan deslizamientos en pendientes heredadas de la glaciación {cite:p}`moon2011`. En los ríos, la incisión en roca de cuencas de Hawái aumenta con la precipitación {cite:p}`ferrier2013`, pero está modulada por la resistencia de la roca y el sedimento disponible {cite:p}`sklar2001`.

## Levantamiento rápido y denudación lenta

El levantamiento no garantiza erosión rápida. En el complejo metamórfico de Suckling-Dayman, en Papúa Nueva Guinea, un macizo tropical de levantamiento rápido presenta denudación lenta, y permite examinar si la relación lineal entre erosión y meteorización observada en paisajes lentos se mantiene en los rápidos {cite:p}`osterle2024`.

La denudación responde a la incisión de los ríos y a la pendiente, que tardan en ajustarse al levantamiento. Mientras el frente de incisión no alcanza las partes altas, estas conservan el regolito. La tectónica controla el relieve con un retardo que puede ser de cientos de miles a millones de años.

## Deslizamientos, terremotos y medición de tasas

Las tasas con ¹⁰Be en cuarzo detrítico suponen mezcla representativa. Tras un gran terremoto, los deslizamientos aportan material profundo pobre en ¹⁰Be y diluyen la señal, sesgando hacia arriba las tasas aparentes, a la vez que informan sobre la dinámica del sedimento {cite:p}`west2014`.

Por ello conviene muestrear varias fracciones granulométricas y cuencas anidadas, comparar arenas y gravas, y evitar calcular tasas poco después de grandes eventos. La discrepancia entre fracciones es un indicio del aporte de movimientos en masa, que extraen material desde profundidades donde la concentración de ¹⁰Be es baja.

## Regolito, meteorización y movimientos en masa

La meteorización modifica las propiedades mecánicas e hidráulicas y prepara la ladera: reduce la cohesión de la roca, crea contrastes de permeabilidad, conserva discontinuidades en el saprolito y genera minerales de baja resistencia. En las montañas tropicales, los depósitos de ladera resultantes se meteorizan de nuevo y vuelven a fallar, en un ciclo que {cite:t}`aristizabal2005` describen para el Valle de Aburrá.

```{table} Estado del paisaje según el balance de tasas
:name: tab-paisaje

| Condición | Regolito | Química | Proceso dominante | Ejemplo |
|---|---|---|---|---|
| Producción mayor que erosión por largo tiempo | Muy grueso | Agotada, CIA cercano a 100 | Disolución | Cratones y altiplanos tropicales |
| Equilibrio aproximado | Moderado y estable | Intermedia | Reptación, lavado | Cordilleras de erosión moderada |
| Erosión cercana a la producción máxima | Delgado, discontinuo | Poco agotada | Deslizamientos | Frentes orogénicos |
| Erosión mayor que producción | Roca expuesta | Fresca | Caídas, incisión | Cañones |
```

## Superficies antiguas y etapas de paisaje

En los trópicos, las superficies de aplanamiento con corazas ferruginosas o bauxíticas registran largos periodos de erosión muy lenta. Un descenso del nivel de base dispara una ola de incisión que remonta la red: aguas abajo del punto de quiebre los suelos se rejuvenecen y aguas arriba se conservan los mantos viejos. Así, un mismo macizo puede mostrar juntos **paisajes relictos** con regolito grueso y agotado y **paisajes en ajuste** con suelo delgado y minerales frescos. En laderas transitorias, los gradientes geoquímicos dependen de la distancia al punto de quiebre {cite:p}`yoo2007,ferrier2017`.

En las montañas andinas, el levantamiento, la incisión y la actividad volcánica hacen que la mayor parte del paisaje esté fuera del estado estacionario, y que la variabilidad del regolito a escala de ladera sea mayor que la que predice la litología.
