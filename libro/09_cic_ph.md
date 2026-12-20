# Capacidad de intercambio catiónico y pH

## El complejo de cambio

Las partículas coloidales del suelo (arcillas, óxidos, humus) tienen carga superficial que se compensa con iones de la solución retenidos electrostáticamente. Esos iones pueden ser reemplazados por otros de forma rápida, reversible y en cantidades equivalentes. La **capacidad de intercambio catiónico (CIC)** es la cantidad de carga positiva que el suelo puede retener así, expresada en cmol₍c₎/kg (numéricamente igual a meq/100 g).

El intercambio es la cara rápida de la meteorización: mientras la disolución de minerales tarda años o milenios, los cationes adsorbidos se equilibran con la solución en minutos. Actúa como un depósito intermedio que amortigua la composición del agua, sostiene la nutrición vegetal entre pulsos de lluvia y retiene contaminantes. Las reacciones se describen con coeficientes de selectividad, por ejemplo el de Gapon o el de Vanselow, que relacionan las fracciones en el complejo con las actividades en solución.

## Origen de la carga

La **carga permanente** proviene de la sustitución isomórfica. La **carga variable** se origina en grupos hidroxilo de bordes, superficies de óxidos y grupos carboxílicos y fenólicos del humus, que ganan o pierden protones según el pH:

$$\mathrm{\equiv S{-}OH_2^+ \;\rightleftharpoons\; \equiv S{-}OH + H^+ \;\rightleftharpoons\; \equiv S{-}O^- + 2H^+}$$

El pH al que la carga neta de la superficie es cero se llama **punto de carga cero (PCC)**. Por debajo la superficie es positiva y retiene aniones; por encima es negativa y retiene cationes.

```{figure} images/carga_ph.png
:name: fig-carga
:width: 90%

Comportamiento esquemático de la carga superficial frente al pH.
```

Los óxidos de Fe y Al tienen PCC entre 7 y 9. Por eso un horizonte ferrálico muy meteorizado y pobre en materia orgánica puede tener más capacidad de intercambio **aniónico** que catiónico, y su pH en KCl puede superar el pH en agua.

### La doble capa eléctrica

Los cationes que compensan la carga no forman una capa rígida. Una parte queda adherida a la superficie como complejos de **esfera interna** (sin agua entre ion y superficie, retención fuerte y específica) o de **esfera externa** (con su agua de hidratación); el resto se distribuye en una **capa difusa** cuyo espesor disminuye al aumentar la concentración de electrolito y la valencia de los iones. En agua pura y con Na⁺ las capas difusas son gruesas, las partículas se repelen y la arcilla **se dispersa**; con Ca²⁺ o Al³⁺, o con salinidad, se comprimen y la arcilla **flocula**. Este mecanismo controla la erosión interna y la dispersibilidad de suelos sódicos, y explica que el agua de lluvia, muy diluida, movilice arcilla en la argiluviación.

El espesor característico de la capa difusa (longitud de Debye) es del orden de 10 nm en una solución 0,001 M de un electrolito monovalente y de 1 nm en una 0,1 M. En el potencial que rige la interacción entre partículas, la repulsión de las dobles capas compite con la atracción de van der Waals: cuando las capas son delgadas domina la atracción y hay floculación.

## Valores por constituyente

```{figure} images/cic_minerales.png
:name: fig-cic
:width: 90%

Intervalos orientativos de CIC de los principales constituyentes.
```

La CIC total depende de la mineralogía, la cantidad de arcilla, la materia orgánica y el pH de medida. La **CIC efectiva** (suma de bases y acidez intercambiable al pH del suelo) es la representativa en suelos ácidos de carga variable; la medida con acetato de amonio a pH 7 la sobrestima.

La evolución mineralógica se refleja directamente en la CIC. En las cronosecuencias de Costa Rica la CIC pasa de 67 ± 12 cmol₍c₎/kg en suelos holocenos dominados por esmectita, a 31 ± 9 en suelos con interestratificados caolinita–esmectita y a 7 ± 6 en suelos del Pleistoceno tardío con halloysita y caolinita {cite:p}`pincus2017`.

### Cómo se mide la CIC y por qué importa el método

```{table} Métodos frecuentes
:name: tab-metodos-cic

| Método | pH de medida | Qué representa | Uso recomendado |
|---|---|---|---|
| Acetato de amonio 1 M | 7 | CIC potencial; incluye carga generada al subir el pH | Comparación y clasificación (WRB, Soil Taxonomy) |
| Acetato de sodio | 8,2 | Potencial en suelos calcáreos | Zonas áridas |
| Suma de cationes (bases + acidez extraíble con KCl) | El del suelo | CIC efectiva | Suelos ácidos de carga variable |
| Cloruro de bario, cobre-trietilendiamina u otros sin tampón | El del suelo | Efectiva | Estudios mineralógicos |
```

