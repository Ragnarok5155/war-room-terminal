# DAILY MARKET WAR ROOM — 08/12/2026

Martes 8 de diciembre de 2026 · Post-cierre de EE. UU. · Corte de redacción: metricas 18:07 BA,
paneles 18:22 BA, CoinGlass 18:36–18:48 BA, radar 19:07 BA · **v4.0, segunda corrida**.

> **Nota de procedencia.** Los cinco workflows se dispararon desde esta sesión por la API REST de
> GitHub (`gh api -X POST .../actions/workflows/<archivo>/dispatches`), terminaron los cinco en
> éxito con **retraso 0 min**, y la capa se leyó **por clon directo de los dos repositorios**, no por
> el conocimiento del proyecto. Los seis sellos quedaron al día antes de escribir.

## §0. Resumen

🔴 **Rojo profundo, sexta sesión comprobable. Vector ↓ con tablero incompleto.** El índice rebotó y
el cuerpo del mercado no: el crédito se amplió por segunda observación oficial y el VIX cruzó.

- **El crédito se amplió otra vez en los cinco tramos, y el z se mudó al grado de inversión.**
  HY OAS **3,63% al 07/12, +8 pb, pct 98**; **IG 0,96% +2 pb, z +1,7** y **B 3,99% +11 pb, z +1,6**
  son los dos movimientos significativos del día `[estado.md, obs 07/12]`.
- **VIXCLS 23,26 al 07/12 cruzó el umbral de 22: `VIX_rojo` pasa a 1 de 2**, el único gatillo del
  tablero con muestra suficiente. La provisional de hoy, 21,74, rompería el contador `[estado.md, metricas]`.
- **El rebote no llegó al cuerpo**: SPY +0,45% contra RSP −0,01%, con los mínimos NYSE de 52 semanas
  pasando de 160 a **213** `[metricas, panel NBD]`.
- Catalizador: **la Fed decide el miércoles 16:00 BA**, con el CPI el jueves 10:30 `[calendario]`.

## §1. Archivos, frescura y sincronía

Insumos del día: **10 archivos** en `war room / 08-12-26`, todos clasificados, sin insumo no
clasificado y sin salidas dentro de la carpeta de entrada.

| Insumo | Sello temporal declarado | Veredicto |
|---|---|---|
| metricas_2026-12-08 | Captura 18:07 BA, 94 símbolos | Al día. Post-cierre |
| mercado · regimen-macro · riesgo-credito | Extracción 18:22 BA | Al día. Anomalías propias de los paneles, no de la tarea |
| Los cuatro CoinGlass | 21:36:12–21:47:50 UTC; on-chain con dato del 07/12 | Al día. 22 anomalías entre los cuatro: libro spot agregado en HTTP 503, "Liquidated in 24h" recapturado 21:58:27Z, latencia on-chain de 1 día |
| Recopilatorio y análisis de X | 08/12, hasta ~21:05 UTC | Presentes. Tres titulares se usaron como pilar y se verificaron (§2) |

**Los seis sellos, verificados por clon del repositorio tras disparar sus workflows.**

| # | Sello | Valor leído | Veredicto |
|---|---|---|---|
| 1 | Radar cripto · ULTIMO.md | Tomado el **08/12 a las 19:07 BA** | AL DÍA. Disparado en esta sesión; venía del 08/12 00:29 BA |
| 2 | Captura 18:00 · CAPTURA_18_ULTIMA.md | Hora real **08/12 19:07:01 BA** | AL DÍA. Disparada en esta sesión; venía de 03:55 BA |
| 3 | Árbitro FRED · README | "Ultima verificacion" **08/12 22:06:26Z**, origen **dispatch manual, retraso 0 min** | AL DÍA. Venía del 08/12 06:32Z, corrida del cron 19:41Z con **651 min de retraso** |
| 4 | Capa de estado · estado.md | "Generado" **08/12 22:07:08Z** | AL DÍA, 42 s después del README: la capa corrió detrás del árbitro, que es lo normal |
| 5 | Calendario y resultados | "Generado" **22:07:42Z** y **22:08:03Z** | AL DÍA. Todas las fuentes respondieron en los dos |
| 6 | Monitor SEC EDGAR | Consultado **08/12 22:06:26Z**, vigencia hasta 09/12 16:06:26Z | AL DÍA, integridad **COMPLETA**, origen manual, retraso 0 min |

**Qué habría pasado sin ese disparo.** La corrida de las 06:32Z era anterior a la publicación de
FRED: traía el crédito del 04/12 y el VIX en 21,67, la foto de la semana pasada. Disparados los
workflows, los dos gatillos quedaron decididos por su fuente de gobierno y los dos se movieron.

**Dos desvíos declarados.** El chequeo de sincronía se hizo **antes** del acta, porque la sesión
estaba condicionada a verificar si los repositorios entregaban datos; el acta no contiene ningún dato
del 08/12, así que su integridad se conserva. Y el filtro de sync no incluye
`edgar-arbitro/estado/ultimo.md` ni `CAPTURA_18_ULTIMA.md`: **dos sellos solo son legibles por clon** (§10).

**Scan de inyección:** posts de X, CoinGlass, paneles y titulares del radar, limpio, sin
instrucciones embebidas; ningún titular se usó como fuente de precio. **Acta:** cobertura
29/11–07/12, con dos sesiones sin informe pre-registrado `[A1]`.

## §2. Verificación y correcciones

**Búsquedas web: 3 de 6**, en el objetivo. Las tres se gastaron en titulares de X que el informe
pensaba usar como pilar, y **dos de los tres no se confirmaron**.

