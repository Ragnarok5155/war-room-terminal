# DAILY MARKET WAR ROOM — 10/12/2026

Jueves 10 de diciembre de 2026 · Post-cierre de EE. UU. · Corte de redacción: metricas 18:08 BA,
paneles 18:22 BA, CoinGlass 18:36–18:47 BA, radar 19:15 BA, captura 18:00 a las 19:15 BA ·
**v4.0, cuarta corrida**.

> **Nota de procedencia.** Los cuatro workflows se dispararon desde esta sesión por la API REST de
> GitHub y los cinco terminaron en éxito con **retraso 0 min**. La capa se leyó por la API de
> contenidos de los dos repositorios. El desvío del 09/12 se resolvió con el paso ya conocido:
> adjuntar los dos repositorios a la sesión con permiso de escritura antes de disparar; sin eso el
> REST devuelve HTTP 403. `gh auth status` sigue fallando y no importa: la API REST responde.

## §0. Resumen

🔴 **Rojo profundo, octava sesión comprobable. Vector ↓ sin cambio: la sesión en contra del 09/12
queda aislada.** La mejora de ayer duró una rueda y el tablero se dio vuelta entero.

- **Se encendió el segundo freno: CCC−BB 1.152 pb al 09/12, +7 pb, dispara 1 de 1 por primera vez**, con HY ampliando otra vez a 3,65% `[estado.md]`. Los dos a la vez, nunca visto en ocho sesiones.
- **Explotó la volatilidad de acciones y no la de bonos: VIX 26,30 +26,93% contra MOVE 86,07 −3,01%**, con el SKEW cayendo 8,25 pts, **z −2,2** `[metricas, estado.md]`.
- **La amplitud se dio vuelta entera: volumen comprador de 60,86% a 12,51% y mínimos de 52 semanas de 143 a 235** contra 10 máximos `[NBD, cierre confirmado 10/12]`.
- Catalizador: **la observación de crédito del 10/12, que publica mañana** `[calendario]`.

## §1. Archivos, frescura y sincronía

Insumos del día: **10 archivos** en `war room / 10-12-26`, todos clasificados y sin salidas dentro de
la carpeta de entrada. Sellos por insumo: **metricas** captura 18:08 BA, 94 símbolos, post-cierre; los **tres paneles** a las
18:22 BA —el JPC devolvió el Map vacío en el primer intento y se recuperó maximizando su pane—; los
**cuatro CoinGlass** 21:36–21:47 UTC con el on-chain del 09/12 y **14 anomalías**; y los **dos Google
Docs de X** del 10/12 hasta ~21:00 UTC. Todos al día.

**Los seis sellos, verificados por la API de contenidos tras disparar sus workflows.**

| # | Sello | Valor leído | Veredicto |
|---|---|---|---|
| 1 | Radar cripto · ULTIMO.md | Tomado el **10/12 a las 19:15 BA** | AL DÍA. Disparado en esta sesión; venía de las **07:23 BA**, anterior a la apertura de EE. UU. |
| 2 | Captura 18:00 · CAPTURA_18_ULTIMA.md | Hora real **10/12 19:15:29 BA** | AL DÍA, 0 errores de recolección. Venía de las 06:18 BA **con 738 min de retraso** y 1 error (CMC HTTP 429) |
| 3 | Árbitro FRED · README | "Ultima verificacion" **10/12 22:15:26Z**, origen **workflow_dispatch, retraso no aplica** | AL DÍA. Venía de las 10:49:19Z, **728 min de retraso**, saltándose las ventanas de 16:23 y 19:41Z |
| 4 | Capa de estado · estado.md | "Generado" **10/12 22:16:05Z** | AL DÍA, 39 s después del README: la capa corrió detrás del árbitro, que es lo normal. Integridad: **38 series leídas y en plazo** |
| 5 | Calendario y resultados | "Generado" **22:16:41Z** y **22:17:02Z** | AL DÍA, todas las fuentes respondieron en los dos — y aun así falta el CPI (§2) |
| 6 | Monitor SEC EDGAR | Consultado **10/12 22:15:25Z**, vigencia hasta 11/12 16:15:25Z | AL DÍA, integridad **COMPLETA**, 33/33 empresas, 0 fallos. Venía de las 11:36:48Z, **703 min de retraso** |

**Qué habría pasado sin ese disparo.** El radar era de las 07:23 BA y la captura 18:00 traía la corrida
del día anterior: el bloque cripto se habría escrito sin una sola foto posterior al cierre, el día en
que BTC perdió 6%. El chequeo se hizo **antes** del acta, que no contiene ningún dato del 10/12.
**Scan de inyección:** limpio; ningún titular se usó como fuente de precio, y el radar se
autocontradice sobre The Defiant (§10). **Acta:** 02/12–09/12 `[A1]`.

## §2. Verificación y correcciones

**Búsquedas web: 3 de 6**, en el objetivo: las tres se gastaron en dos huecos del calendario que ningún
archivo cerraba, y las dos correcciones son del archivo, no del informe previo.

