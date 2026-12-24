# Suelos lateríticos

Las lateritas son los productos más evolucionados de la meteorización y algunos de los materiales más antiguos expuestos en los continentes. Forman suelos, corazas que sostienen mesetas y yacimientos de Al, Fe, Ni, Co, Mn, Au y elementos de tierras raras.

Este capítulo precisa la terminología, explica la desilicificación y la redistribución del hierro, describe el perfil, separa los controles del Fe y el Al, discute cómo se fechan y cuánto tardan, y cierra con los depósitos de níquel y las implicaciones geotécnicas.

## Terminología

El término **laterita** se ha usado para cosas tan distintas que conviene precisar.

```{table} Vocabulario de los materiales ferralíticos
:name: tab-terminos-laterita

| Término | Definición |
|---|---|
| Laterita (sentido geoquímico) | Producto de meteorización intensa enriquecido en Fe y Al respecto a la roca: goethita, hematita, hidróxidos de Al, caolinita y cuarzo residual |
| Plintita | Material rico en Fe, pobre en humus, que endurece irreversiblemente con ciclos de humectación y secado |
| Petroplintita, ferricreta, coraza (*cuirasse*; *canga* sobre formaciones de hierro bandeado) | Material ya endurecido |
| Bauxita | Residuo dominado por gibbsita, boehmita o diásporo |
| Latosol, Oxisol, Ferralsol | Categorías de suelo; no implican coraza |
| *Stone line* | Nivel de gravas, nódulos o cuarzo entre el suelo superficial y el saprolito |
```

La definición química más citada es la de {cite:t}`schellmann1981`: las lateritas son productos de meteorización subaérea intensa en los que el contenido de Fe o Al es mayor, y el de Si menor, que en la roca parental simplemente caolinizada. Fijar el límite respecto a la roca caolinizada, y no respecto a la roca fresca, evita llamar laterita a cualquier saprolito rojo. En geotecnia se emplea además para suelos residuales muy meteorizados, pobres en sílice, con concentración de sesquióxidos y algún grado de cementación {cite:p}`blight1997,aristizabal2011`. Los **sesquióxidos** agrupan óxidos, oxihidróxidos e hidróxidos de Fe y Al (y, por extensión en este uso, de Mn), que condicionan el color, las propiedades físicas y químicas y la clasificación del suelo.

## Cómo se forman

La **ferralitización** combina hidrólisis intensa, **desilicificación** y acumulación residual durante 10⁵ a 10⁷ años. Exige calor, excedente de agua, drenaje al menos estacional y una superficie que se erosione más despacio de lo que avanza la meteorización.

El balance de agua es el motor. Cada litro que atraviesa el perfil exporta unos pocos miligramos de sílice, de modo que disolver los silicatos de varios metros de roca requiere el paso acumulado de una columna de agua enorme. Con una infiltración de centenares de milímetros al año, eso significa tiempos de cientos de miles a millones de años. Esta aritmética explica que las lateritas maduras se asocien a superficies antiguas y que el clima actual de un sitio no baste para predecir su presencia.

### La desilicificación paso a paso

$$\mathrm{2\,KAlSi_3O_8 + 2H^+ + 9H_2O \rightarrow Al_2Si_2O_5(OH)_4 + 2K^+ + 4H_4SiO_4}$$
$$\mathrm{Al_2Si_2O_5(OH)_4 + 5H_2O \rightarrow 2\,Al(OH)_3 + 2\,H_4SiO_4}$$

La segunda reacción solo avanza si la actividad de H₄SiO₄ permanece por debajo del equilibrio caolinita–gibbsita, del orden de 10⁻⁵ a 10⁻⁴ mol/L a 25 °C según las constantes adoptadas. Por eso la gibbsita abunda en posiciones muy bien drenadas y la caolinita donde el agua se demora.

El paso de caolinita a gibbsita reduce además el volumen sólido y crea porosidad, lo que favorece el drenaje y refuerza la propia desilicificación. La reacción inversa (resilicificación) ocurre cuando agua rica en sílice invade material gibbsítico, por ascenso del nivel freático o aporte lateral, y genera caolinita secundaria dentro de bauxitas y corazas.

