# Capacidad de intercambio catiónico y pH

## El complejo de cambio

Las partículas coloidales del suelo (arcillas, óxidos, humus) tienen carga superficial que se compensa con iones de la solución retenidos electrostáticamente. Esos iones pueden ser reemplazados por otros de forma rápida, reversible y en cantidades equivalentes. La **capacidad de intercambio catiónico (CIC)** es la cantidad de carga positiva que el suelo puede retener así, expresada en cmol₍c₎/kg (numéricamente igual a meq/100 g).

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

## Valores por constituyente

```{figure} images/cic_minerales.png
:name: fig-cic
:width: 90%

Intervalos orientativos de CIC de los principales constituyentes.
```

La CIC total depende de la mineralogía, la cantidad de arcilla, la materia orgánica y el pH de medida. La **CIC efectiva** (suma de bases y acidez intercambiable al pH del suelo) es la representativa en suelos ácidos de carga variable; la medida con acetato de amonio a pH 7 la sobrestima.

La evolución mineralógica se refleja directamente en la CIC. En las cronosecuencias de Costa Rica la CIC pasa de 67 ± 12 cmol₍c₎/kg en suelos holocenos dominados por esmectita, a 31 ± 9 en suelos con interestratificados caolinita–esmectita y a 7 ± 6 en suelos del Pleistoceno tardío con halloysita y caolinita {cite:p}`pincus2017`.

## Selectividad

La retención crece con la carga del ion y, a igual carga, con la disminución de su radio hidratado. Una serie típica es

$$\mathrm{Al^{3+} > Ca^{2+} > Mg^{2+} > K^+ \approx NH_4^+ > Na^+}$$

Hay excepciones por encaje geométrico: las vermiculitas y los bordes expandidos de las micas retienen K⁺ y NH₄⁺ con gran selectividad, y la halloysita muestra selectividad por K que se ha atribuido a contaminantes 2:1 y a su estado de hidratación {cite:p}`joussein2005`.

## Saturación de bases

$$V(\%) = 100\,\frac{\mathrm{Ca^{2+} + Mg^{2+} + K^+ + Na^+}}{\mathrm{CIC}}$$

El complemento es la acidez intercambiable (Al³⁺ y H⁺). La saturación de bases distingue suelos como Ultisols (baja) y Alfisols (alta).

## El pH del suelo

El pH se mide en una suspensión de suelo en agua, KCl o CaCl₂. Distingue la **acidez activa** (H⁺ en solución), la **intercambiable** (Al³⁺ y H⁺ en el complejo de cambio) y la **potencial** o titulable. La acidez de reserva es miles de veces mayor que la activa, por lo que el pH está fuertemente amortiguado.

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