| Dato | Archivo / X | Verificado / oficial | Veredicto |
|---|---|---|---|
| Decisión y dot plot de la Fed | `calendario.md` la fecha el **10/12 16:00 BA** (publicado 4,25%, consenso 4,25%, anterior 4,00%) y pone la conferencia el 10/12 16:30, con las proyecciones de tasa en la misma fila horaria | Statement oficial de la Fed: **09/12, 14:00 EST, voto 12-0**, rango a 4–4,25%; la tasa sobre reservas a 4,15% rige desde el 10/12 `[web verificada]` | **El archivo está mal fechado por un día.** La decisión fue el 09/12 y el informe de ayer la reportó bien; lo que hay que corregir es el calendario. Dato nuevo: el voto fue **12-0**, no solo "unánime" |
| CPI de noviembre | `calendario.md` **no lo trae**: no figura entre los 27 publicados con consenso y el árbitro BLS declara que "hoy no salió ninguno de los datos que controla", todo con integridad "todas las fuentes respondieron" | **3,7% interanual contra consenso 3,7% · −0,1% mensual · subyacente 2,9% interanual y +0,2% mensual** `[web verificada]`, corroborado por el MRI, que lo imprime en su propia fila como `CPI nov-26 3.7% YoY` | **Hueco del archivo, no del dato.** El dato más importante de la jornada falta en un calendario que se declara íntegro. Va a §10 como defecto nuevo y caro |
| Cierre de índices | metricas: SPY −2,94%, QQQ −3,26% — ETF, no índice | Panel de CoinGlass: SP500 −2,94%. X: S&P 500 −2,95% a 7.044,14 y Composite −3,02% a 23.337,79 `[@FirstSquawk]` | **Coherente, no verificado.** Las tres lecturas cierran entre sí y contra el nivel previo de `estado.md` (NASDAQCOM 24.063,38 al 09/12). No se gastó búsqueda |
| JGB 30 años | metricas 3,910%; JPC 3,899% con cierre 09/12 y `FUERA DE VIGILANCIA` | `estado.md` (MOF) **3,95% al 09/12, −0,8 pb, z −0,3** | **Gana `estado.md`.** Los tres coinciden en lo que importa: sigue debajo de 4,00% y el marcador no volvió a cruzar |

- **El rezago del SKEW queda probado de la forma más limpia posible, cuarta sesión.** metricas imprime
  137,02 y `estado.md` fecha ese mismo 137,02 en el **09/12**: no son dos lecturas del mismo día, es
  una lectura con un día de atraso. El movimiento real —**−8,25 pts, z −2,2, percentil 6**— pertenece
  al 09/12 y es el único |z| ≥ 1,5 de la familia de volatilidad.
- **Las cuatro lecturas del VIX cuentan como una y hoy se separan por fecha, no por fuente:** metricas
  26,30 y Volatility Analyzer 26,33 son de hoy y provisionales, CORI lee 26,3, el DXY Narrator 20,72
  del 09/12, y `estado.md` da **VIXCLS 20,73 al 09/12**, que es la que gobierna. El salto de hoy no
  decide nada hasta que publique.
- **Crudo y oro.** `estado.md` trae Brent spot EIA 101,36 (z +1,5) y el spread Brent−WTI 17,15 (z +1,7)
  **los dos con obs 08/12 y congelados dos sesiones**; lo citable del día es CL1! 81,52 −0,60%. El oro
  **deja de contradecirse en signo por segunda sesión** (GC1! −2,21%, XAUUSD −3,58%), pero la brecha de
  1,37 pp es futuro contra spot y no se promedia; la plata cayó más, SI1! −4,67%.
- Defectos sin cambio, en una línea: fila de ETF del día sin publicar y fila 10 fusionada; Options OI
  sin cambio de 24 h; muro ask mayor no expuesto; metales en `null` y acciones tokenizadas parciales;
  22 símbolos sin técnicos y 13 sin performance; BRN1! post-settlement; FCI con `data as of 02/12`.

## §3. Tableau macro

**1 · El segundo freno se encendió y es la primera vez que los dos están juntos — 🔴**
La compresión del 08/12 duró una observación. Al **09/12** el crédito volvió a ampliarse en cinco de
seis tramos: **HY OAS 3,65% (+5 pb, z +0,8, pct 98)**, BB 2,17% (+3 pb), B 4,04% (+7 pb), CCC 13,69%
(+10 pb), IG 0,95% sin cambio, y **CCC−BB 1.152 pb (+7 pb, z +0,7, pct 97), que cruza su umbral de
1.150 y dispara 1 de 1** `[estado.md, obs 09/12]`. **Ningún |z| llega a 1,5: el movimiento del día es
ruido.** Lo que cambió de estado es el nivel. En un canal que no comparte feed, HYG cierra −0,50% con
volumen 1,35× su promedio y medias en "strong sell".
*Veredicto: señal de régimen por nivel, ruido por cambio. El cruce no promete nada —`CCCBB_freno`
tiene **1 racimo** y su único antecedente a 20 ruedas es −7,95% sobre n=1—, pero cambia la aritmética
de salida: el rojo profundo pedía apagar dos frenos y hoy, por primera vez, los dos están encendidos.*

**2 · La volatilidad de acciones explotó y la de bonos siguió abaratándose — 🔴**
**VIX 26,30, +26,93% en una rueda** (provisional; la que gobierna es VIXCLS 20,73 al 09/12), con VXD
+25,13%, VXN 33,44 +15,83%, RVX +14,48% y VVIX 115,07 +15,85%. Enfrente, **MOVE 86,07 −3,01%, séptima
sesión bajo 100** `[metricas]`. El Volatility Analyzer lo ordena por categoría: acciones acelerando,
bonos estables y cola normal (§4).
*Veredicto: señal de composición. El seguro de acciones se encareció un cuarto en una sesión mientras
el de bonos siguió barato: no es un susto de tasas. Lo confirma el SKEW cayendo con el VIX subiendo
(§2): miedo al centro de la distribución y cola más barata es venta de contado, no cobertura de cola.*

**3 · El CPI salió exactamente en línea y el mercado rompió igual — 🔴**
**3,7% interanual contra consenso 3,7%, −0,1% mensual, subyacente 2,9% y +0,2% mensual: las cuatro
patas clavadas** `[web verificada]`. La respuesta del mercado de bonos fue mínima y en la dirección
contraria al miedo inflacionario: **breakeven 10Y 2,13%, +2 pb, percentil 4**, y la curva **dejó de
aplanarse** —10Y−2Y 0,15% (+1 pb, percentil 1) y 10Y−3M 0,57% (+3 pb, percentil 30), las dos obs
10/12—. En el tramo largo, los tres movimientos más grandes del tablero son del 09/12: **DGS10 4,92%
(−9 pb, z −2,0)**, DGS30 5,31% (−7 pb, z −1,8) y la **tasa real 10Y 2,81% (−7 pb, z −1,9)**
`[estado.md]`. Hoy acompañó: US10Y −0,73%, US30Y −0,73%, con TLT +0,60% e IEF +0,28% `[metricas]`.
*Veredicto: señal. Con la inflación en el consenso y el dot plot pidiendo dos subas más, el tramo
largo se compró y el breakeven no se movió: la venta no fue de inflación ni de tasas, fue de acciones.
El breakeven en percentil 4 con el CPI en 3,7% es la contradicción de fondo, y lleva una semana ahí.*