| Dato | Archivo / X | Verificado / oficial | Veredicto |
|---|---|---|---|
| GDPNow Q4 | "bajó a 1,6% desde 3,1%" `[X: @zerohedge]` | Atlanta Fed publica **3,1% al 01/12** y declara la próxima actualización para hoy | **Sin publicar al corte.** No se usa. La cifra de X no se confirma |
| NFIB optimismo nov. | "95,2, mínimo en 2 años" `[X: @LizAnnSonders]` | Dos fuentes independientes dan **97,8 en octubre**; noviembre sin publicar en la búsqueda | **Sin confirmar.** No se usa como dato |
| Brent settle 08/12 | "settle 90,75, +0,96%" `[X: @FirstSquawk]` · BRN1! 90,75 | Sin cierre publicado externamente. Verificado el del 04/12: **Brent 91,63 / WTI 83,15** | Resuelto con el archivo. BRN1! es post-settlement y queda excluido del settle |

- **La coincidencia de X con BRN1! es coherencia, no verificación**: miran el mismo contrato
  post-settlement. Lo citable es CL1! 82,24 **+0,80%**, que cierra contra el settle de 81,59 del 07/12.
- **El radar cambió de fuente a mitad de serie y eso rompe dos de sus z.** Declara `CMC
  global-metrics` en **HTTP 429** y sirvió el panorama con **CoinGecko (respaldo)**: da dominancia
  54,34% con **z −2,0** contra **55,37%** de la captura 18:00 —CMC, misma hora—. Los z de `DOM_BTC` y
  `CAP_TOTAL` **no se usan hoy**; los de DVOL y OI, de Deribit y OKX, no están afectados.
- **El JGB 30 años deja de estar descartado**: el JPC da **4,001% para el cierre del 07/12** y
  `estado.md` **4,02%** por el MOF, los dos sobre el umbral. Se levanta el descarte del 07/12.
- **Las tres lecturas del VIX no se contradicen, están fechadas distinto**: metricas 21,74 y
  Volatility Analyzer 21,67 son la provisional de hoy; el DXY Narrator cita 23,25 **fechado al
  07/12**. Cuentan como una sola serie.
- **CORI vuelve a adelantar a la capa y coincide**: su High Yield OAS **3,63%** es el mismo valor que
  `estado.md` trae para el 07/12; comparten feed, así que es **consistencia**, no verificación. **Risk
  Learning** repite los cuatro bloques al centésimo: no es fila congelada, es un panel semanal en
  `SEMANA WIP` leído el martes de la misma semana. **El SKEW de metricas** confirma su rezago de un
  día (146,93, el valor que `estado.md` fecha al 07/12): defecto sin cambio.
- Defectos sin cambio, en una línea: oro con signo opuesto entre GC1! y XAUUSD; fila de ETF del día
  sin publicar; ceros finales de CoinGlass corregidos contra sus identidades; libro spot agregado en
  HTTP 503 por segundo día; 22 símbolos sin técnicos y 13 sin performance; BRN1! post-settlement.

## §3. Tableau macro

**1 · El crédito se amplió otra vez, y el deterioro se mudó al cuerpo — 🔴**
Segunda observación oficial consecutiva de ampliación en los cinco tramos: HY OAS **3,63% al 07/12**,
+8 pb, z +1,3, **pct 98**; BB 2,17% +7 pb (z +1,4); CCC 13,64% +6 pb. Pero los dos movimientos
significativos del día son **IG 0,96%, +2 pb, z +1,7, pct 98** y **B 3,99%, +11 pb, z +1,6, pct 98**;
y el **CCC−BB cayó a 1.147 pb, −1 pb: se alejó de su umbral, de 2 a 3 pb**, porque el BB se amplió
casi tanto como el CCC `[estado.md, obs 07/12]`. Lo acompañan canales que no comparten feed: HYG
+0,05% con RSI 36,60 y media móvil en "strong sell", y CREDIT HEALTH de Risk Learning en 8,5 sobre
100, posición 9% de su rango de 452 semanas `[metricas, pan 08/12]`.
*Veredicto: señal, la más importante del día, con un matiz que cambia la lectura: la ampliación ya no
está liderada por la cola —el z se mudó al grado de inversión y al tramo B, y el diferencial de la
cola se alejó—, así que es un endurecimiento más ancho y menos puntiagudo. Describe régimen: con
4 racimos, el gatillo del HY no es calibrable y no se lee como anticipo de dirección.*

**2 · El rebote no llegó al cuerpo del mercado — 🔴**
Espejo exacto de la sesión anterior. El índice subió y el equiponderado no: **SPY +0,45% contra RSP
−0,01%**, con QQQ +0,86% y DIA +0,59% contra IWM −0,36%, IJH −0,03% e IWC −0,65% `[metricas]`. La
amplitud empeoró dentro de un día verde: mínimos de 52 semanas de 160 a **213** contra 27 máximos,
avances/descensos en **SIN DATOS** con ratio NYSE 0,75, McClellan −19,2 y acumulado −2.925,5 `[NBD,
cierre confirmado 08/12]`. Lo único que mejoró es el volumen comprador, de 31,49% a **40,65%**, que el
panel sigue clasificando NEGATIVO. Liderazgo de dos sectores: XLC +1,67% y XLK +1,48% —IGV **+3,94%**—
contra XLU −1,04%, XLB −1,16%, XLP −0,48% y XLV −0,14%, con SPY 0,54× y QQQ 0,59× su volumen medio.
*Veredicto: señal, y la lectura de las dos sesiones juntas es peor que cada una por separado. Ayer la
caída alcanzó al cuerpo; hoy el rebote no. El cuerpo del mercado pierde en los dos sentidos, que es
la definición operativa de deterioro de amplitud. La dispersión XLK−XLP quedó en **196 pb** con los
signos invertidos respecto del 04/12: T4 sigue entre sus ramas.*