En suelos de carga variable las diferencias son grandes: en suelos ándicos la CIC efectiva puede ser la cuarta parte de la medida a pH 8,2 {cite:p}`mcdaniel2012`. Para expresar la CIC **por kilogramo de arcilla** se divide por la fracción de arcilla, tras descontar el aporte de la materia orgánica; por eso los umbrales diagnósticos, como el de menos de 16 cmol₍c₎/kg de arcilla del horizonte ferrálico {cite:p}`wrb2022`, se aplican en horizontes con poco humus.

### Ejemplo

Un horizonte con 45 % de arcilla, 0,6 % de carbono orgánico y CIC (pH 7) de 5,8 cmol₍c₎/kg de suelo tiene, sin corregir, 5,8/0,45 = 12,9 cmol₍c₎/kg de arcilla: cumple el umbral ferrálico y es coherente con una mineralogía de caolinita y óxidos.

Si no se descuenta la materia orgánica, el resultado puede cambiar de categoría. Con 0,6 % de carbono (cerca de 1 % de materia orgánica) y una contribución supuesta del orden de 200 cmol₍c₎/kg de materia orgánica a pH 7, esta aportaría unos 2 cmol₍c₎/kg de suelo; la fracción mineral quedaría en 3,8 y la CIC de la arcilla en unos 8 cmol₍c₎/kg. El cálculo muestra por qué en horizontes superficiales ricos en humus la CIC por kilogramo de arcilla no informa sobre la mineralogía.

## Selectividad

La retención crece con la carga del ion y, a igual carga, con la disminución de su radio hidratado. Una serie típica es

$$\mathrm{Al^{3+} > Ca^{2+} > Mg^{2+} > K^+ \approx NH_4^+ > Na^+}$$

Hay excepciones por encaje geométrico: las vermiculitas y los bordes expandidos de las micas retienen K⁺ y NH₄⁺ con gran selectividad, y la halloysita muestra selectividad por K que se ha atribuido a contaminantes 2:1 y a su estado de hidratación {cite:p}`joussein2005`.

Una consecuencia de la dependencia con la concentración es el **efecto de la dilución**: al diluirse el agua, el complejo de cambio prefiere aún más los iones de mayor carga, y al concentrarse aumenta la proporción de Na. La relación de adsorción de sodio, $SAR = \mathrm{Na^+}/\sqrt{(\mathrm{Ca^{2+}+Mg^{2+}})/2}$ en meq/L, predice por ello el riesgo de sodificación y dispersión a partir del agua.

Algunos iones no se comportan como intercambiables. El fosfato, el fluoruro y muchos metales pesados forman complejos de esfera interna en óxidos y alófana y quedan retenidos de forma poco reversible. La retención de fosfato es por eso un criterio diagnóstico de las propiedades ándicas.

## Saturación de bases

$$V(\%) = 100\,\frac{\mathrm{Ca^{2+} + Mg^{2+} + K^+ + Na^+}}{\mathrm{CIC}}$$

El complemento es la acidez intercambiable (Al³⁺ y H⁺). La saturación de bases distingue suelos como Ultisols (baja) y Alfisols (alta).

El valor depende del método elegido para la CIC: con la CIC a pH 7 la saturación es menor que con la CIC efectiva, porque el denominador incluye carga que no existe al pH del suelo. Los sistemas de clasificación especifican cuál usar, y mezclar ambos conduce a errores de clasificación. En suelos con carbonatos o sales, las bases solubles deben descontarse para no obtener saturaciones superiores al 100 %.

## El pH del suelo

El pH se mide en una suspensión de suelo en agua, KCl o CaCl₂. Distingue la **acidez activa** (H⁺ en solución), la **intercambiable** (Al³⁺ y H⁺ en el complejo de cambio) y la **potencial** o titulable. La acidez de reserva es miles de veces mayor que la activa, por lo que el pH está fuertemente amortiguado.

La medida en agua refleja las condiciones más próximas a las de campo, pero varía con la concentración de sales; en CaCl₂ 0,01 M la variación es menor y en KCl 1 M se desplaza el Al intercambiable y se obtiene un valor más bajo. La relación suelo:solución debe indicarse. En campo, el pH cambia con la estación, con la posición respecto a las raíces y con la saturación, y la reducción de Fe tiende a elevarlo.

### Por qué el aluminio acidifica

El Al³⁺ polariza las moléculas de agua que lo rodean hasta que ceden protones:

$$\mathrm{Al(H_2O)_6^{3+} \rightleftharpoons Al(OH)(H_2O)_5^{2+} + H^+}$$
$$\mathrm{Al(OH)(H_2O)_5^{2+} \rightleftharpoons Al(OH)_2(H_2O)_4^{+} + H^+}$$
$$\mathrm{Al(OH)_2(H_2O)_4^{+} \rightleftharpoons Al(OH)_3 + H^+ + 4H_2O}$$

Cada Al³⁺ que precipita como hidróxido libera tres protones. El Fe³⁺ reacciona igual, pero hidroliza y precipita ya a pH bajo, de modo que genera acidez en el momento de la oxidación y no queda como reserva intercambiable; el Al³⁺ permanece en el complejo de cambio y es el responsable de la toxicidad por debajo de pH 5,5.

### Sistemas amortiguadores