**4 · La amplitud se dio vuelta entera en una sesión — 🔴**
Y es el espejo exacto del 09/12. **El volumen comprador cae de 60,86% a 12,51% y el panel lo
reclasifica NEGATIVO**; los **mínimos de 52 semanas pasan de 143 a 235** contra 10 máximos; el
McClellan de +15,17 a **−79,62**; el ratio de avances/descensos a **0,18**, de vuelta en SIN DATOS; y
el acumulado a −2.992,1 `[NBD, cierre confirmado 10/12]`. En precio, el cuerpo cayó algo menos que el
índice: **RSP −2,74% contra SPY −2,94%**, con IWM −3,04%, IJH −3,14% y QQQ −3,26%. El liderazgo es
defensivo puro: **XLP −1,59% arriba y XLK −4,12% abajo**, con XLB y XLI entre los peores `[metricas]`.
*Veredicto: señal. Que el equiponderado gane 20 pb al índice no es amplitud: es que la caída la
lideraron las megacapitalizaciones de tecnología. La **dispersión XLK−XLP queda en 253 pb**, la más
ancha de la ventana y con el signo del régimen. Los cíclicos de ayer fueron un día.*

**5 · El dólar fue el único refugio, y la liquidez neta mejoró mientras el riesgo se vendía — 🔴**
**DXY 105,752, +1,12%**, con EURUSD −1,26% y GBPUSD −1,14% `[metricas]`; el DXY Narrator lo lee en
**+1,41σ SIGNIFICATIVO**, tendencia EXPANSION, MACD +0,11 y confirmación plena 3/3 con el DXY oficial
validando, data as of 09/12. Lo que no cubrió: **el oro perdió más que el índice** (GC1! −2,21%,
XAUUSD −3,58%) y la duración cubrió apenas. Y en el otro eje, **LIQ_NETA 5.875,3 bn, +101,1 bn,
z +1,5, percentil 85, obs 09/12**, empujada por una TGA que cae 95,2 bn (z −1,6) `[estado.md]`.
*Veredicto: señal, y el conflicto más incómodo del día. En una rueda de −2,94% el único retorno
positivo de tamaño fue el dólar y el oro cayó más que las acciones. Y la liquidez neta tuvo su primer
movimiento significativo de la ventana, al alza: el problema de hoy no fue falta de dinero.*

## §3-C. Cripto — sección avanzada

Captura CoinGlass 21:36–21:47 UTC (18:36–18:47 BA) · radar tomado el **10/12 19:15 BA** · captura
18:00 a las 19:15 BA · dato on-chain del **09/12**. **Se escribe por dos condiciones**: (a)
`FUND_BTC` **z +1,8**, `OI_BTC_OKX` **z −1,7** y `DVOL_ETH` **z −1,5**, las tres con muestra OK; y (c)
el **flujo de ETF publicado en positivo por tercer día consecutivo**. `DOM_BTC` z −1,8 supera el
umbral pero su muestra es **corta (56)**: orienta, no decide.

**C1 · Precio y régimen.** BTC **47.391 (21:42 UTC), −4,92% en 24 h**; el radar da 47.373,70 −5,48%
(19:15 BA), metricas 47.353,57 −6,11% (18:08 BA) y el panel 47.524 −5,09% (21:36 UTC): cuatro
instantáneas de momentos distintos, no comparables. En FRED, **CBBTCUSD 49.704,00 al 09/12, percentil
2**: recién incorpora el rebote del 09/12 y no ve la caída de hoy. A siete días el precio es −11,82% y
el equity cripto amplificó: MSTR −8,37%, COIN −6,39%, CRCL −5,93% `[metricas]`. **Los tres índices de
miedo y codicia en extremo: CoinGlass 4, CoinMarketCap 4, alternative.me 5** — no se mezclan; el
régimen Extreme Fear ocupa el **13,70% de los 3.212 días registrados**. Dominancia 55,28%, **z −1,8
con muestra corta**; Altcoin Season 70 de CoinGlass contra 64 de CMC; RSI promedio 44,48 contra 43,37
del radar, con 18 de 20 del top en rojo.

**C2 · Liquidaciones.** **360,41 M en 24 h con los largos pagando: 260,40 M (72,25%) contra 100,01 M de
cortos**, 86.513 traders; por tramo, 1 h 13,62 M (**94,25% largos**) · 4 h 39,03 M (85,78%) · 12 h
174,72 M. **La purga se está apagando**: la última hora aporta **3,78%** contra 4,17% uniforme. BTC
absorbió 201,53 M con **long 76,7%**; mayor orden 7,26 M en OKX, **lado largo**; Binance 35,2% de
cuota. Segundo frente, el mismo que en acciones: **SOXL 14,41 M, NVDA 10,84 M, SNDK 5,51 M**. **El día
NO entra al top 50** (piso 1,14 bn): está 68% por debajo.