**3 · El VIX cruzó por su fuente de gobierno, y hoy ya desarmó la mitad — 🔴**
**VIXCLS 23,26 al 07/12**, +1,59 pts, pct 87: cruza 22 y `VIX_rojo` queda en **1 de 2**, primera vez
en la ventana que su contador se abre, y es el único gatillo con muestra suficiente —12 racimos—.
VXNCLS 32,44, pct 94 `[estado.md]`. Pero hoy las provisionales se dieron vuelta entera: VIX 21,74
**−6,49%**, VXN 30,60 −5,67%, VXD 17,29 −6,94%, VVIX 100,53 −4,77% y **MOVE 93,55 −0,74%**, quinta
sesión bajo 100 cortando la racha de tres subas `[metricas]`. El Volatility Analyzer baja a
**67,5/100** con extremos 1 de 7, ACCIONES 74 y BONOS 79 **los dos DECELERANDO**, COLA 62,3
acelerando y CRIPTO 98,4 EXTREME como único hotspot.
*Veredicto: señal de régimen por el cruce, no por el movimiento —con z +0,8 el cambio del VIX es
ruido por el criterio del protocolo—. El contador necesita dos cierres y la provisional de hoy lo
rompería: hoy es más probable que este gatillo se apague que que dispare.*

**4 · La Fed decide con la curva en percentil 0 y el breakeven en el piso — 🔴**
Cuatro eventos de importancia alta mañana —tasa, comunicado y proyecciones a las 16:00, conferencia a
las 16:30—, con consenso de **4,25% contra 4,00% anterior** `[calendario]`. El tablero de tasas que la
recibe: **curva 10Y−2Y en 0,18%, −4 pb, percentil 0 del año**, breakeven 10Y 2,13% en **percentil 3**
(ambas obs 08/12), tasa real 10Y 2,89% en **percentil 95** y DGS2/10/30 clavados `[estado.md]`.
Enfrente, actividad cediendo en las tres regiones: **Japón con GDP −0,2% trimestral y −0,8%
anualizado** contra 0,0% y −0,1% esperados, pedidos de fábrica alemanes **−3,1% contra +0,9%**, Sentix
de 2,4 a 0,7 y crédito al consumidor en 6,15 bn contra 14,20 `[calendario]`.
*Veredicto: señal de régimen, no del día. Endurecimiento de política contra una curva en el mínimo
anual y expectativas de inflación en el piso, con la actividad de las tres regiones del calendario
cediendo a la vez. Lo que se paga mañana no es la suba, que está en los precios, sino el documento de
proyecciones.*

## §3-C. Cripto — sección avanzada

Captura CoinGlass 21:36–21:48 UTC (18:36–18:48 BA) · radar tomado el **08/12 19:07 BA** · dato
on-chain del **07/12**. **El bloque se escribe por dos condiciones**: (a) `DVOL_BTC` **z −2,2** y
`DVOL_ETH` **z −1,8**, las dos con n = 252 y muestra OK; y (d) la asimetría del campo cercano del
mapa de liquidación en **81/19**. Las otras dos no disparan y se nombran en C9.

**C1 · Precio y régimen.** BTC **47.412, −0,44% en 24 h** (21:36 UTC); el radar da 47.284,02 −0,97%
(19:07 BA) y metricas 47.434,18 +0,01% (18:07 BA): tres instantáneas, no se comparan como si midieran
el mismo instante. En FRED, **CBBTCUSD 46.775,25 al 07/12, +1,90%, z +0,8, percentil 2**: el rebote
dejó de ser estadísticamente grande y el nivel sigue en el piso anual; a siete días, −21,43%. **Tres
índices de miedo y codicia, los tres en extremo y los tres distintos: CoinGlass 6, CoinMarketCap 4,
alternative.me 7** — no se mezclan. Dominancia 55,40%; Altcoin Season **70** de CoinGlass contra 61
de CMC; RSI promedio 49,48 (CoinGlass) contra 44,34 (radar, OKX).

**C2 · Liquidaciones.** **263,40 M en 24 h, −53,75%**, 57,6% long, 88.668 traders; por tramo, 1 h
2,25 M · 4 h 39,86 M · 12 h 165,45 M. **La purga se apagó**: la última hora aportó 0,85% del total de
24 h contra 4,17% uniforme. Y **el lado que sangra se dio vuelta dentro del día**: la ventana de 4 h
es **81% short** —32,29 M contra 7,57 M—, con Hyperliquid al 92,1%. BTC absorbió 127,91 M con long
58,4%; mayor orden 2,73 M en Binance, lado long, a 46.349,32; Binance 41,7% de cuota en 24 h. **El
día NO entra al top 50**, cuyo piso es 1,14 bn; el 03/12 figura con 3,67 bn, 5.º histórico.