### La vegetación frena la desilicificación

La geoquímica inorgánica no basta. En la Amazonia central, la caolinita se mantiene en los horizontes superiores, por encima de materiales gibbsíticos, porque la selva recicla sílice: las raíces la extraen en profundidad y la hojarasca la devuelve a la superficie, donde alimenta la resilicificación {cite:p}`lucas1993`. Es un ejemplo de cómo la biota invierte el gradiente que predeciría un lavado descendente.

La sílice biológica circula en forma de fitolitos, mucho más solubles que el cuarzo. El flujo anual que las plantas devuelven al suelo puede ser comparable o superior al que exporta el drenaje, de modo que la deforestación interrumpe el reciclaje y puede alterar el equilibrio mineral en la parte superior del perfil a escala de siglos.

### Enriquecimiento relativo y absoluto

El enriquecimiento en Fe o Al tiene dos componentes: **relativo**, porque otros elementos salen, y **absoluto**, porque Fe o Al llegan desde otra parte del perfil o de la ladera. Se separan con el factor τ respecto a un elemento inmóvil ({doc}`capítulo 10 <10_indices>`): τ_Fe ≈ 0 indica acumulación puramente residual; τ_Fe > 0, importación. Cabe esperar τ_Fe positivo en zonas de acumulación (moteados densos, corazas de pie de ladera) y negativo en las zonas pálidas.

Como ejemplo, una coraza con el doble de Fe₂O₃ que el saprolito puede haberse formado sin importar un solo átomo de Fe si la masa total se redujo a la mitad. Solo si la concentración crece más que la del Zr hay aporte externo. La distinción decide dónde buscar la fuente: en el mismo perfil, en unidades desaparecidas por erosión o en la ladera situada encima.

## El perfil

```{figure} images/perfil_laterita.png
:name: fig-laterita
:width: 98%

Perfil laterítico completo. La coraza puede faltar o haber sido exhumada.
```

```{table} Unidades del perfil de abajo hacia arriba
:name: tab-unidades-laterita

| Unidad | Rasgos | Proceso dominante |
|---|---|---|
| Saprock | Alteración en bordes de grano y fracturas | Oxidación e hidrólisis incipiente |
| Saprolito (grueso y fino) | Fábrica conservada, caolinita, pseudomorfos | Hidrólisis casi isovolumétrica |
| Zona pálida | Blanca a gris, pobre en Fe | Reducción y exportación de Fe |
| Zona moteada | Manchas y concentraciones rojas y ocres | Redistribución redox |
| Coraza nodular, vermiforme o pisolítica | Cementación por hematita y goethita | Acumulación, deshidratación, disolución y reprecipitación |
| Cobertura móvil | Nódulos sueltos, suelo arcilloso, a veces *stone line* | Degradación de la coraza, bioturbación, lavado y reptación en ladera |
```

La coraza no es un estado final inmóvil. En su base puede seguir avanzando sobre la zona moteada mientras en el techo se desmantela: los óxidos se disuelven bajo la influencia de la materia orgánica, la hematita se rehidrata a goethita y se liberan nódulos que alimentan la cobertura.

## El hierro en la construcción del perfil

```{figure} images/fe_freatico.png
:name: fig-fe-freatico
:width: 98%

Movilización y fijación del hierro en la franja de fluctuación del nivel freático. Esquema.
```

En la estación húmeda el nivel freático sube, los microorganismos consumen el O₂ y reducen el Fe³⁺ a Fe²⁺, que migra; en la seca el aire regresa y el Fe precipita:

$$\mathrm{4\,Fe^{2+} + O_2 + 6H_2O \rightarrow 4\,FeOOH + 8H^+}$$

La oxidación **libera protones**, que atacan la caolinita vecina: el ciclo redox es a la vez un motor de meteorización ácida, proceso conocido como **ferrólisis**. Repetido miles de veces produce la zona pálida, la moteada y las concentraciones nodulares.