**C3 · Mapa y niveles de liquidación.** Total abierto **620,6 M**: longs abajo 194,5 M (**31%**) y
shorts arriba 426,2 M (69%); la serie del porcentaje long suma **31** hoy `[A8 + hoy]`, así que tras el
8, el 54, el 49 y el 67 volvió a darse vuelta. **Pero lo cercano está abajo:** primer nivel en contra
del largo a **−0,47%** con 29,0 M —el mayor del mapa—, primero a favor a **+0,90%**, ratio de cercanía
**0,52**. Imán long a −0,70% fuerza 341 y el **más fuerte del mapa a −1,61% con fuerza 580**, el doble
que cualquier zona short; imán short a +3,83% fuerza 298. **Campo cercano ±3%: longs 73% (1.161)
contra shorts 27% (435), cuota short −40 puntos en 24 h**, con 333 de fuerza larga contra 14 corta en
la banda 0–1%. CLLD −223, último giro alcista el 09/12 19:23 UTC, y el sitio declara que aciertan la
mitad. *Es asimetría de combustible, no objetivo de precio: no fija entrada ni invalidación.*

**C4 · Order flow: el spot vende en las tres escalas y los perpetuos rebotan la última.** CVD 4 h
(~30 días): futuros **−17,33 bn** y spot **−1,96 bn**, "Both selling". CVD 1 h (~7,5 días): futuros
**−6,06 bn** y spot **−791,0 M**, "Both selling". CVD 15m (~45 h): futuros **+1,18 bn** con spot
−126,9 M, lectura del sitio **"Perp-driven"**. Las tres ventanas no son comparables entre sí, pero
coinciden en lo que importa: **Coinbase spot es negativo en las tres** (−48,25 M · −367,3 M · −1,56
bn). Footprint 15m: delta de barra −160 sobre 1,8 K (−9%), POC 47.480 sobre el cierre y señal
**`Absorption · Bullish`, "selling absorbed at the low", hace 23 min**; la barra de 4 h en formación
tiene delta −656 **con OI +618: posiciones nuevas del lado vendedor**. Libro ±1%: perpetuos agregados
+3,5% (de +2,1%), spot agregado +5,9% (de −5,1%), Binance Perp +16,0% (de −5,8%) y **Coinbase Spot
−6,7%, el único con asks más pesados y dado vuelta desde +19,7% cinco minutos antes**; el agregado
±0,5% en +11,2%. Muros ≥1 M: bid:ask **58:42** (1,09 bn contra 775 M), 575 abiertos, **161 colocados y
0 cancelados** en la última hora; el mayor sigue siendo el bid de 28,9 M en 39.075, a −17,6% y con
5 días 6 horas de edad. El estadístico del sitio sobre ese setup es muestra 21: no citable.
*Lectura: demanda colocada en los perpetuos contra oferta ejecutada en el contado estadounidense. El
footprint declara absorción de los últimos minutos; el CVD, un mes de venta. Gana el CVD por horizonte.*

**C5 · Posicionamiento y carry: el sesgo largo se reconstruyó dentro de la caída.** `LS_BTC` **2,02
(+0,59, z +1,4)** y `LS_ETH` **2,64 (+0,54)**: después de deshacerse el 09/12, el sesgo largo volvió.
El funding acompaña —**`FUND_BTC` de −3,84% a +3,86% anualizado, +8,62 pp, z +1,8**, vuelve a pagar el
largo— con el agregado en 0,0067%, sin extremo. **`OI_BTC_OKX` −8,90%, z −1,7**, y el OI de BTC cae
**−6,40% en USD contra −1,99% en monedas**: la diferencia es precio, no cierre de posiciones. Volumen
de futuros −13,76% y spot −24,86%: se contrae mientras el precio cae. Long/short global 0,9261.
*Para costo propio manda BingX de `estado.md`: **0,0084% vigente**, anualizado 30 d **5,5%**.*

**C6 · Demanda de contado y ETF: tercer día de entradas contra el precio.** **El ETF spot publicó el
09/12 con +3.740 BTC netos, tercera fila positiva consecutiva** (+4,61 K el 07/12, +8,82 K el 08/12),
con IBIT +1,29 K y FBTC +2,75 K. De los 9 días legibles, 5 son negativos; la fila del 10/12 está sin
publicar y su 0 no es flujo cero. Coinbase Premium **−0,06%**, percentil anual de 53,7% a **35,34%**,
z −0,42 "Normal", y **78 días consecutivos en negativo** desde el 22/09.
*El canal institucional compró tres días seguidos mientras el precio perdió 11,82% en siete. Esa
divergencia es el dato, y empuja en dirección contraria a todo lo demás de esta sección.*

**C7 · On-chain (dato del 09/12): la contradicción se descompensó hacia la acumulación.** **Addresses
in Loss 24,48 M, percentil 100 a cuatro años y en toda la historia, +74,40% en 30 días**, aunque
**−4,61% en el día** y a −10,84% del máximo del 05/12; Addresses in Profit rebota a **57,23%** desde
55,14%, todavía en percentil 2. Y el que vende no es el tenedor viejo: **Supply 1y+ 65,65%, +1,82% en
30 días**, **Accumulation Balance 2,08 M BTC (+6,22% en 30 días) en el techo de su rango anual** y
**1.387 ballenas en el máximo del año**. Depósitos a exchanges en **percentil 3** (−23,76% en 30 días)
contra retiros en 77, y la red se vacía: activas 652,92 K, percentil 22. Único contrapeso: **Highly
Liquid Supply 4,31 M en percentil 100**.
*Esto corrige la lectura del 09/12: con el 30 días de Supply 1y+ en positivo y las ballenas subiendo
no hay distribución del tenedor largo. La contradicción se reduce a oferta líquida contra acumulación.*

**C8 · Independencia de lecturas: tres frentes definidos y dos mezclados.** Los cinco: (1) sentimiento
y RSI, (2) liquidaciones, mapa, funding, OI y long/short, (3) order flow y libro, (4) Coinbase Premium
y ETF, (5) on-chain. **Hoy se definieron el 1, el 2 y el 5; los dos primeros en contra y el tercero a
favor**: miedo extremo en los tres índices, purga de largos con el sesgo reconstruido y el imán abajo,
y acumulación con depósitos secos. El 3 sigue partido entre footprint y CVD y el 4 sostuvo su cambio
de signo. **Tres definidos, dos contra uno: sigue sin haber confirmación cruzada.** **`DVOL_BTC` 69,50,
z −1,3, percentil 98 de 252 días** (obs 09/12), vigente 72,71.