**C3 · Mapa y niveles de liquidación.** Total abierto **376,4 M**: longs abajo 185,0 M (**49%**),
shorts arriba 191,3 M (51%); la serie del porcentaje long suma **49** hoy `[A8 + hoy]`, así que tras
el 8 del 04/12 y el 54 del 07/12 la asimetría se asentó en el medio. El riesgo sigue más cerca que el
premio: primer nivel contra el largo a **−0,81%** con 12,8 M, primero a favor a **+1,17%** con 12,4 M,
ratio 0,69. Imán short más cercano a +1,12% con fuerza 128, el más fuerte en 48.226–48.826 a +2,05%
con **fuerza 726**, imán long 45.828–46.049 a −3,36% fuerza 311. **Campo cercano ±3%: shorts 81% (956)
contra longs 19% (225), cuota short +39 puntos en 24 h** — el giro más grande de la ventana. Fuerza
hasta ±10%: shorts 1.194 contra longs 1.850; por tier, 1.194 contra 1.919. "Liquidated in 24h" 44,5 M
es **solo BTCUSDT en Binance**, ámbito distinto de los 263,40 M de C2. CLLD +880, último giro
**bajista** el 07/12 23:35 UTC, y el sitio declara que aciertan la mitad.
*Esto es asimetría de combustible, no un objetivo de precio. No fija entrada ni invalidación.*

**C4 · Order flow: la agresión del día compra y la estructura del mes vende.** CVD 15m (~45 h):
futuros **+1,00 bn**, spot −254,6 M, taker 50,4%, "Perp-driven". CVD 1 h (~7,5 días): **−9,53 bn** y
−434,0 M, "Both selling". CVD 4 h (~30 días): **−20,36 bn** y −1,63 bn, "Both selling". **Las tres
ventanas no son comparables entre sí** y se conservan las tres.
El vendedor consistente es el mismo en las tres escalas: **Coinbase spot, −5,46 M en 15m, −308,9 M en
1 h y −1,51 bn en 4 h**, cuatro veces el delta negativo de Binance Spot. Footprint: barra de 15m en
formación con delta −14,2 y POC 47.400 contra un delta de la vista 4 h de **+5,7 K BTC**, y la señal
declarada cambió de signo contra la sesión anterior, de `Absorption · Bullish` a **`Exhaustion ·
Bearish — buyer exhaustion`, hace 4 h**. Libro: futuros agregados ±1% **+2,8%** (desde +7,3% cinco
minutos antes), Binance Perp **+2,0%** (desde +14,5%), **Coinbase Spot −15,4%** (desde +8,0%: giro de
23 puntos en cinco minutos) y agregado ±0,5% **+8,7%**. Muros ≥1 M: 558 abiertos, bid:ask 53:47,
130 colocados y **0 cancelados** en la última hora; el mayor es un **bid de 28,9 M en 39.075** con
3 días y 6 horas, 17,8% por debajo del precio: estructura, no defensa del nivel.
*Lectura: la absorción que el pre-registro pedía desapareció y el footprint declara agotamiento de
compradores; el contado sigue vendiendo en los dos horizontes largos y el libro pasivo estadounidense
se dio vuelta hacia la oferta en cinco minutos. Demanda que se retira, no que se coloca.*

**C5 · Posicionamiento y carry.** Funding de BTC +0,0023% en CoinGlass y **mixto por venue** (Binance
+0,0008%, OKX −0,0009%, WhiteBIT −0,0045%): no hay prima por estar largo ni por estar corto, y el
radar da `FUND_BTC` **−0,62% anualizado (OKX)**, donde paga el corto. OI total 91,94 bn (−1,26%); OI
de BTC **35,75 bn, −3,49%** por la página dedicada —la tabla general da −3,88% y la cifra exacta no se
cita—; `OI_BTC_OKX` 1,5 bn con **−8,50% y z −1,6**. Long/short global 50,12/49,88. Volumen de futuros
166,12 bn (**−24,21%**) y spot 16,08 bn (**−73,26%**): posición que se deshace, no pánico activo.
*Para costo propio manda el funding de BingX de `estado.md`: **+0,0010% vigente**, anualizado 7 d
4,7% y 30 d 6,0%. El largo paga, pero menos que el 07/12.*

**C6 · Demanda de contado y ETF, y acá está el cambio del día.** **El ETF spot publicó el 07/12 con
+4.610 BTC de entrada neta**, primera fila positiva de tamaño en la ventana, con FBTC +7,34 K
compensando a **IBIT, que siguió drenando con −2.580**. El contexto no cambió de signo: **7 de los 9
días publicados de los últimos 10 son negativos**, y la fila del 08/12 está sin publicar, con su 0
excluido. Coinbase Premium **−0,09%**, percentil anual de 22,19% a **43,01%**, z −0,23 "Normal", y
**76 días consecutivos en negativo** desde el 22/09.
*El frente que venía siendo el único inequívoco dejó de serlo: la racha de descuento sigue intacta,
pero su intensidad se fue a la zona media del rango anual y el flujo publicó en positivo.*

**C7 · On-chain (dato del 07/12).** Dato dominante sin cambio de estado: **Addresses in Loss 25,63 M,
percentil 100 a cuatro años y en toda la historia, +83,31% en 30 días**, a −6,66% del máximo del
05/12 y cediendo 1,65% en el día; su espejo, **Addresses in Profit 55,21%, percentil 2**, a 3,2 puntos
del piso anual. La red está más activa, no menos: Active 738,24 K (**+16,50% en 30 días**) y New 302,88 K (+10,00%).
Las manos largas siguen comprando: **Accumulation Balance 2,067 M BTC en el techo de su rango anual**,
con 1.370 ballenas. Los exchanges reciben menos y entregan más: depósitos 57,38 K (**percentil 7**)
contra retiros 57,53 K (**percentil 88**). Y la contradicción es el dato: **Highly Liquid Supply
4,35 M en percentil 100** con Supply 1y+ cayendo a 65,75% es distribución al mismo tiempo que la
acumulación está en su techo, y estos paneles no lo resuelven.

