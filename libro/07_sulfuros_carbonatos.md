# Meteorización de sulfuros y carbonatos

Aunque los silicatos dominan en volumen, sulfuros y carbonatos reaccionan mucho más rápido y pueden controlar la química del agua de una cuenca aun cuando ocupan una fracción pequeña de la roca.

## Sulfuros

El más común es la **pirita**, FeS₂, presente en lodolitas negras, rocas metamórficas de bajo grado, zonas mineralizadas y rellenos de falla. En ella el hierro es ferroso y el azufre está reducido; ambos se oxidan.

### Secuencia de reacciones

La oxidación inicial por oxígeno es

$$\mathrm{2FeS_2 + 7O_2 + 2H_2O \rightarrow 2Fe^{2+} + 4SO_4^{2-} + 4H^+}$$

Luego el hierro ferroso se oxida:

$$\mathrm{4Fe^{2+} + O_2 + 4H^+ \rightarrow 4Fe^{3+} + 2H_2O}$$

El Fe³⁺ es un oxidante de la pirita mucho más eficaz que el O₂ a pH bajo:

$$\mathrm{FeS_2 + 14Fe^{3+} + 8H_2O \rightarrow 15Fe^{2+} + 2SO_4^{2-} + 16H^+}$$

Las bacterias acidófilas oxidantes de hierro (*Acidithiobacillus* y afines) aceleran en varios órdenes de magnitud la regeneración del Fe³⁺ y cierran un ciclo autocatalítico. El balance global, con precipitación del hierro, es

$$\mathrm{4FeS_2 + 15O_2 + 14H_2O \rightarrow 4Fe(OH)_3 + 8SO_4^{2-} + 16H^+}$$

Cada mol de pirita libera cuatro moles de protones.

### Consecuencias

```{table} Efectos de la oxidación de sulfuros
:name: tab-sulfuros

| Efecto | Mecanismo | Relevancia |
|---|---|---|
| Drenaje ácido de roca y de minas | H₂SO₄ sin neutralizar | Moviliza Al y metales (Cu, Zn, As, Pb) |
| Aceleración de la hidrólisis | Protones atacan silicatos vecinos | Halos de alteración intensa |
| Minerales secundarios | Jarosita, schwertmannita, goethita, yeso | Colores amarillos y ocres (*gossan*) |
| Expansión y fractura | Los sulfatos ocupan más volumen que el sulfuro | Levantamiento de cimentaciones, desmoronamiento de lutitas |
| Pérdida de resistencia | Disolución de cementos y apertura de poros | Inestabilidad de taludes |
```

En suelos inundados con materia orgánica y sulfato ocurre el proceso inverso: la reducción bacteriana forma sulfuros, y su drenaje posterior genera **suelos sulfatados ácidos**.

### Cuando el sulfuro no se oxida

La profundidad de la alteración y la del frente de oxidación no tienen que coincidir. En filitas grafitosas bajo un perfil laterítico en Malasia, la plagioclasa y la sericita se habían transformado en caolinita mientras la pirita y el grafito permanecían estables, señal de meteorización en condiciones anaerobias; la roca solo podía considerarse fresca unos 65 a 70 m por debajo del frente somero de oxidación {cite:p}`wiesner1999`. Un macizo de color oscuro y aspecto sano puede tener la resistencia de un suelo, y al exponerlo en una excavación la pirita todavía intacta comienza a oxidarse.

## Carbonatos

La calcita (CaCO₃) y la dolomita (CaMg(CO₃)₂) se disuelven de forma esencialmente congruente:

$$\mathrm{CaCO_3 + CO_2 + H_2O \rightleftharpoons Ca^{2+} + 2HCO_3^-}$$
$$\mathrm{CaMg(CO_3)_2 + 2CO_2 + 2H_2O \rightleftharpoons Ca^{2+} + Mg^{2+} + 4HCO_3^-}$$

La reacción es reversible y muy sensible al CO₂: donde el agua desgasifica en una cueva o un manantial precipitan espeleotemas y travertinos. La solubilidad del CO₂ disminuye con la temperatura, pero en el trópico húmedo la respiración del suelo eleva tanto su presión parcial y la escorrentía es tan alta que las tasas de denudación kárstica son elevadas.

### Controles de la tasa

Los experimentos con tabletas de roca enterradas muestran que, a escala global, la precipitación anual es uno de los principales controles de la disolución de carbonatos en el suelo; a escala local, la duración de la saturación y la química del agua del suelo; la duración del experimento y el estado de la superficie de las tabletas también afectan el resultado {cite:p}`hattanji2017`. En la compilación de ríos de {cite:t}`bluth1994`, los carbonatos ocupan el extremo superior de producción de solutos, por encima de lutitas, basaltos, granitos y areniscas a escorrentía comparable.

### Residuo y suelo

Como la disolución no deja producto propio, el suelo sobre calizas se forma con las **impurezas insolubles** (arcillas, óxidos, cuarzo, pedernal) y con aportes externos. Se requiere disolver varios metros de roca para acumular unos centímetros de residuo. La *terra rossa* es un residuo enriquecido en hematita. En un perfil residual sobre caliza en Indiana dominaba la montmorillonita en toda la columna, mientras que en tills de la misma región las arcillas expansivas aumentaban hacia la zona más meteorizada a expensas de ilita y clorita {cite:p}`murray1955`.

### Karst

La disolución a lo largo de discontinuidades genera lapiaz, dolinas, sumideros y cavernas, con drenaje subterráneo. El contacto suelo–roca es extremadamente irregular y el colapso de cavidades en el suelo es un peligro geotécnico frecuente. El término **pseudokarst** se usa para formas semejantes producidas en otras litologías o por procesos mecánicos ({doc}`capítulo 13 <13_dunitas_serpentinitas>`).

## Ácido carbónico o ácido sulfúrico: el balance de carbono

La identidad del ácido cambia el efecto climático de la meteorización.

```{table} Efecto sobre el CO₂ atmosférico según mineral y ácido
:name: tab-balance-co2

| Caso | Reacción resumida | Efecto neto a escala de 10⁵–10⁶ años |
|---|---|---|
| Carbonato + H₂CO₃ | $\mathrm{CaCO_3 + H_2CO_3 \rightarrow Ca^{2+} + 2HCO_3^-}$ | Nulo: el CO₂ vuelve al precipitar el carbonato marino |
| Carbonato + H₂SO₄ | $\mathrm{2CaCO_3 + H_2SO_4 \rightarrow 2Ca^{2+} + 2HCO_3^- + SO_4^{2-}}$ | Fuente de CO₂ |
| Silicato de Ca o Mg + H₂CO₃ | $\mathrm{CaSiO_3 + 2CO_2 + H_2O \rightarrow Ca^{2+} + 2HCO_3^- + SiO_2}$ | Sumidero de CO₂ |
| Silicato + H₂SO₄ | $\mathrm{CaSiO_3 + H_2SO_4 \rightarrow Ca^{2+} + SO_4^{2-} + SiO_2 + H_2O}$ | No consume CO₂ |
```

El desarrollo completo de este balance está en el {doc}`capítulo 18 <18_clima>`.