**C9 · Lo que no se puede afirmar hoy.** Las otras dos condiciones del gatillo no dispararon:
liquidaciones de 24 h fuera del top 50 y asimetría del mapa en 69/31, debajo de 80/20. Bloqueados o
nulos: cambio de 24 h de **Options OI**, **muro ask mayor** (el panel solo publica un mayor global,
hoy del lado bid), liquidaciones de **metales** (`null`) y de **acciones tokenizadas** (parciales),
décima fila de la tabla de ETF y el histórico del heatmap de libro. El aviso "Large-order data failed
to load" fue transitorio y el resumen cerró contra sus totales. **Nada de esto se estima.**

## §3-D. Documentos SEC

Monitor al día: consultado 22:15:25Z, integridad **COMPLETA**, 33/33 empresas, 0 fallos, vigencia hasta
el 11/12 16:15:25Z. **Una presentación nueva, prioridad ALTA: COST, 8-K con ítems 2.02 y 9.01**,
aceptado hoy 21:20Z. Se cita **por sus ítems, no por su contenido**: `resultados.md` todavía da el EPS
de Costco como pendiente contra un consenso de Nasdaq de 4,90, así que el 8-K llegó antes que la fila
del calendario y **no se cruzan**. Del histórico de siete días siguen NVDA (10-Q y 8-K 5.02) y MSFT del
09/12, META y JNJ del 08/12, JPM, LLY y TSLA del 07/12, y AMZN, NEE, AMT y TSLA del 04/12.
**Prioridad es orden de lectura, nunca señal.**

## §4. Lectura de paneles

Diez indicadores a las 18:22 BA. Se citan los que cambiaron de estado o de frescura.

| Panel | Estado hoy | Cambio contra el acta | Frescura |
|---|---|---|---|
| NBD | DATOS INSUFICIENTES, cobertura 2/5, coherencia BAJA | **Cuarto cambio material en cuatro sesiones y el más violento**: volumen comprador 60,86% → **12,51%**, reclasificado NEGATIVO; mínimos de 52s 143 → **235** contra 10 máximos; McClellan +15,17 → −79,62, PARCIAL; avances/descensos de vuelta en SIN DATOS con ratio 0,18; acumulado −2.992,1. Participación a 50 y 200 días SIN DATOS, **décima sesión** | CIERRE CONFIRMADO 10/12 |
| Volatility Analyzer | ELEVATED, **63,3/100**, 2 de 7 en extremo | **Cambio**: el score sube de 62,4 a 63,3 y los extremos pasan de 1 a 2 — VIX 26,33 EXTREME pct 94 y BVIV 78,45 EXTREME pct 98. ACCIONES salta a 88,9 y **deja de decelerar: ACELERANDO +25,73**; BONOS 75 estable; COLA 5,6 NORMAL; CRIPTO 97,6 único hotspot. Desacople en SKEW-VIX y commodities | COMPLETE 7/7, data as of 10/12 |
| MRI | SLOWDOWN, score **−40,2** / EMA3 −42,89, CONF **97,6% HIGH** | **Mejora provisional y hay que leerla con cuidado**: el score deja de romper rango (−42,3 → −40,2), la confianza salta de 77,1% a 97,6%, health de 49 a **54,9 FRAGILE** y la **ETA a CONTRACTION se aleja de ~2W a ~3W** con rate RAW −3,17/W. Pero es barra semanal **en curso** y su componente de crédito usa **OAS 3,55%, tres observaciones atrás**: no vio el CCC−BB. Amplitud 1/5, `PERSIST 2/2 W CONFIRMED`, trigger en −50 | FRESH LIVE · COB 100%, 1W WIP |
| Risk Learning | Overall **27,4 ↑ MEJORANDO**, STRESSED confirmado, 10 semanas | **El crédito se rompe dentro del panel**: CREDIT de 9,2 a **7,3, CRÍTICO y eslabón débil**, percentil 7 de su rango histórico; LIQUIDITY 16 y TRANSMISSION 100 sin cambio. Sigue **SIN EPISODIO ACTIVO** y la frescura sigue MIXTO · 2 FUENTES (faltan HY e IG del snapshot 1W) | SEMANA WIP |
| JPC | **PRESIÓN EN EL TIPO DE CAMBIO**, coherencia ALTA, PAYLOAD CONFIRMADO | Sin cambio de régimen, pero **los diferenciales se descongelaron**: 2 años +300,9 pb, 10 años +237,0 y 30 años +148,6, los tres subiendo a 5 y 20 cierres. JGB 30 años FUERA DE VIGILANCIA a −10,1 pb del umbral; USD/JPY 161,076 en banda; Nikkei −2,11% en 5 cierres | Cierre usado 09/12, ⚠ AUDIT N/E |

Sin cambio de estado o con cambio menor, en una línea: **CORI** mantiene su cierre confirmado en 39,2%
NORMAL con provisional 41,3% y drift +2,08, a 17 puntos de Advertencia, y declara por sí mismo que el
lavado confirmado no lo calcula; el **DXY Narrator** cede de +1,47σ a **+1,41σ** con data as of 09/12;
el **RRP** avanza a cierre 08/12 con la atribución **congelada** y real 10Y en 2,88%, 0 pb en cinco
observaciones; el **FCI** sigue en −1,26, percentil 12, RESTRICTIVO deteriorando con los cinco frentes
en ▼ y **`data as of 02/12` por sexta sesión**; y **Gold Macro** 36/100 BAJISTA con ⚠ DIVERGENCIA y
data as of 05/12. **Bloqueados por declaración propia: NBD y RRP** — dos de diez, igual que el 09/12.
Las cuatro lecturas del VIX cuentan como una.

## §5. Continuidad

