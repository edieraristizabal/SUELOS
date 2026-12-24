# Meteorización química

La **meteorización química** transforma la composición de los minerales mediante reacciones con agua, oxígeno, dióxido de carbono y compuestos orgánicos. Antes de describir cada reacción conviene entender qué enlaces se rompen y de dónde vienen los reactivos.

El capítulo sigue el orden lógico del problema: qué enlaces y qué reactivos intervienen, qué reacciones permite la termodinámica, qué tipos de reacción ocurren, quién las facilita y a qué velocidad avanzan.

## Enlaces, agua y protones

En un **enlace iónico** predomina la atracción electrostática entre cationes y aniones (halita, y en buena medida la unión entre Ca²⁺ y CO₃²⁻ en la calcita). En un **enlace covalente** los átomos comparten electrones de forma direccional; el enlace Si–O tiene un carácter aproximadamente mitad covalente y es muy fuerte. Los puentes de hidrógeno y las fuerzas de van der Waals, mucho más débiles, mantienen unidas las capas de varios filosilicatos.

La molécula de agua es **polar**: el oxígeno concentra carga negativa parcial y los hidrógenos carga positiva parcial. Por eso puede rodear iones (**solvatación**) y adherirse a superficies minerales, cuyos enlaces rotos exponen oxígenos con carga negativa y cationes con carga positiva. El agua además se disocia, $\mathrm{H_2O \rightleftharpoons H^+ + OH^-}$, y el **protón** es el ion $\mathrm{H^+}$: un átomo de hidrógeno que ha perdido su único electrón y queda reducido a un núcleo con carga positiva. En agua no existe aislado, sino unido a una molécula de agua como ion hidronio ($\mathrm{H_3O^+}$), aunque por brevedad se escribe $\mathrm{H^+}$. Es la especie que define la acidez: el pH es $-\log a_{\mathrm{H^+}}$, de modo que una solución ácida es una solución con alta actividad de protones. Por su tamaño minúsculo y su carga concentrada, el protón es muy reactivo frente a los oxígenos de la superficie de los minerales, y de ahí viene el llamado ataque protónico (o ácido) a los silicatos.

### Fuentes de acidez

```{table} Fuentes de protones en el regolito
:name: tab-protones

| Fuente | Reacción o mecanismo | Importancia |
|---|---|---|
| CO₂ disuelto | $\mathrm{CO_2 + H_2O \rightleftharpoons H_2CO_3 \rightleftharpoons H^+ + HCO_3^-}$ | Dominante; la respiración eleva el CO₂ del suelo uno o dos órdenes sobre el atmosférico |
| Ácidos orgánicos | Oxálico, cítrico, fúlvicos | Aportan H⁺ y complejan Al y Fe |
| Oxidación de sulfuros | Produce H₂SO₄ | Local, muy agresiva |
| Nitrificación | $\mathrm{NH_4^+ + 2O_2 \rightarrow NO_3^- + 2H^+ + H_2O}$ | Suelos fertilizados |
| Intercambio en raíces | La planta toma cationes y libera H⁺ | Acidificación en la rizosfera |
```

Los microorganismos intervienen además disolviendo o precipitando minerales, cambiando localmente pH y potencial redox, y produciendo polímeros que retienen agua sobre las superficies {cite:p}`cuadros2017`.

## Termodinámica: qué reacciones pueden ocurrir

La dirección de una reacción la determina el cambio de energía libre,

$$\Delta G_r = RT\ln\frac{Q}{K}$$

donde $K$ es la constante de equilibrio y $Q$ el cociente de actividades en la solución. Si $Q<K$ la solución está subsaturada y el mineral tiende a disolverse; si $Q>K$, a precipitar. El **índice de saturación** $SI=\log_{10}(Q/K)$ resume lo mismo. Calcularlo para el agua de un manantial o de un lisímetro indica qué minerales secundarios son estables en ese punto.

Como el agua que circula por el perfil cambia de composición con la profundidad y el tiempo de residencia, un mismo perfil puede favorecer gibbsita en la parte bien lavada y caolinita o esmectita donde el agua se concentra. Los **diagramas de actividad**, con ejes como $\log(a_{K^+}/a_{H^+})$ frente a $\log a_{H_4SiO_4}$, representan esos campos de estabilidad ({numref}`fig-estabilidad`).