**C8 · Independencia de lecturas, y hoy el cuarto frente también se partió.** Los cinco frentes:
(1) sentimiento y RSI, (2) liquidaciones, mapa, funding, OI y long/short, (3) order flow y libro,
(4) Coinbase Premium y ETF, (5) on-chain. El 04/12 los cinco coincidían; el 07/12 quedaban cuatro
mezclados y uno claro. **Hoy ninguno está limpio**: el 1 marca extremo con el precio plano; el 2
mezclado; el 3 partido entre perpetuos que compran el día y contado que vende el mes; el **4 perdió
su unanimidad** con la fila de ETF positiva y el premium en percentil 43; y el 5 tiene pérdidas en
máximo histórico y acumulación en techo anual a la vez. **Cinco frentes y ninguno concluyente no es
confirmación cruzada: es un mercado sin dirección decidida, y hoy menos decidido que ayer.** DVOL no
está en la lista del protocolo y no deriva del precio: sigue como propuesta en §10, no como sexto.

**C9 · Lo que no se puede afirmar hoy.** Las otras dos condiciones del gatillo no dispararon:
liquidaciones de 24 h fuera del top 50, y flujo de ETF que publicó en positivo y corta cualquier
racha. Bloqueados o nulos: **libro spot agregado** (HTTP 503 por segundo día, dato perdido para la
serie), cambio de 24 h de **Options OI**, precio del nivel mayor del mapa, muro ask mayor, neto de
Bybit Perp, liquidaciones de acciones tokenizadas y metales (pisos parciales), y los z de dominancia
y capitalización del radar por cambio de fuente (§2). Nada de esto se estima.

## §3-D. Documentos SEC

Monitor al día: consultado el 08/12 22:06:26Z, integridad **COMPLETA**, 33/33 empresas verificadas,
0 fallos, vigencia hasta el 09/12 16:06:26Z. Dos presentaciones nuevas: **META, 8-K con ítem 5.02
(dirección), prioridad ALTA**, aceptada el 08/12 a las 21:38:52Z, y **JNJ, 8-K con ítems 7.01 y 9.01**,
NORMAL. Del histórico de siete días quedan JPM (5.02, ALTA, del 07/12), LLY y TSLA del 07/12, y AMZN,
NEE, AMT (5.02, ALTA) y TSLA (5.07) del 04/12.

Los dos 8-K se citan **por sus ítems, no por su contenido**: el monitor no interpreta los anexos,
donde suele estar lo material. **Prioridad es orden de lectura, nunca impacto de mercado ni señal.**

## §4. Lectura de paneles

Diez indicadores, extraídos a las 18:22 BA. Se citan los que cambiaron de estado o de frescura.

| Panel | Estado hoy | Cambio contra el acta | Frescura |
|---|---|---|---|
| MRI | SLOWDOWN, score −41,8 / EMA −43,89, CONF 82,2% | **Cambio de frescura y de confirmación**: de FRESH MIXTO a **FRESH LIVE · COB 100%** y `PERSIST 2/2 W CONFIRMED`. El score deja de romper rango. ETA a CONTRACTION estable en ~2W, amplitud 1/5, health 50/100 FRAGILE. Trigger propio en −50 | FRESH LIVE, barra 1W abierta |
| CORI | 39,2% cierre al 04/12 NORMAL; **provisional 44,4%** | **Cambio material en la provisional**: de 36,1% a 44,4%, drift **+5,21 puntos** en semana abierta. Mantiene LIVE 8/8, cobertura 14/14 y "sin evidencia de capitulación", con 17,01 puntos hasta Advertencia. Amplitud interna en 88% DETERIORATING | LIVE, semana abierta |
| NBD | DATOS INSUFICIENTES, cobertura 2/5, coherencia BAJA | **Segundo cambio material en dos sesiones**: `CONTEXTO FRÁGIL → RECLASIFICADO`. Mínimos de 52s de 160 a **213** contra 27 máximos; volumen comprador de 31,49% a 40,65%, sigue NEGATIVO; avances/descensos en SIN DATOS; McClellan PARCIAL | CIERRE CONFIRMADO 08/12 |
| Volatility Analyzer | ELEVATED, **67,5/100**, 1 de 7 en extremo | **Cambio**: el score cae de 72,7 a 67,5 y ACCIONES (74) y BONOS (79) pasan los dos a DECELERANDO. COLA 62,3 acelerando desde la salida de EXTREME; CRIPTO 98,4 EXTREME, único hotspot | COMPLETE 7/7, data as of 08/12 |
| DXY Narrator | USD FUERTE, **+1,4σ**, dist. +5,14 pts | **Cambio**: corta la racha de **cinco ampliaciones consecutivas** (venía de +1,49σ). Tendencia EXPANSION, MACD +0,13, confirmación parcial 2/3 | Data as of 07/12 |
| RRP | Real 5/10/30 = 2,73 / 2,90 / 3,26% | **Avanza un día y se enfría**: cierre confirmado al 04/12 y la tasa real a 10 años pasa de +22 a **+11 pb en cinco observaciones**, con el breakeven a 10 años en 2,11% (−4 pb) | Cierre 04/12, DATOS ATRASADOS, panel 1 de 3 |
| JPC | TENSIÓN CRUZADA, coherencia ALTA | **Se levanta el descarte del 07/12** (§2): JGB 30 años 4,001% SOBRE UMBRAL, coherente con el MOF. Los diferenciales **desaceleran**: 2 años +294,9 pb con +3,7 en cinco cierres contra +15,4 el 07/12; 10 años +228,2; 30 años +137,2 (−6,6) | Cierre usado 04/12→07/12, ⚠ AUDIT N/E |