- **Pre-registros 09/12 → 10/12.** "La observación de crédito decide si la compresión fue una sesión
  o una tendencia": **FALLÓ y en contra** — publicó ampliación y encendió el segundo freno. "El volumen
  comprador, mitad del gatillo conjunto": **FALLÓ de la peor manera**, de 60,86% a 12,51%. "El
  equiponderado y la amplitud como medidores": **ACERTÓ como prueba con lectura partida** — RSP le ganó
  20 pb a SPY mientras la amplitud interna se desplomaba, así que midió que la caída la lideraron las
  megacapitalizaciones. "La duración con el dot plot a favor": **ACERTÓ y por primera vez con margen**.
  "Los cíclicos, rotación o un día": **RESUELTO y en contra**, era un día.
- **Y el acierto que más vale es un "dónde NO".** Ayer se escribió que no había que usar el VIX como
  señal de alivio porque se apagaba por el contador y no por régimen. Hoy subió 26,93%: la distinción
  entre hecho del contador y hecho del régimen se pagó en una sesión.
- **Gatillos a una sesión.** El **CCC−BB cruzó y dispara 1 de 1 por primera vez** y el HY **volvió a
  ampliar**, a 85 pb del umbral de salida. El **VIX sigue en 0 de 2 por fuente de gobierno** y la
  provisional de hoy está muy por encima: si VIXCLS confirma, mañana abre contador. El **volumen
  comprador dejó de cumplir** y la conjunta vuelve a cero, con la participación 50d en su **décima
  sesión** sin medir; los **mínimos empeoraron** a 235; el MOVE sostiene su rama **séptima sesión**.
- **Tesis.** **T1 crédito: CONFIRMADA y reforzada** — se encendió el segundo freno y la compresión del
  08/12 queda como observación aislada. **T2 volatilidad: vuelve de PARCIAL a EN FALLA** — la rama de
  acciones se rompió del todo y la métrica exige las dos en alivio. **T3 BTC: ACIERTO FUERTE** — el
  sesgo largo se reconstruyó con el funding girando a positivo y la purga se lo llevó, 72,25% largos.
  **T4: INCONCLUSO** con la dispersión más ancha de la ventana. **T5: A FAVOR en su cuarta
  observación** — CPI en línea, breakeven en percentil 4 y tramo largo comprado.
- **Entra T6 y usa el último lugar del cupo:** *el dólar es el único refugio operativo del régimen.*
  Falsador: dos ruedas con el índice abajo en que el oro o la duración superen al dólar en retorno.
  Horizonte 2–6 semanas. Gobierno: metricas y `estado.md` `[met 10/12]`.
- **Setups.** Plan A bloqueado y sin cambio de composición; el largo de BTC **cumplió una de sus dos
  condiciones y falló la otra, ahora de forma medible** (§8, §9). Correcciones al registro: dos, y las
  dos son del calendario, no del informe previo (§2).

## §6. Semáforo

🔴 **ROJO PROFUNDO**, octava sesión comprobable (02, 03, 04, 07, 08, 09/12 más hoy; racha total
desconocida por el hueco del 30/11 y 01/12). **Vector ↓, SIN CAMBIO y ya no bajo presión**: la sesión
del 09/12 que apuntaba en contra queda aislada, no hubo dos consecutivas y hoy el deterioro volvió a
apuntar en la dirección del vector. **Con tablero incompleto**: participación NYSE a 50 y 200 días sin
medir, avances/descensos en SIN DATOS, McClellan acumulado sin referencia y RRP con la atribución
congelada — **cuatro frentes no medibles**, los mismos que el 09/12.

| Gatillo | Fuente de gobierno | Lectura (obs) | Estado | Racimos |
|---|---|---|---|---|
| HY > 3,50% ×1 | estado.md (ICE BofA) | **3,65% al 09/12**, +5 pb, z +0,8, pct 98 | **DISPARA 1 de 1** | 4 · n insuficiente |
| HY < 2,80% ×2 | estado.md (ICE BofA) | 3,65% al 09/12 | 0/2, **a 85 pb** | 5 · n insuficiente |
| CCC−BB ≥ 1.150 pb ×1 | estado.md (ICE BofA) | **1.152 pb al 09/12**, +7 pb, z +0,7, pct 97 | **DISPARA 1 de 1 · PRIMERA VEZ** | 1 · n insuficiente |
| VIX > 22 ×2 | estado.md (VIXCLS) | **20,73 al 09/12**, pct 80; **26,30 provisional hoy** | 0 de 2; la provisional cruzaría — PROVISIONAL | **13 · único con muestra** |
| UST 10Y > 5,25% ×1 | estado.md (DGS10) | **4,92% al 09/12**, −9 pb, z −2,0 | 0/1, a 33 pb y alejándose | 1 · n insuficiente |
| MOVE < 100 ×2 | metricas / panel | 86,07 | Rama inferior, **7.ª sesión** | no medido |
| Mínimos NYSE 52s < 100 | panel NBD | **235** | NO CUMPLE, y empeoró | no medido |
| Participación 50d y volumen > 50% | panel NBD | 50d no medible; **volumen 12,51%, dejó de cumplir** | Conjunta en cero, **10.ª sesión** | no medido |
| USD/JPY en 160–168 | metricas / JPC | 161,724 / 161,076 | En banda | no medido |
| JGB 30Y > 4,00% | estado.md (MOF) | **3,95% al 09/12**, z −0,3 | Sin cruzar | 2 · propuesta retirada |

Tasas base, sección 8 de `estado.md`: `VIX_rojo` es el **único calibrable, 13 racimos**, con 20d −1,46%
contra una base incondicional de +1,04%; el `CCCBB_freno` que acaba de cruzar tiene **1 racimo**, así
que describe régimen y no anticipa nada. Lo que cambiaría el color: **a rojo simple**, el apagado
simultáneo de HY y CCC−BB con observación oficial, y hoy **los dos están encendidos a la vez por
primera vez**, así que el conjunto quedó más lejos que nunca.