La termodinámica dice qué es posible, no qué ocurre ni con qué rapidez: muchas fases estables no precipitan por barreras de nucleación y aparecen antes fases metaestables (ferrihidrita, alófana, sílice amorfa).

## Disolución congruente e incongruente

Una disolución es **congruente** cuando todos los componentes pasan a la solución en la proporción del mineral y no queda residuo sólido. Es **incongruente** cuando parte de los componentes forma un sólido nuevo.

La clasificación por congruencia no coincide con la distinción entre disolución e hidrólisis. **Disolución** e **hidrólisis** describen el mecanismo químico; congruencia e incongruencia describen el balance del producto. La forsterita se disuelve congruentemente mediante ataque protónico, es decir, por hidrólisis; la anortita reacciona incongruentemente y deja caolinita.

La congruencia depende de las condiciones y no solo del mineral. La gibbsita puede disolverse congruentemente en un medio muy ácido; la caolinita se disuelve dejando gibbsita cuando el agua está muy diluida en sílice y precipita a partir de ella cuando la sílice aumenta. El criterio operativo para saber qué ocurre es comparar las relaciones de elementos en el agua con las del mineral: si la relación Si/Na del manantial es menor que la que daría la disolución total de la albita, parte de la sílice ha quedado en un sólido.

Ese razonamiento permite usar el agua como sensor mineralógico. A partir de Na y H₄SiO₄ disueltos, corregidos por lluvia, se puede inferir si la plagioclasa está produciendo esmectita, caolinita o gibbsita en la cuenca.

## Disolución simple

En la disolución simple el agua separa los iones sin transferir protones al producto:

$$\mathrm{NaCl \rightarrow Na^+ + Cl^-} \qquad \mathrm{CaSO_4\cdot 2H_2O \rightarrow Ca^{2+} + SO_4^{2-} + 2H_2O}$$

Las moléculas polares se orientan alrededor de los iones de la superficie, debilitan la atracción del cristal y los arrastran. Halita y yeso desaparecen rápidamente de los perfiles húmedos.

La **disolución de carbonatos** es distinta: el protón se une al carbonato y lo convierte en bicarbonato, de modo que la solubilidad aumenta mucho con la acidez.

$$\mathrm{CaCO_3 + CO_2 + H_2O \rightleftharpoons Ca^{2+} + 2\,HCO_3^-}$$

La **sílice** se disuelve rompiendo puentes Si–O–Si por adición de agua, hasta formar ácido ortosilícico:

$$\mathrm{SiO_2 + 2H_2O \rightleftharpoons H_4SiO_4}$$

Su solubilidad es casi constante entre pH 2 y 8 y aumenta por encima de pH 9; la sílice amorfa es unas veinte veces más soluble que el cuarzo.

```{figure} images/solubilidad_ph.png
:name: fig-solubilidad
:width: 85%

Solubilidad teórica a 25 °C de gibbsita, hidróxido férrico amorfo, sílice amorfa y cuarzo en función del pH (curvas calculadas con constantes termodinámicas estándar, sin complejos orgánicos).
```

La {numref}`fig-solubilidad` explica la geoquímica de las lateritas: en el intervalo de pH de los suelos (4,5 a 8) el Al y el Fe³⁺ son miles a millones de veces menos solubles que la sílice.

## Hidrólisis

Es la reacción más importante para los silicatos y la principal fuente de minerales de arcilla. El protón ($\mathrm{H^+}$, ver la sección «Enlaces, agua y protones») ataca los oxígenos de la superficie y los cationes pasan a la solución.

Debe distinguirse del uso químico general del término, que designa la reacción de un ion con el agua. En meteorización, la hidrólisis de un silicato es el conjunto de protonación, extracción de cationes y ruptura de la red. Su indicio en campo es indirecto: feldespatos opacos y blanquecinos que se rayan con la uña, arcilla en pseudomorfos y, en el agua, bicarbonato como anión principal, porque el protón consumido procede del ácido carbónico y deja su base conjugada en solución.