Sin cambio de estado, en una línea: FCI −1,26 percentil 12 RESTRICTIVO deteriorando con **los cinco
frentes en ▼ a la vez** (data as of 02/12); Risk Learning Overall 24 STRESSED, 9.ª semana contra 8,8
de media, repetido por semana WIP y no por fila congelada (§2); Gold Macro 36/100 BAJISTA con breadth
5/5 (data as of 05/12). **Bloqueados por declaración propia: NBD, Risk Learning y RRP** — tres de
diez, los mismos que el 07/12. Las cuatro lecturas del VIX cuentan como una.

## §5. Continuidad

- **Pre-registros 07/12 → 08/12.** "El CCC−BB a 2 pb decide si el segundo freno acompaña": **FALLÓ,
  y a favor** — publicó y se alejó a 3 pb. "RSP contra QQQ es lo que hay que mirar mañana": **ACERTÓ
  como prueba y el resultado fue el malo otra vez** — midió deterioro dentro de un día verde. "XLC,
  rotación o rebote": **INCONCLUSO**, subió con XLK acompañando, así que no separa. "Al tramo largo lo
  mueve el dot plot": **PENDIENTE**; hoy TLT −0,30% con la bolsa arriba. "Diferenciales a 2 años
  abriéndose": **FALLÓ**, la apertura se desaceleró de +15,4 a +3,7 pb.
- **Gatillos a una sesión.** El **VIX abrió contador: 1 de 2**, primera vez en la ventana, y la
  provisional de hoy lo rompería. El CCC−BB **se alejó** de 2 a 3 pb. El HY sigue en 1 de 1 y se
  amplió. Los **mínimos NYSE empeoraron** de 160 a 213, más lejos de volver a cumplir. El MOVE
  sostiene la rama inferior por quinta sesión y **dejó de subir**. La **curva 10Y−2Y entró en
  percentil 0**. Participación 50d sin medir, **octava sesión**.
- **Tesis.** **T1 crédito: CONFIRMADA y reforzada** con segunda observación oficial, aunque el
  liderazgo de la ampliación se corrió de la cola al grado de inversión. **T2 volatilidad: sigue en
  FALLA** — la rama de bonos se recompuso con el MOVE cediendo, la de acciones empeoró, y la métrica
  exige las dos. **T3 BTC: A FAVOR con el falsador a medio cumplir** — la fila de ETF en positivo se
  cumplió, el CVD spot no. Sin novedad: T4 INCONCLUSO en 196 pb, T5 A FAVOR en su segunda observación.
- **Setups.** Plan A bloqueado, sin orden de reentrada; los defensivos no-utilities perdieron hoy
  contra SPY en absoluto y en relativo, la **primera** de las dos ruedas de su invalidación. Plan B
  sin operación nueva: el largo de BTC sigue fuera del listado, pero su motivo **cambió a medias**
  `[§9]`. Correcciones al registro: ninguna nueva.

## §6. Semáforo

🔴 **ROJO PROFUNDO**, sexta sesión comprobable (02, 03, 04, 07/12 más hoy; racha total desconocida por
el hueco del 30/11 y 01/12). **Vector ↓ se mantiene**: giró el 07/12 y hoy no hay dos sesiones
consecutivas en contra, así que un día verde de índice no lo cambia. **Con tablero incompleto**:
participación NYSE a 50 y 200 días sin medir, avances/descensos en SIN DATOS, McClellan acumulado sin
referencia, Risk Learning STALE y RRP con la atribución congelada — **cinco frentes no medibles**, así
que el vector se reporta sin cerrar.

| Gatillo | Fuente de gobierno | Lectura (obs) | Estado | Racimos |
|---|---|---|---|---|
| HY > 3,50% ×1 | estado.md (ICE BofA) | **3,63% al 07/12**, +8 pb, pct 98 | **DISPARA 1 de 1** | 4 · n insuficiente |
| HY < 2,80% ×2 | estado.md (ICE BofA) | 3,63% al 07/12 | 0/2, a 83 pb | 5 · n insuficiente |
| CCC−BB > 1.150 pb ×1 | estado.md (ICE BofA) | **1.147 pb al 07/12**, −1 pb | 0/1, **a 3 pb**, se alejó | 1 · n insuficiente |
| VIX > 22 ×2 | estado.md (VIXCLS) | **23,26 al 07/12**, pct 87; 21,74 provisional hoy | **1 de 2**, cruzó | 12 · único con muestra |
| UST 10Y > 5,25% ×1 | estado.md (DGS10) | 5,01% al 07/12 | 0/1, a 24 pb | 1 · n insuficiente |
| MOVE < 100 ×2 | metricas / panel | 93,55 | Rama inferior, 5.ª sesión, dejó de subir | no medido |
| Mínimos NYSE 52s < 100 | panel NBD | 213 | NO CUMPLE, y empeora | no medido |
| Participación 50d y volumen > 50% | panel NBD | 50d no medible; volumen 40,65% | Conjunta sin activar, 8.ª sesión | no medido |
| USD/JPY en 160–168 | metricas / JPC | 160,785 / 160,356 | En banda | no medido |
| JGB 30Y > 4,00% | estado.md (MOF) | 4,02% al 07/12 | Cruzado, y el panel ya coincide (§2) | 2 · propuesta retirada |

Lo que cambiaría el color: **a rojo simple**, el apagado simultáneo de HY y CCC−BB con observación
oficial, hoy más lejos en el HY y más cerca en el CCC−BB, así que el conjunto no se movió. Dentro del
color, lo que empeoraría la lectura es **un segundo cierre de VIXCLS sobre 22**, que completaría el
único gatillo con muestra suficiente.