**Mapa de régimen.** *Crecimiento × inflación:* desaceleración con endurecimiento; el cuadrante propio
y MRI **coinciden**, con el CPI clavado en el consenso y el breakeven en percentil 4. *Liquidez neta:*
**LIQ_NETA 5.875,3 bn, +101,1 bn, z +1,5, percentil 85, obs 09/12** —primer movimiento significativo
de la ventana, y al alza—, con NFCI −0,42 y STLFSI4 −0,45. *Correlación acciones-bonos:* sección 7 de
`estado.md`, **ρ20 +0,458 · ρ60 +0,353 · ρ252 −0,082**, última fecha común 09/12, 1.493 pares. Con la
convención índice contra RENDIMIENTO, positiva = la duración cubre; hoy bajaron índice y rendimiento,
así que **la lectura del día es positiva y la duración cubrió**. Una rueda no es un régimen.

## §7. Dónde SÍ / dónde NO / foco 24–72 h

**Dónde SÍ.** La duración, que por primera vez cubrió con margen y tiene la curva a favor. El dólar,
único refugio de la rueda y ahora T6. Los defensivos **como medida y no como posición**: le ganaron al
índice el mismo día en que el plan los cerró por regla, y eso hay que mirarlo dos ruedas más. Y el
volumen comprador, la única mitad medible del gatillo conjunto.

**Dónde NO.** Leer la mejora del MRI como mejora del régimen: es barra semanal en curso y su crédito
está tres observaciones atrás, así que no vio el cruce del CCC−BB. Comprar la absorción del footprint
con el CVD spot negativo en las tres ventanas. Beta de semis y proxies cripto, lo más castigado del
día en los dos mercados. Y usar el salto del VIX como si completara un contador: la fuente de gobierno
sigue en 0 de 2 hasta que publique.

**Foco 24–72 h (hora BA).** **La observación de crédito del 10/12, que publica mañana**: decide si el
segundo freno queda encendido o fue un punto, y es la única vía a rojo simple. **Viernes 11/12 16:00,
Waller**, importancia media, y es el único evento de importancia media o alta en la agenda hasta el
sábado `[calendario]`. Resultados: **Costco publicó hoy tras el cierre** y el lunes **Oracle, 300 B,
después del cierre, consenso 1,56 contra 1,95 del año anterior** `[resultados.md]`.

**Escenarios 2–6 semanas.** Se revisan los del 09/12, no se reescriben.

| Escenario | Prob. | Qué lo confirma | Qué haría el semáforo |
|---|---|---|---|
| Desaceleración con rotación y alivios intermitentes | **30%** (desde 45%) | Crédito comprimiendo con observación oficial y amplitud estabilizándose. **Sus dos piezas aparecieron el 09/12 y se deshicieron las dos hoy** | Rojo profundo → rojo simple |
| Alivio ordenado con mayor participación | **5%** (desde 10%) | Participación 50d medible sobre 50% con crédito en alivio. El volumen comprador cumplió un día y volvió a 12,51% | Amarillo selectivo |
| Deterioro con propagación desde beta alta hacia crédito | **65%** (desde 45%) | **Su mecanismo recuperó las dos piezas que había perdido y sumó una tercera**: el VIX saltó, el crédito amplió y el CCC−BB cruzó | Rojo profundo con vector ↓ confirmado |

Motivo del cambio: el tercero gana 20 puntos porque el canal que describe —beta alta primero, crédito
después— es el que se activó hoy, con semis y equity cripto liderando la caída y el CCC ampliando más
que el resto; el primero cede porque sus requisitos duraron una sesión y el segundo porque su condición
pasó de no medible a medida y fallada.

## §8. 📘 PLAN A — perfil moderado (uso privado)

Horizonte 3–6 meses. Sigue bloqueado para reentrada y **hoy no hay cambio de composición**: la única
invalidación en curso se ejecutó ayer, y nada habilita la regla de reentrada — el crédito fue al revés.

| Posición | Tamaño | Tesis en una línea | Invalidación | Catalizador |
|---|---|---|---|---|
| Cash | **75%** | Los dos frenos de crédito encendidos a la vez, por primera vez en la ventana | Apagado simultáneo de HY y CCC−BB con observación oficial | Crédito del 10/12, publica mañana |
| Duración (IEF / TLT) | 15% | **Cubrió con margen por primera vez** en tres ruedas de prueba, y la curva dejó de aplanarse | Dos ruedas con bolsa abajo y bonos abajo a la vez | Observación de crédito y Waller |
| Equiponderado (RSP) | 10% | Medidor: hoy midió que la caída la lideraron las megacapitalizaciones, no el cuerpo | Que vuelva a no separarse de QQQ en los dos sentidos — hoy se separó | Participación NYSE cuando se mida |
| ~~Defensivos no-utilities~~ | 0% | Cerrado ayer por invalidación cumplida | — | Reentrada sin regla: no vuelve hasta tenerla |

**Y la regla costó dinero el primer día.** XLV −2,28% y XLP −1,59% contra SPY −2,94%: los defensivos
cerrados ayer amortiguaron hoy. Eso no reabre la posición ni reescribe la invalidación —se cumplió
como estaba escrita— pero queda registrado como el costo observado de cumplirla. **Pre-registro de
reentrada, sin cambios:** dos observaciones oficiales de compresión de crédito, o participación 50d
medible sobre 50% junto al volumen comprador.

## §9. 📕 PLAN B — perfil ultra arriesgado (uso privado)