### Secuencia molecular en un aluminosilicato

1. **Intercambio catiónico superficial.** Los H⁺ sustituyen a K⁺, Na⁺ y Ca²⁺, que ocupan cavidades de la red compensando la carga del Al tetraédrico. Estos cationes no están dentro de los tetraedros; están entre ellos, unidos por enlaces predominantemente iónicos, y por eso salen primero.
2. **Protonación de oxígenos puente.** El protón se enlaza a un oxígeno Si–O–Al o Si–O–Si y le retira densidad electrónica, debilitando y alargando el enlace. Los enlaces Al–O–Si ceden antes que los Si–O–Si.
3. **Ruptura y liberación.** Cuando un tetraedro pierde todos sus puentes se desprende como $\mathrm{H_4SiO_4}$, que sigue siendo un tetraedro de SiO₄, pero aislado y neutro.
4. **Capa lixiviada y precipitación.** Puede quedar transitoriamente una superficie empobrecida en cationes y aluminio. El Al, casi insoluble, precipita con parte de la sílice como mineral secundario.

El Si⁴⁺ y el Al³⁺ no se oxidan ni se reducen en este proceso: conservan su valencia y solo cambian de coordinación y de vecinos.

### Grado de hidrólisis

Para el feldespato potásico, la cantidad de sílice retenida define el producto:

$$\text{(a)}\quad \mathrm{3\,KAlSi_3O_8 + 2H^+ + 12H_2O \rightarrow KAl_3Si_3O_{10}(OH)_2 + 2K^+ + 6H_4SiO_4}$$

$$\text{(b)}\quad \mathrm{2\,KAlSi_3O_8 + 2H^+ + 9H_2O \rightarrow Al_2Si_2O_5(OH)_4 + 2K^+ + 4H_4SiO_4}$$

$$\text{(c)}\quad \mathrm{KAlSi_3O_8 + H^+ + 7H_2O \rightarrow Al(OH)_3 + K^+ + 3H_4SiO_4}$$

La reacción (a) es una **hidrólisis parcial** con producto micáceo o esmectítico (**bisialitización**); la (b), que produce caolinita, es la **monosialitización**; la (c), que solo deja gibbsita, es la **alitización** o hidrólisis total.

Las tres reacciones forman una serie de pérdida creciente de sílice: en (a) se retiene dos tercios de la sílice total liberada por el feldespato entre la mica y la solución (seis de nueve moles pasan al agua), en (b) pasan cuatro de seis y en (c) las tres unidades completas. La relación molar SiO₂/Al₂O₃ del sólido residual baja de 6 en el feldespato a 2 en la mica y en la caolinita ideal 2:2, y a 0 en la gibbsita. De ahí que el índice Ki ({doc}`capítulo 10 <10_indices>`) sirva para leer el grado de hidrólisis alcanzado.

Qué reacción predomina depende de la dilución: el lavado intenso mantiene baja la actividad de H₄SiO₄ y favorece (b) o (c); el agua estancada o la evaporación la elevan y favorecen (a) o la formación de esmectita.

## Hidratación y deshidratación

La **hidratación** incorpora moléculas de agua o grupos hidroxilo a una estructura sólida sin extraer otros componentes:

$$\mathrm{CaSO_4 + 2H_2O \rightleftharpoons CaSO_4\cdot 2H_2O}\quad(\text{anhidrita–yeso})$$
$$\mathrm{Fe_2O_3 + H_2O \rightleftharpoons 2\,FeOOH}\quad(\text{hematita–goethita})$$

Implica cambios de volumen (la anhidrita aumenta cerca de 60 % al pasar a yeso). El hinchamiento de las esmectitas por agua interlaminar y el paso de halloysita de 7 Å a 10 Å son hidrataciones reversibles.

La deshidratación es igualmente relevante en los trópicos. El secado de un saprolito con halloysita de 10 Å elimina irreversiblemente el agua interlaminar y modifica la plasticidad, la granulometría y la densidad máxima de compactación; por eso los ensayos de suelos volcánicos y residuales deben hacerse sin secado previo en horno o comparando ambos procedimientos. La deshidratación lenta de la ferrihidrita y de la goethita contribuye además al enrojecimiento y endurecimiento de horizontes expuestos.