En la alta Amazonia, a lo largo de una catena desarrollada sobre sedimentos terciarios, el hierro se exporta lateralmente con las aguas altas por flujo subsuperficial y escorrentía y se fija durante la recesión, acumulándose como plintita nodular; la hematita disminuye pendiente abajo y la goethita varía poco {cite:p}`fritsch2006`. En la selva del sur de Camerún, las ferricretas de pie de ladera se forman por acumulación in situ de goethita alumínica y hematita justo por encima del nivel freático medio {cite:p}`temgoua2023`. Ambos casos muestran que una coraza puede originarse **lejos de las cimas** y en la actualidad.

```{figure} images/web/lat_cebolla.jpg
:name: fig-cebolla
:width: 75%

Meteorización en capas concéntricas (de cebolla) conservada en una laterita: las bandas heredan la geometría de un bloque original. Fotografía de N. Chadwick, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Onion_skin_weathering_in_a_laterite_-_geograph.org.uk_-_7097666.jpg), licencia CC BY-SA 2.0.
```

### Del relieve a la inversión del relieve

Si la erosión o el descenso del nivel de base exponen la plintita, esta se seca y endurece. Una coraza formada en una depresión resiste luego más que las laderas vecinas y puede terminar coronando mesetas (**inversión del relieve**). Las superficies escalonadas con corazas de distinta edad son por ello marcadores geomorfológicos de antiguos niveles de base.

La secuencia tiene implicaciones para la cartografía: una coraza en una cima actual puede registrar un antiguo fondo de valle, y los clastos ferruginosos en depósitos de vertiente aguas abajo indican su desmantelamiento. Para reconstruir la historia se combinan la morfología escalonada, la petrografía de los óxidos y las edades de las distintas generaciones.

## ¿Hierro o aluminio?

```{table} Factores que separan ferricretas de bauxitas
:name: tab-fe-al

| Factor | Favorece acumulación de Fe | Favorece acumulación de Al |
|---|---|---|
| Material parental | Rocas máficas y ultramáficas, hierro bandeado | Rocas aluminosas pobres en Fe y cuarzo |
| Drenaje | Nivel freático fluctuante | Drenaje vertical rápido y permanente |
| Redox | Ciclos que movilizan y reconcentran Fe | Reducción que exporta Fe y deja Al |
| Ligandos orgánicos | | Complejan y redistribuyen Al y Fe |
| Clima | Estación seca marcada | Lluvia abundante y regular |
| Sílice en solución | | Muy baja, condición para gibbsita |
```

En condiciones oxidantes y pH de 4,5 a 8, Fe³⁺ y Al son muy poco solubles ({numref}`fig-solubilidad`); separarlos requiere reducción, que moviliza solo el Fe, o complejación y acidez.

### Actividad del agua, goethita, hematita y sustitución de Al

La distribución de goethita, hematita y caolinita no depende solo de la composición global. La actividad del agua, la actividad de la sílice y el tamaño de los poros controlan qué fase es estable y cuánto aluminio sustituye al hierro en sus estructuras; al disminuir la actividad del agua las fases hidratadas ceden ante las deshidratadas, proceso ligado a la formación de concreciones y nódulos {cite:p}`tardy1985`.

$$\mathrm{2\,\alpha\text{-}FeOOH \rightleftharpoons \alpha\text{-}Fe_2O_3 + H_2O}$$

En poros muy finos el agua capilar tiene actividad menor que 1, lo que desplaza este equilibrio hacia la hematita aun en climas húmedos.

Las consecuencias se observan en el perfil: dominio de goethita en la zona moteada profunda y en la cobertura rehidratada, y de hematita en el interior de nódulos y corazas. La sustitución de Al modifica la solubilidad de los óxidos y su respuesta a las extracciones, por lo que debe considerarse al interpretar el Fe extraíble con ditionito.

## Cronología: fechar la meteorización

La edad de una laterita no tiene relación necesaria con la de su roca. Se fecha con minerales **neoformados**.