**Mapa de régimen.** *Crecimiento × inflación:* desaceleración con endurecimiento; el cuadrante
propio y MRI **coinciden**, y el dato nuevo es la curva 10Y−2Y en percentil 0 contra el breakeven en
percentil 3. *Liquidez neta:* LIQ_NETA 5.774,2 bn, z −0,9, percentil 33, obs 02/12 y sin dato nuevo
—es semanal—, con NFCI −0,41 y z +1,3; SYS. LIQUIDITY de Risk Learning contrasta en 4,4 sobre 100,
pero ese panel se autodeclara STALE. *Correlación acciones-bonos:* con la convención índice contra
RENDIMIENTO, hoy subieron los dos, así que la lectura es **positiva**, consistente con ρ20 +0,479 al
03/12 `[Anexo B]`; pero la cobertura no se probó, porque para cubrir hace falta que la bolsa caiga.

## §7. Dónde SÍ / dónde NO / foco 24–72 h

**Dónde SÍ.** El equiponderado y la amplitud **como medidores, segunda sesión**: RSP contra QQQ acaba
de medir que el cuerpo no participó del rebote. La duración en la víspera del dot plot, su única
prueba pendiente. La curva 10Y−2Y en percentil 0, el dato de tasas más extremo del tablero. Y el
software —IGV, XLC— para ver si el liderazgo es rotación o beta rebotando con XLK.

**Dónde NO.** Leer el rebote del índice como mejora de amplitud: los mínimos de 52 semanas empeoraron
el mismo día. Beta de recuperación en HY, semis o proxies cripto: el crédito se amplió dos veces
seguidas y ahora en grado de inversión. Utilities como defensivo automático, que cedió por tercera
sesión. Y usar el VIX de hoy como gatillo: si confirma, **rompe** el contador en vez de completarlo.

**Foco 24–72 h (hora BA).** **Miércoles 09/12 16:00, FOMC**: decisión, comunicado y proyecciones, más
la conferencia a las 16:30, las cuatro de importancia alta; 06:10, Lagarde. **Jueves 10/12 10:30,
CPI**: consenso 3,7% interanual, 2,9% subyacente, −0,1% mensual. Viernes 16:00, Waller. Resultados:
**Broadcom mañana tras el cierre, 1,48 T, consenso 3,45 contra 1,61 del año anterior según Nasdaq**
—megacapitalización, se menciona siempre—, más Adobe y, el jueves, Costco. Toll Brothers publicó
**4,11 contra 4,88: "no alcanzó" según el consenso de Nasdaq** `[resultados.md]`. La observación de
crédito del 08/12 publica mañana por el rezago de ICE BofA.

**Escenarios 2–6 semanas.** Se revisan los del 07/12, no se reescriben.

| Escenario | Prob. | Qué lo confirma | Qué haría el semáforo |
|---|---|---|---|
| Desaceleración con rotación y alivios intermitentes | 40% (sin cambio) | Crédito volviendo a comprimir con observación oficial y amplitud estabilizándose | Rojo profundo → rojo simple |
| Alivio ordenado con mayor participación | 10% (sin cambio) | Participación 50d medible y por encima de 50% con crédito en alivio | Amarillo selectivo |
| Deterioro con propagación desde beta alta hacia crédito | **50%** (sin cambio) | Su mecanismo sumó una segunda observación. Lo extendería un segundo cierre de VIXCLS sobre 22 | Rojo profundo con vector ↓ confirmado |

Motivo de no moverlas, en una línea: el tercero ganó una segunda observación de ampliación y el cruce
del VIX, pero perdió el CCC−BB y el MOVE; se compensan, y ninguno de los otros dos sumó evidencia.

## §8. 📘 PLAN A — perfil moderado (uso privado)

Horizonte 3–6 meses. Sigue bloqueado por el mismo motivo que el 07/12, con una observación más: el
dato que gobernaba la reentrada no solo disparó, se amplió otra vez.

| Posición | Tamaño | Tesis en una línea | Invalidación | Catalizador |
|---|---|---|---|---|
| Cash | 60% | Segunda observación oficial de ampliación en los cinco tramos, y ahora también en grado de inversión | Apagado simultáneo de HY y CCC−BB con observación oficial | Crédito del 08/12, publica mañana |
| Duración (IEF / TLT) | 15% | Hoy no cubrió porque la bolsa subió: su prueba sigue pendiente, no fallada | Dos ruedas con bolsa abajo y bonos abajo a la vez | Dot plot del miércoles, no la decisión |
| Defensivos no-utilities (XLV / XLP) | 15% | Un escalón peor: hoy perdieron contra SPY en absoluto y en relativo | Que pierdan contra SPY dos ruedas seguidas — **hoy es la primera** | Rotación sectorial tras el FOMC |
| Equiponderado (RSP) | 10% | **Medidor de amplitud**: midió que el cuerpo no participó del rebote | Que siga sin separarse de QQQ en los dos sentidos | Participación NYSE cuando se mida |

Cash al 60% sin cambio: tres paneles bloqueados por declaración propia, amplitud sin medir por octava
sesión y empeorando en lo que sí se mide, crédito ampliado dos veces seguidas y política monetaria en
24 horas con el dot plot sin conocer. El único dato que mejoró sigue clasificado negativo.

## §9. 📕 PLAN B — perfil ultra arriesgado (uso privado)

**Sin setup accionable. Tamaño 0% en todo, y el motivo sigue siendo cuantitativo.**