## Oxidación y reducción

En una reacción **redox** se transfieren electrones: quien los cede se **oxida**, quien los recibe se **reduce**. No ocurre una sin la otra. En meteorización importan sobre todo Fe, Mn y S.

La disposición de un par redox a ceder o aceptar electrones se expresa como potencial Eh o como pe = Eh/0,059 V a 25 °C, y su relación con el pH sigue la ecuación de Nernst. Las medidas de Eh en suelos con electrodo de platino son orientativas, porque varios pares coexisten sin equilibrarse entre sí; las especies disueltas (Fe²⁺, Mn²⁺, nitrato, sulfato) suelen informar mejor sobre la etapa redox alcanzada.

### Oxidación del hierro en silicatos

$$\mathrm{2\,Fe_2SiO_4 + O_2 + 6H_2O \rightarrow 4\,FeOOH + 2\,H_4SiO_4}$$

El Fe²⁺ que cede un electrón pasa a Fe³⁺. La carga extra desequilibra el cristal, que la compensa expulsando cationes, y el Fe³⁺, casi insoluble, abandona la red y precipita como un mineral independiente: ferrihidrita primero, después goethita o hematita. El esqueleto restante se destruye o se transforma en arcilla.

La posición del Fe en la estructura condiciona el resultado. En la biotita parte del Fe²⁺ puede oxidarse sin destruir de inmediato la red, compensando la carga por salida de K o pérdida de protones de los hidroxilos, lo que genera la secuencia hacia vermiculita. En olivino y piroxeno la oxidación precipita óxidos sobre la superficie y en fracturas, donde pueden formar recubrimientos que retrasan la disolución si son continuos, o no afectarla si son porosos.

El oxígeno disuelto en agua saturada con la atmósfera es escaso, del orden de 8 a 9 mg/L, mientras que la roca ferromagnesiana contiene grandes cantidades de Fe²⁺. El frente de oxidación avanza por tanto solo tan rápido como se renueve el agua o difunda el gas, y suele ser nítido.

### Reducción y papel de los microorganismos

El agua por sí sola no reduce el hierro. Se requieren un **donante de electrones** (materia orgánica), ausencia de aceptores más favorables y, en la práctica, microorganismos que catalicen la transferencia. En un suelo saturado el O₂ se difunde unas diez mil veces más lentamente que en el aire; las bacterias aerobias lo consumen respirando

$$\mathrm{CH_2O + O_2 \rightarrow CO_2 + H_2O}$$

y, agotado el O₂, otras usan como **aceptor terminal de electrones** los siguientes en rendimiento energético.

```{table} Secuencia de aceptores de electrones al disminuir el potencial redox
:name: tab-redox

| Orden | Aceptor | Producto reducido | Rasgo en el suelo |
|---|---|---|---|
| 1 | O₂ | H₂O | Suelo oxidado |
| 2 | NO₃⁻ | N₂, N₂O | Desnitrificación |
| 3 | Mn⁴⁺ | Mn²⁺ | Disuelve nódulos negros |
| 4 | Fe³⁺ | Fe²⁺ | Colores grises, hierro móvil |
| 5 | SO₄²⁻ | H₂S | Sulfuros, olor |
| 6 | CO₂ | CH₄ | Metanogénesis |
```

La reducción del hierro puede escribirse como

$$\mathrm{4\,FeOOH + CH_2O + 8H^+ \rightarrow 4\,Fe^{2+} + CO_2 + 7H_2O}$$

Consume protones, por lo que los suelos ácidos inundados elevan su pH.

```{figure} images/eh_ph_hierro.png
:name: fig-ehph
:width: 80%

Diagrama Eh–pH simplificado del sistema Fe–H₂O a 25 °C, con Fe disuelto 10⁻⁶ mol/L. Las líneas discontinuas delimitan la estabilidad del agua.
```

### Ciclos redox, moteados y nódulos