```{table} Geocronómetros del regolito
:name: tab-geocronologia

| Método | Mineral | Qué fecha |
|---|---|---|
| K–Ar y ⁴⁰Ar/³⁹Ar | Óxidos de Mn potásicos (criptomelana, holandita), alunita, jarosita | Precipitación del mineral supergénico |
| (U–Th)/He | Goethita, hematita | Cristalización o recristalización de óxidos |
| Resonancia paramagnética electrónica (RPE) | Caolinita | Acumulación de defectos por radiación desde su formación |
| Paleomagnetismo | Hematita, goethita | Intervalo de adquisición de la remanencia |
| Nucleidos cosmogénicos | Cuarzo, hematita | Exposición y erosión de la superficie |
```

En la región de Carajás, los óxidos de Mn supergénicos registran meteorización desde antes de 72 ± 6 Ma {cite:p}`vasconcelos1994`. En un perfil sobre sedimentos de la Formación Alter do Chão en Manaos, {cite:t}`ansart2025` distinguen tres episodios: uno oligoceno, de más de 10 Ma de duración, que formó caolinita bien ordenada en condiciones de buen drenaje; una coraza ferruginosa hacia el Mioceno medio (16 ± 3 Ma), atribuida a migración lateral de Fe y precipitación en el frente oxidante de un nivel freático oscilante; y, hacia 10 Ma, el reemplazo de la caolinita superior por otra de menor cristalinidad. Un perfil es, por tanto, un **palimpsesto**: cada parte puede tener una edad y un ambiente diferentes.

### Cuánto tarda en formarse

{cite:t}`nahon2003` recoge tasas de formación de mantos lateríticos de 4 a 40 m por millón de años y estima que 20 m requieren del orden de 500 000 años; muchas cubiertas acumulan de medio millón a varios millones de años, y el frente basal puede avanzar cerca del doble de rápido que la erosión superficial.

```{figure} images/tiempo_laterita.png
:name: fig-tiempo
:width: 75%

Tiempo mínimo para formar un espesor dado con las tasas de avance citadas por {cite:t}`nahon2003`, suponiendo tasa constante y sin erosión.
```

Las tasas suponen continuidad, pero la formación real es episódica, con pausas climáticas y truncamientos. Comparadas con tasas de erosión de paisajes tectónicamente activos, de 0,1 a más de 1 mm por año, las velocidades de avance del frente lateríticas, del orden de 0,004 a 0,04 mm por año, muestran por qué los mantos gruesos no sobreviven en frentes orogénicos.

## Lateritas de níquel

Sobre peridotitas y serpentinitas la ferralitización produce los principales recursos de níquel de origen supergénico. El Ni, disperso en el olivino en pocas décimas por ciento, se libera al disolverse el mineral, se incorpora a la goethita o desciende y se fija en silicatos secundarios, donde sustituye al Mg {cite:p}`butt2013`.

```{table} Tipos de depósito de laterita niquelífera
:name: tab-ni

| Tipo | Mena principal | Condiciones favorables | Ley típica de Ni |
|---|---|---|---|
| Óxido (limonítico) | Goethita con Ni (± óxidos de Mn con Co) | Perfil muy lixiviado | ~1–1,6 % |
| Silicato hidratado de Mg (saprolítico, «garnierita») | Serpentina, talco y clorita niquelíferos | Levantamiento tectónico, nivel freático profundo, fracturas abiertas | ~1,8–2,5 % |
| Arcilla | Esmectitas niquelíferas (nontronita) | Drenaje restringido | ~1–1,5 % |
```

Clasificación según {cite:t}`butt2013`; los intervalos de ley son orientativos.

El **enriquecimiento supergénico** del tipo silicatado exige que el Ni disuelto en la limonita encuentre abajo un medio de pH más alto y rico en Mg y Si. Por ello el control tectónico es decisivo: un levantamiento moderado baja el nivel freático, abre las fracturas y permite que el frente descienda.