```{figure} images/amortiguadores_ph.png
:name: fig-buffer
:width: 95%

Intervalos aproximados en los que domina cada sistema amortiguador.
```

Cada sistema consume protones hasta agotar su reserva y el pH desciende entonces al nivel del siguiente: carbonatos (cerca de 8 a 6,5), meteorización de silicatos (amortiguación lenta en un amplio intervalo), intercambio catiónico (hasta alrededor de 5), aluminio (por debajo de 5) y hierro (por debajo de 3,5 a 4). La capacidad de cada sistema es la cantidad de ácido que puede neutralizar; su intensidad, la velocidad con la que lo hace. Los silicatos tienen capacidad enorme e intensidad baja, de modo que no evitan una acidificación rápida.

Para el geólogo, el interés está en que el pH del agua de poro permite inferir qué reserva se está consumiendo en cada profundidad. Un perfil donde el pH baja hacia arriba de 6,5 a 4,5 ha agotado los minerales que amortiguaban en la parte superior y conserva reservas en la base.

### Complejos de cambio en la práctica

La **saturación de aluminio**, $100\,\mathrm{Al^{3+}/(bases + Al^{3+} + H^+)}$, es en suelos tropicales un mejor indicador de limitación que el pH solo: con pH menor de 5,2 a 5,5 el Al intercambiable ocupa una fracción rápidamente creciente y resulta tóxico para las raíces. El encalado funciona porque el HCO₃⁻ y el OH⁻ precipitan el Al como hidróxido, y el Ca²⁺ ocupa los sitios liberados.

La dosis de cal se calcula a menudo a partir del Al intercambiable, en equivalentes, multiplicado por un factor de eficiencia, y no para alcanzar pH neutro. En suelos de carga variable el encalado aumenta además la CIC efectiva, porque genera carga negativa al subir el pH.

### ΔpH y signo de la carga

La diferencia $\Delta pH = pH_{KCl} - pH_{H_2O}$ es normalmente negativa (carga neta negativa). Valores cercanos a cero o positivos indican carga neta nula o positiva, propia de horizontes ricos en óxidos y muy pobres en materia orgánica. Permite estimar en campo si el suelo retendrá nitrato y sulfato.

A partir de ambas medidas se estima el punto de carga neta nula como $2\,pH_{KCl} - pH_{H_2O}$. Es una aproximación útil para suelos ricos en óxidos; no sustituye las curvas de titulación a varias concentraciones de electrolito.

## Acidez y material parental

Una paradoja aparente es que los suelos sobre granitos ricos en feldespato potásico sean ácidos. El K⁺ es monovalente, se retiene débilmente, se lixivia o queda fijado en filosilicatos y en la biomasa, y representa una fracción pequeña de las bases de cambio. El pH refleja el balance entre el suministro de ácidos y el de cationes básicos: con lavado intenso, incluso las rocas básicas originan suelos ácidos, aunque su mayor reserva de Ca y Mg y sus arcillas retardan el proceso. Los suelos sobre ultramáficas suelen tener pH cercano a la neutralidad mientras conservan minerales de Mg y se acidifican al agotarlos; su baja fertilidad se debe además al exceso de Mg frente a Ca y a la presencia de Ni y Cr ({doc}`capítulo 13 <13_dunitas_serpentinitas>`).

```{table} Tendencias de pH, CIC y bases según el estado de meteorización
:name: tab-estados

| Estado | Arcillas dominantes | CIC de la arcilla | pH típico | Saturación de bases |
|---|---|---|---|---|
| Incipiente | Heredadas, esmectita, vermiculita | Alta | 5,5–7,5 | Alta |
| Intermedio | Interestratificados, halloysita, caolinita | Media | 4,5–6 | Media a baja |
| Avanzado | Caolinita, goethita, hematita, gibbsita | Muy baja | 4,5–6 (ΔpH puede invertirse) | Baja |
```

## Carbono orgánico y superficies minerales

Las fases de orden de corto alcance (alófana, ferrihidrita, complejos organometálicos) tienen gran superficie reactiva y protegen la materia orgánica de la descomposición. A escala de Estados Unidos, son más abundantes y se correlacionan más con el carbono orgánico donde coinciden clima húmedo y minerales primarios abundantes {cite:p}`slessarev2022`. En laderas, un modelo de balance de masa predice que existe una tasa de erosión óptima para su abundancia: con erosión rápida no hay tiempo de formarlas y con erosión lenta maduran a arcillas cristalinas {cite:p}`roering2023`.

La estabilización ocurre por adsorción directa sobre superficies, por formación de complejos con Al y Fe y por inclusión dentro de microagregados. Los tres mecanismos dependen de la mineralogía, de modo que dos suelos con la misma entrada de carbono pueden almacenar cantidades muy distintas. La disolución reductora de óxidos o el aumento del pH por encalado pueden liberar carbono antes protegido.

La relación es de doble vía: el carbono aporta carga variable y por tanto CIC, sobre todo en horizontes superficiales de suelos muy meteorizados, donde la materia orgánica puede proporcionar la mayor parte de la capacidad de intercambio. La pérdida del horizonte A por erosión elimina así la principal reserva de nutrientes.