Con un nivel freático fluctuante, el Fe²⁺ generado en la estación húmeda migra por difusión o flujo lateral y vuelve a oxidarse donde entra aire (canales de raíces, macroporos, borde de la zona saturada). El resultado son zonas empobrecidas grises y acumulaciones rojas. Los nódulos crecen pese a las inundaciones repetidas por tres razones: la precipitación por oxidación es rápida y la disolución reductora de óxidos cristalinos es lenta; el interior de un nódulo denso permanece poco accesible a microorganismos y materia orgánica; y las superficies de óxidos ya formados catalizan la oxidación de nuevo Fe²⁺.

La frecuencia y duración de la saturación determinan el patrón. Saturaciones breves producen moteados tenues alrededor de poros; saturaciones estacionales largas, con aporte lateral de Fe, producen plintita y, si el nivel desciende de forma permanente, corazas; la saturación casi continua exporta el hierro y deja horizontes grises. La posición del Fe empobrecido informa sobre el sentido del flujo: halos grises alrededor de raíces indican reducción en el poro con materia orgánica fresca, y revestimientos rojos en los poros de una matriz gris, entrada de oxígeno por ellos.

Los nódulos de Fe y Mn conservan además relictos del material en que crecieron. Su datación por (U–Th)/He ha permitido asignar edades de millones de años a corazas, con la precaución de que un mismo nódulo reúne varias generaciones de óxidos.

### ¿Goethita o hematita?

Ambas derivan con frecuencia de la ferrihidrita. La **hematita** (α-Fe₂O₃, roja) se favorece por temperatura alta, baja actividad del agua, pH cercano a la neutralidad, poca materia orgánica y liberación rápida de Fe. La **goethita** (α-FeOOH, amarilla) se favorece por humedad persistente, temperaturas menores, abundante materia orgánica y Al en solución. Se distinguen por color, difracción de rayos X, espectroscopía de reflectancia y propiedades térmicas y magnéticas {cite:p}`churchman2012`.

La sustitución de Al por Fe en la estructura de ambos óxidos es una segunda señal: aumenta en goethitas de suelos muy lavados y desilicificados, donde la actividad de Al es alta, y modifica los parámetros de celda medibles por difracción. La relación hematita/(hematita + goethita) se ha usado como indicador paleoclimático, pero debe aplicarse con cautela porque la goethita también se forma a partir de hematita cuando las condiciones se vuelven más húmedas, y el color superficial puede ser posterior al perfil que lo contiene.

En términos mecánicos, los óxidos actúan como cemento entre partículas de arcilla. Su disolución reductora bajo un embalse, un relleno sanitario o una fuga de agua residual puede debilitar la microestructura.

## El papel de los organismos

La meteorización en el suelo ocurre en un medio biológico {cite:p}`finlay2020`. Los efectos se suman a escalas muy distintas.

```{table} Mecanismos biológicos de meteorización
:name: tab-biologica

| Escala | Mecanismo | Efecto |
|---|---|---|
| Nanómetros a micrómetros | Exudados, polímeros extracelulares y biopelículas en contacto con el mineral | Microambientes de pH y saturación distintos de la solución |
| Micrómetros | Hifas de hongos micorrícicos que secretan ácidos y penetran granos | Poros tubulares y transporte de nutrientes a la planta {cite:p}`jongmans1997` |
| Rizosfera | Extracción de cationes, liberación de H⁺ y CO₂ | Mantiene la subsaturación; acidifica |
| Perfil | Respiración que eleva el CO₂; macroporos; bioturbación | Más ácido carbónico, más flujo, más mezcla |
| Paisaje | Evapotranspiración que regula el agua que atraviesa el perfil; ciclado de Si y bases | Cambia el balance de solutos {cite:p}`lucas1993` |
```

La magnitud de la contribución biológica sigue discutiéndose, porque es difícil separarla de la abiótica: los organismos alteran precisamente las variables (pH, ligandos, flujo, saturación) que aparecen en las leyes abióticas {cite:p}`finlay2020,cuadros2017`.

## Complejación y quelación

Los aniones orgánicos forman complejos con Al³⁺ y Fe³⁺ que permanecen solubles en condiciones en las que estos metales precipitarían. Aceleran la disolución al retirar productos y desestabilizar la superficie, y transportan metales hacia abajo, donde la degradación microbiana del ligando los libera (podzolización).