```{figure} images/web/lat_sulawesi.jpg
:name: fig-sulawesi
:width: 75%

Corte de un perfil niquelífero con las capas de limonita, saprolito y roca, Indonesia. Fotografía de U. R. Irfan, I. Alimuddin e I. B. Pasalli, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Laterite-profile-at-observation-station-11.jpg), licencia CC BY 3.0.
```

```{figure} images/web/lat_quimica.jpg
:name: fig-schellmann
:width: 60%

Variación química con la profundidad en una laterita sobre serpentinita de Kalimantan, Indonesia: el MgO y la SiO₂ disminuyen hacia arriba mientras el Fe₂O₃ domina la parte superior; la sílice vuelve a aumentar cerca de la superficie. Figura de Schellat, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Chemical_laterite_profile_005.jpg), licencia CC BY-SA 3.0.
```

### Cerro Matoso

El depósito colombiano de Cerro Matoso, en Montelíbano (Córdoba), desarrollado sobre peridotita, es un ejemplo de referencia cuya mineralogía y geoquímica describen {cite:t}`gleeson2004`. Domina la mena de tipo silicato hidratado de Mg, con sectores que tienen características de tipo óxido: un mismo depósito puede pertenecer a más de una categoría según la parte del perfil.

La lectura de un yacimiento de este tipo aplica todo lo anterior: protolito ultramáfico, pérdida masiva de Mg y Si, concentración residual de Fe, redistribución descendente de Ni y control de las fracturas sobre la geometría de la mena. La variabilidad lateral a pocas decenas de metros obliga a una malla de perforación densa.

## Propiedades de los suelos lateríticos

Los Ferralsols y materiales afines tienen agregados muy estables cementados por óxidos, alta porosidad en dos escalas (macroporos entre agregados y microporos dentro de ellos), permeabilidad elevada pese a su contenido de arcilla, baja CIC, pH ácido y fuerte fijación de fosfato.

```{table} Implicaciones geotécnicas
:name: tab-geotecnia-laterita

| Rasgo | Implicación |
|---|---|
| Agregados cementados | La remoldeación cambia granulometría y límites; el resultado depende de la energía de preparación |
| Endurecimiento al secar | Cortes y explanaciones cambian de comportamiento con la exposición |
| Doble porosidad | Curva de retención bimodal; succión relevante en taludes |
| Coraza sobre material blando | Caída de bloques y falla por socavación de la base |
| Contrastes de permeabilidad | Niveles colgados de agua en coraza, moteada o saprolito |
```

## Lateritas del Valle de Aburrá

En el noroccidente y suroriente del valle hay fuerte enriquecimiento en sesquióxidos, con goethita, hematita, hidróxidos de aluminio, caolinita y cuarzo. Algunos materiales granulares o nodulares muestran removilización y reconcentración del hierro y pueden describirse como ferricretas. Entre depósitos de ladera sucesivos hay niveles de nódulos ferruginosos redondeados, interpretados como registro de niveles freáticos fluctuantes en condiciones distintas de las actuales {cite:p}`aristizabal2005`. Esas capas introducen contrastes de permeabilidad, marcan antiguas superficies dentro de la ladera y dan una cronología relativa de los depósitos.

Desde el punto de vista geomorfológico, la presencia de niveles ferruginosos entre depósitos sucesivos indica pausas de estabilidad lo bastante largas para movilizar y reconcentrar hierro. Con los datos disponibles no se les puede asignar edad absoluta, y sería una línea de investigación aplicar (U–Th)/He en óxidos o métodos isotópicos a esos niveles.

## Valor paleoambiental y sus límites

Lateritas y bauxitas fósiles indican meteorización intensa bajo climas cálidos y húmedos y superficies estables. Su lectura requiere tres cautelas: el **tiempo** puede compensar condiciones menos extremas; una coraza puede formarse por acumulación lateral local y no reflejar un clima regional; y cada generación de minerales debe datarse por separado.

Los isótopos de oxígeno e hidrógeno de caolinitas y óxidos añaden información sobre el agua en la que se formaron, siempre que se conozca la generación muestreada. La reconstrucción más sólida combina petrografía, mineralogía, geocronología por fases y posición geomorfológica.
