# Meteorización y evolución del paisaje

La meteorización debilita la roca y produce material transportable; la erosión lo retira y expone roca más fresca. El relieve es el resultado de esa interacción, modulada por el levantamiento tectónico y el clima.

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

### Transitorios

La relación entre erosión química $W$ y física $E$ puede ser positiva, negativa o nula según la región. Perturbaciones transitorias de $E$ producen respuestas retrasadas de $W$ y ciclos de histéresis, sin cambiar clima ni litología {cite:p}`ferrier2017`. Un perfil observado no está necesariamente en estado estacionario.

## El clima en la evolución del relieve

En un transecto altitudinal de la Sierra Nevada de California, la meteorización química alcanza su máximo en elevaciones medias; la temperatura la limita arriba y el agua abajo. La erosión física es más rápida donde el saprolito se meteoriza más, y los saprolitos muy alterados están cubiertos por suelos poco alterados {cite:p}`dixon2009`.

La precipitación influye de formas distintas según el proceso dominante. En el desierto de Atacama, la erosión de laderas en roca cambia de ser controlada por sales y polvo en el extremo hiperárido a serlo por procesos ligados a la biota con más lluvia {cite:p}`owen2011`. En las Cascadas de Washington, la denudación milenaria crece linealmente con la precipitación, porque las lluvias intensas disparan deslizamientos en pendientes heredadas de la glaciación {cite:p}`moon2011`. En los ríos, la incisión en roca de cuencas de Hawái aumenta con la precipitación {cite:p}`ferrier2013`, pero está modulada por la resistencia de la roca y el sedimento disponible {cite:p}`sklar2001`.

## Levantamiento rápido y denudación lenta

El levantamiento no garantiza erosión rápida. En el complejo metamórfico de Suckling-Dayman, en Papúa Nueva Guinea, un macizo tropical de levantamiento rápido presenta denudación lenta, y permite examinar si la relación lineal entre erosión y meteorización observada en paisajes lentos se mantiene en los rápidos {cite:p}`osterle2024`.

## Deslizamientos, terremotos y medición de tasas

Las tasas con ¹⁰Be en cuarzo detrítico suponen mezcla representativa. Tras un gran terremoto, los deslizamientos aportan material profundo pobre en ¹⁰Be y diluyen la señal, sesgando hacia arriba las tasas aparentes, a la vez que informan sobre la dinámica del sedimento {cite:p}`west2014`.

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