El oxalato y el citrato forman anillos quelato con Al³⁺, mucho más estables que los complejos con un solo punto de unión. Los ligandos actúan de dos maneras: adsorbidos en la superficie, polarizan y debilitan los enlaces metal–oxígeno; en solución, reducen la actividad del metal libre y aumentan el grado de subsaturación. El efecto es notable para fases ricas en Al y Fe y menor para el cuarzo.

El transporte termina cuando la relación metal/carbono del complejo aumenta hasta que precipita, o cuando los microorganismos degradan el ligando. En la podzolización esto crea la secuencia E blanco sobre Bh y Bs. En el trópico se reconoce en arenas cuarzosas mal drenadas, donde los podzoles gigantes pueden tener horizontes eluviales de varios metros.

## Comparación de procesos

```{table} Procesos químicos, productos y formación de arcillas
:name: tab-comparacion

| Proceso | Qué hace | Sólido residual | ¿Genera filosilicatos? |
|---|---|---|---|
| Disolución simple | Separa iones | Ninguno | No |
| Carbonatación de carbonatos | Protona el CO₃²⁻ | Solo impurezas | No (libera arcillas heredadas) |
| Hidrólisis de silicatos | Extrae cationes y rompe la red | Arcillas, óxidos | Sí, es la vía principal |
| Oxidación–reducción | Cambia la valencia de Fe, Mn, S | Óxidos, oxihidróxidos | Indirectamente: desestabiliza silicatos |
| Hidratación | Añade agua a la estructura | Fase hidratada | No por sí sola |
| Complejación | Mantiene Al y Fe en solución | Redistribución | Indirectamente |
```

Los óxidos e hidróxidos de hierro y aluminio comparten con las arcillas el tamaño de partícula (menor de 2 µm), pero **no son filosilicatos**: carecen de láminas de tetraedros de sílice. Conviene distinguir *fracción arcilla* (criterio de tamaño) de *mineral de arcilla* (criterio estructural).

## Cinética: a qué velocidad ocurren

### Leyes de velocidad

Para la disolución de un mineral se usa con frecuencia una expresión de la forma

$$r = A\;k_0\,e^{-E_a/RT}\;a_{H^+}^{\,n}\;\left(1-\left(\frac{Q}{K}\right)^{p}\right)^{q}$$

con $A$ el área reactiva, $k_0$ y $E_a$ los parámetros de Arrhenius, $n$ el orden respecto al protón y $p$, $q$ exponentes empíricos. La disolución de la mayoría de los silicatos tiene tres regímenes según el pH: ácido ($n>0$), neutro (casi independiente) y básico (dependiente de OH⁻). El factor entre paréntesis, derivado de la teoría del estado de transición, anula la tasa en el equilibrio.

```{figure} images/cinetica.png
:name: fig-cinetica
:width: 98%

Izquierda: dependencia de la constante cinética con la temperatura para tres energías de activación. Derecha: factor de afinidad en su forma más simple. Curvas calculadas con las ecuaciones del texto.
```

Los parámetros publicados se refieren a una superficie, un intervalo de pH y de temperatura concretos, y no deben combinarse de fuentes distintas sin verificar las unidades y la normalización por área (área BET o área geométrica, que pueden diferir en órdenes de magnitud). Las energías de activación aparentes de la disolución de silicatos son mayores que las típicas de difusión en agua (unos 20 kJ/mol), lo que en el laboratorio se interpreta como control por reacción de superficie. La forma simple $1-Q/K$ no reproduce bien varios experimentos cerca del equilibrio, donde la velocidad cae antes de lo previsto; de ahí los exponentes empíricos $p$ y $q$.

### Qué controla el paso lento

Hay dos casos extremos. En el control por **reacción de superficie**, el desprendimiento de iones es lento y la composición del agua en la interfaz es la de la solución. En el control por **transporte**, la reacción es rápida y la velocidad la fija la llegada de agua fresca o la difusión a través de capas. En el campo abunda el segundo: la escorrentía y el tiempo de residencia del agua determinan si la solución se acerca a la saturación {cite:p}`maher2014`.