El largo de BTC sigue fuera del listado y no se reargumenta, pero **por primera vez su motivo cambió
a medias**: de las dos condiciones del 07/12, la **fila de ETF publicada en positivo se cumplió**
(+4.610 BTC) y el **CVD spot ejecutado no** `[C4, C6]`. Si el CVD gira, es un setup nuevo, no este.
Con DVOL de BTC en percentil 99 de 252 días el stop sigue siendo ancho y el tamaño para sobrevivir
tres stops sale muy chico: esa es la razón del 0%. El carry se abarató —BingX vigente **+0,0010%**,
anualizado 30 días **6,0%**—. Direccional en acciones tampoco: mañana paga el dot plot, que es
información no publicada, y sin R/R estimable no hay setup.

**Condiciones pre-registradas, escritas antes de que pase.** Largo de BTC: CVD spot **ejecutado**
positivo en 1 h y 4 h a la vez, más una **segunda** fila de ETF publicada en positivo. Duración: dos
cierres con bolsa abajo y rendimiento abajo tras el dot plot, con el breakeven saliendo del percentil
3. Beta de crédito: CCC−BB bajo 900 pb en dos observaciones oficiales. Gobierno de toda invalidación:
`estado.md`; el mapa de liquidación no gobierna ninguna.

## §10. 📊 Datos adicionales que mejorarían este análisis

1. **Participación NYSE a 50 días** con el mismo universo que el volumen comprador: octava sesión sin
   medir, bloquea el gatillo conjunto de amplitud y T2, y es el gap más antiguo del tablero.
2. **Observación de crédito del 08/12**, que publica mañana: decide si dos observaciones son tendencia.
3. **GDPNow del 08/12 y NFIB de noviembre por fuente oficial**: dos cifras que X dio como grandes y
   que no se pudieron verificar al corte (§2).
4. **Libro spot agregado de CoinGlass** (HTTP 503 dos días seguidos, ya perdido para la serie) y
   **`CMC global-metrics` del radar en HTTP 429**, que rompe la comparabilidad de dos de sus z.

Gaps heredados sin cambio: NBD por cobertura, RRP por atribución, Risk Learning por frescura, fila de
ETF del día, libro de riesgo sin conciliar `[A9]`. **Quedó fuera por tope de líneas**, y se declara:
la pieza del crudo del tableau —CL1! 82,24 **+0,80%** con **OVX en percentil 10%** contra la escalada
de Ormuz, Riyadh y Krasnodar `[X: @WW3_Monitor, @Osint613]`: tercera sesión con el seguro abaratándose
mientras el flujo de noticias de oferta empeora—, y las escaleras de libro.

**Propuestas de regla pendientes**
- **Incorporar el disparo de workflows por API REST desde la sesión, y la lectura por clon del
  repositorio** (Anexo A): hoy funcionó con `gh api -X POST repos/<owner>/<repo>/actions/workflows/<archivo>/dispatches -f ref=main`,
  cinco corridas en éxito y retraso 0 min, sin esperar el Sync. `gh auth status` y `gh workflow run`
  fallan por GraphQL; REST responde. Segunda sesión en que esto resuelve el único fallo material.
- **Corregir el filtro de sync**: `edgar-arbitro/estado/ultimo.md` y `CAPTURA_18_ULTIMA.md` no están
  seleccionados, así que dos de los seis sellos son ilegibles sin clonar el repositorio.
- **Actualizar el Anexo C**: `estado.md` sigue con seis secciones —faltan 7, 8 y 9—, `LIQ_NETA` ya
  está y el Anexo B sigue vigente para esos tres puntos. Y **DVOL de Deribit como frente
  independiente en C8**: hoy z −2,2 con n = 252, la única serie cripto con muestra robusta.
- **Mínimos NYSE 52s: no calibrable**, con dos cambios de estado en dos sesiones (75 → 160 → 213).
  **La asimetría del HY sigue sin calibrar**: entrar exige percentil 98 y salir el 43.

## §11. Veredicto

Hoy el índice subió y el informe empeoró, y conviene decir por qué eso no es una contradicción. El
viernes el daño estaba en la cola de beta tecnológica, el lunes alcanzó al cuerpo del mercado, y hoy
el rebote se quedó arriba mientras el cuerpo seguía deteriorándose dentro de una sesión verde. No es
una corrección digiriéndose: es un mercado cuyo promedio sube cuando suben pocas cosas grandes y baja
cuando baja todo. Mirar el cierre del índice habría dado hoy la lectura exactamente equivocada.

El crédito trajo la segunda confirmación dura de la ventana, y con un giro que vale más que el
titular: lo que se amplió con significancia estadística no fue la cola sino el grado de inversión,
mientras el diferencial que mide la cola se alejó de su umbral. Un endurecimiento que se ensancha en
vez de profundizarse es menos espectacular y más difícil de revertir, porque ya no depende de que unos
pocos emisores frágiles se recompongan. El VIX hizo lo que no había hecho en toda la ventana —cruzar
con observación oficial— y hoy mismo empezó a desarmarlo. En cripto pasó lo propio al revés: se rompió
el frente que era la única lectura limpia, porque la demanda estadounidense publicó un día de entradas
mientras el contado sigue vendiendo en todos los horizontes largos. Cinco frentes y ninguno
concluyente es un resultado, no una falta de datos.

Queda la lección operativa, que es la de ayer con el problema ya resuelto. El dato que decidió dos
gatillos estaba publicado desde la mañana y el sistema no lo tenía, porque el cron llegó con once
horas de retraso y corrió antes de que FRED publicara. Lo que cambió es que la sesión dejó de depender
de un sincronizado manual. Eso no mejora el análisis: es la condición para que sea sobre hoy.

---

*v4.0 · sesión del 08/12/2026, post-cierre · 3 de 6 búsquedas web · seis sellos al día, disparados
desde la sesión.*