**Sin setup accionable. Tamaño 0% en todo.** El largo de BTC sigue fuera y hoy, por primera vez, su motivo es **medido y no falta de dato**: **la
tercera fila de ETF en positivo se cumplió** (+3.740 BTC el 09/12) y **el CVD spot ejecutado falló con
la vista de 4 h legible**, −791,0 M en 1 h y −1,96 bn en 4 h `[C4, C6]`. Una de dos condiciones no
alcanza, y con DVOL en percentil 98 el stop sigue ancho. El carry se abarató otra vez: BingX vigente
**0,0084%**, anualizado 30 días **5,5%**. Tampoco hay corto: entrar después de una rueda de −2,94% con
el VIX en percentil 94 es perseguir el movimiento, y un cruce de gatillo no anticipa dirección.
Direccional en acciones: mañana publica el crédito, información no publicada, así que no hay R/R.

**Condiciones pre-registradas, escritas antes de que pase.** Largo de BTC: CVD spot **ejecutado**
positivo en 1 h y 4 h a la vez con la vista legible, **con la cuarta fila de ETF sin revertir a
negativo**. Duración: hoy fue el primero de los dos cierres con bolsa abajo y rendimiento abajo; falta
el segundo, con el breakeven saliendo del percentil 4. Beta de crédito: CCC−BB bajo 900 pb en dos
observaciones oficiales — hoy a 252 pb. Gobierno de toda invalidación: `estado.md`; el mapa de
liquidación no gobierna ninguna.

## §10. 📊 Datos adicionales que mejorarían este análisis

1. **El CPI de noviembre no está en `calendario.md`.** Publicó hoy 10:30 BA, el árbitro BLS declara que
   no salió ninguno de sus datos y la sección 1 dice que todas las fuentes respondieron: el dato más
   importante del día falta en un archivo que se declara íntegro. Es el defecto más caro abierto.
2. **El bloque FOMC está fechado un día tarde** (decisión y conferencia el 10/12 cuando la Fed publicó
   el 09/12). Afecta a la agenda y al scorecard, no al dato.
3. **Observación de crédito del 10/12**, que publica mañana: única vía a rojo simple y única forma de
   saber si el cruce del CCC−BB es estado o punto.
4. **Participación NYSE a 50 días**: décima sesión sin medir, y sigue siendo el gap más antiguo.

**Cerrado hoy:** el **CVD de 4 h volvió a ser legible** y se cierra el punto 3 del 09/12. Y la
propuesta de actualizar el Anexo B por revisiones **se retira**: la sección 9 de `estado.md` da **0
cambios en fechas existentes sobre 34 historias** contra las 326 de ayer, así que aquellas fueron el
primer cruce contra los CSV guardados y el "0 en 149 chequeos" del anexo queda confirmado. **Quedó
fuera por tope de líneas:** las escaleras de libro, la tabla de funding por venue, la matriz de muros
por exchange, los titulares geopolíticos y la pieza del crudo del tableau.

**Propuestas de regla pendientes**
- **`CCCBB_freno`: no calibrable, 1 racimo.** Su cruce se reporta como marcador de régimen y nunca
  como anticipación. Queda registrado para cuando acumule racimos.
- **El radar se autocontradice sobre The Defiant**: lo declara bloqueado desde el 1 de octubre y
  publica tres de sus titulares. Corregir el recolector o la declaración.
- **Frescura del FCI**: seis sesiones con `data as of 02/12`. Declararlo no utilizable para el día
  cuando su frescura supere cinco días hábiles, en vez de citarlo con su fecha cada sesión.
- **Incorporar el paso de adjuntar los repositorios antes del disparo por REST**: probado dos días
  seguidos. Y **la asimetría del HY sigue sin calibrar**: entrar exige percentil 98, salir el 43.

## §11. Veredicto

La Fed subió ayer, la inflación salió hoy exactamente donde se la esperaba, y el mercado se rompió de
todas formas. Eso descarta las dos explicaciones fáciles. No fue un susto de inflación: el breakeven
apenas se movió y sigue en el fondo de su rango anual. No fue un susto de tasas: el tramo largo se
compró, la curva dejó de aplanarse y el seguro de bonos siguió abaratándose. Lo que se rompió fue el
precio de las acciones, y se rompió por donde venía frágil: la valuación de tecnología, la beta de
semis y el tramo peor del crédito.

Ahí está el hecho del día, que es de régimen y no de precio. El segundo freno se encendió. En ocho
sesiones los dos nunca habían estado prendidos a la vez, y la salida del rojo profundo está escrita
como el apagado simultáneo de los dos: hoy esa salida no se alejó un poco, se alejó de forma
estructural, porque pasó de requerir una cosa a requerir dos. Que el movimiento de los spreads sea
estadísticamente ruido no cambia nada, porque lo que decide es el nivel y el nivel cruzó. Y la mejora
de ayer duró exactamente una rueda: sus cuatro piezas —crédito comprimiendo, VIX apagándose, mínimos
bajando, volumen cumpliendo— se deshicieron todas, y tres del todo. Ayer se escribió que un tablero
que mejora en lo medible y calla en lo demás es la primera sesión de algo que todavía no tiene
segunda. No tuvo segunda.

En cripto el espejo es más limpio que ayer y sigue sin alcanzar para operar: el sesgo largo se
reconstruyó dentro de la caída y la purga se llevó a tres de cada cuatro, mientras el canal
institucional compró tres días seguidos y los tenedores viejos no vendieron. Las dos cosas son
verdaderas y la diferencia es el horizonte: el que compró vía ETF tiene meses, el que estaba largo con
apalancamiento tenía horas.

Queda el incidente del plan, que es el más instructivo. La invalidación de los defensivos se cumplió
y se ejecutó ayer; hoy, un día después, esos mismos defensivos amortiguaron mejor que el índice. La
regla costó dinero en su primera rueda de vigencia. Eso es exactamente lo que compra una regla
pre-registrada: no la razón en cada caso, sino la imposibilidad de inventar hoy el argumento que
convenga. El cash está en 75% porque una condición escrita se cumplió, y la reentrada sigue esperando
dos observaciones de crédito que hoy se alejaron.

---

*v4.0 · sesión del 10/12/2026, post-cierre · 3 de 6 búsquedas web · seis sellos al día y disparados desde la sesión.*