Un criterio útil es el **número de Damköhler**, la razón entre el tiempo de residencia del agua y el tiempo que tarda la reacción en acercarla al equilibrio. Si es mucho menor que uno, el agua sale subsaturada y el flujo exportado es proporcional a la tasa de reacción y al área: régimen cinético. Si es mucho mayor que uno, el agua sale casi saturada y el flujo es proporcional al caudal: régimen de transporte. En el segundo caso, duplicar la temperatura o el área tiene poco efecto, mientras que duplicar la recarga casi duplica el flujo {cite:p}`maher2014`.

En un mismo perfil pueden coexistir ambos regímenes: macroporos con agua rápida y diluida, y microporos con agua casi estancada y saturada, comunicados por difusión.

### ¿Capa lixiviada o disolución y reprecipitación?

Sobre las superficies alteradas de silicatos se observa una capa rica en sílice. La interpretación clásica es una **capa lixiviada**: los cationes salen por difusión y la red residual controla la tasa. La alternativa es la **disolución congruente en la interfaz seguida de precipitación inmediata** de sílice amorfa. Observaciones a escala nanométrica muestran interfaces químicamente abruptas, compatibles con el segundo mecanismo, tanto en muestras naturales como experimentales {cite:p}`hellmann2012`. La cuestión importa porque determina qué ley de velocidad extrapolar del laboratorio al campo.

En el modelo de capa lixiviada la velocidad de liberación de cationes decrece con la raíz del tiempo mientras la capa engruesa, hasta que la disolución de la capa iguala su producción. En el modelo interfacial la disolución y la precipitación están acopladas en una película de fluido de espesor nanométrico, cuya composición puede diferir mucho de la del agua de poro; la porosidad de la sílice formada controla entonces el acceso a la superficie fresca. El segundo modelo explica que la saturación local respecto a sílice amorfa se alcance aunque la solución global esté muy diluida {cite:p}`hellmann2012`. No hay consenso cerrado, y es posible que ambos mecanismos operen en condiciones distintas.

### Del laboratorio al campo

Las tasas de campo suelen ser varios órdenes de magnitud menores que las experimentales {cite:p}`white2003,wilson2004`. Las causas propuestas se suman: el área medida por adsorción de gas no es el área realmente mojada y reactiva; las soluciones de poro están cerca de la saturación; los recubrimientos secundarios aíslan la superficie; los sitios más reactivos se consumen primero; y el agua solo fluye por una parte de la porosidad.

La dependencia de la tasa con la edad puede aproximarse por una ley de potencia, con tasas por unidad de área que disminuyen al pasar de experimentos de semanas a suelos de millones de años {cite:p}`white2003`. Parte de esa tendencia es real (agotamiento y recubrimiento) y parte es consecuencia de promediar sobre periodos largos con condiciones cambiantes.

La consecuencia para el modelado es que las constantes de laboratorio no deben introducirse sin corrección en un modelo de paisaje o de clima. Los modelos de transporte reactivo que representan explícitamente flujo, saturación, precipitación secundaria y área mojada reducen la discrepancia, pero requieren calibrar el área reactiva, que sigue siendo el parámetro menos restringido.

## Controles de la velocidad

**Temperatura.** La constante cinética sigue la ley de Arrhenius, $k = A e^{-E_a/RT}$. Con energías de activación de 50 a 80 kJ/mol, un aumento de 10 °C cerca de 20 °C multiplica la tasa por dos o tres. **Agua.** Controla la saturación; muchas reacciones de campo están limitadas por el transporte de solutos y no por la cinética de superficie {cite:p}`maher2014`. **pH.** La disolución de silicatos tiene un mínimo cerca de la neutralidad y aumenta en medio ácido y alcalino. **Mineralogía, área reactiva y edad.** Las tasas medidas en campo son menores que las de laboratorio en varios órdenes de magnitud y decrecen con la duración de la exposición, por agotamiento de sitios reactivos, recubrimientos secundarios y soluciones cercanas al equilibrio {cite:p}`white2003`.

Una revisión general de estos controles y de su expresión en perfiles tropicales puede consultarse en {cite:t}`formoso2006`.
