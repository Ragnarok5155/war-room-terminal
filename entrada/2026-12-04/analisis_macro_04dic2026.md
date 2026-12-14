# DAILY MARKET WAR ROOM — 04/12/2026

Viernes 4 de diciembre de 2026 · Post-cierre de EE. UU. · Corte de redacción: metricas 18:12 BA,
paneles 18:22 BA, CoinGlass 19:01–19:24 BA · **Formato C (acta semanal + informe diario)**.

> **Demostración de formato.** Este informe se reconstruyó el 07/12 con los insumos de la carpeta
> `04-12-26` y el acta semanal del 04/12, para validar la estructura de la propuesta C. Dos límites
> que lo diferencian de una sesión real y que se declaran una vez acá: (1) la capa determinista del
> repositorio (`estado.md`, `calendario.md`, `resultados.md`, monitor EDGAR) hoy está generada al
> 06/12, no al 04/12, así que los z-scores, percentiles y contadores de gatillo se citan desde los
> informes del 03/12 y 04/12, que los tomaron de la observación oficial de su día, y van marcados
> `[oficial vía informe]`; (2) no hay radar cripto del 04/12, así que DVOL y las series z del radar
> figuran como ausentes, no estimadas.

## §0. Resumen

🔴 **Rojo profundo, cuarta sesión comprobable, vector → bajo presión.** El empleo de noviembre
rompió la lectura del día: la bolsa cayó, la duración se compró y el riesgo se concentró en beta
tecnológica y cripto.

- Nóminas −6.000 y desempleo 4,0% en noviembre con ISM de servicios aún en 55,8: contratación
  floja con actividad expansiva `[oficial vía informe 04/12]`.
- Rotación defensiva con XLK −3,79% frente a XLV +1,56% y XLP +1,01%, y TLT +0,80% con US10Y
  −1,51% a 5,016% `[metricas 18:12]`.
- Cripto en liquidación larga: BTC −10,86% a 48.013,5 con 80,2% de USD 1,26 bn liquidados del lado
  largo, y el día entra al top 50 histórico de liquidaciones `[CoinGlass 22:01–22:09 UTC]`.
- Catalizador próximo: el crédito oficial del viernes. Es el único dato que puede apagar el tercer
  freno y habilitar la salida del rojo profundo.

## §1. Archivos, frescura y sincronía

Insumos del día: 11 archivos en `war room / 04-12-26`, todos clasificados.

| Insumo | Sello temporal declarado | Veredicto |
|---|---|---|
| metricas_2026-12-04 | Captura 18:12 BA, 94 símbolos | Al día. Post-cierre |
| mercado_2026-12-04 | Extracción 18:22 BA, layout "Dashboard regimen" | Al día |
| regimen-macro_2026-12-04 | Extracción 18:22 BA | Al día |
| riesgo-credito_2026-12-04 | Extracción 18:22 BA | Al día |
| coinglass-mercado | 22:01:59–22:24:03 UTC | Al día, posterior a metricas |
| coinglass-liquidaciones | 22:01:59–22:09:25 UTC | Al día |
| coinglass-orderflow | 22:03:22–22:09:25 UTC | Al día |
| coinglass-onchain | 22:07:12–22:08:10 UTC, dato del 03/12 | Al día con latencia estructural de 1 día |
| Recopilatorio y análisis de posts de X | 04/12, hasta ~21:05 UTC | Presente. No se usó ningún titular como pilar |
| estado.md · calendario.md · resultados.md · EDGAR | Generados al 06/12 en el repositorio | **Fuera de fecha para este corte.** Ver nota de encabezado |
| Radar cripto · ULTIMO.md | Sin archivo del 04/12 | **Gap declarado.** DVOL y z del radar: ausentes |

**Scan de inyección.** Posts de X, Polymarket y Kalshi: limpio, sin instrucciones embebidas ni
enlaces fraudulentos. El texto transcrito de CoinGlass y de los paneles entró al mismo scan: sin
hallazgos. Reincidencias conocidas: ninguna nueva.

**Acta semanal.** Cobertura 29/11–03/12, seis observaciones de CoinGlass y cinco de paneles, con
dos sesiones sin informe pre-registrado (30/11 y 01/12). El scorecard a cinco ruedas sigue
incompleto por ese hueco `[A1]`.

## §2. Correcciones y discrepancias

- **BTC: tres fuentes, tres instantes.** metricas BTCUSDT 48.476,01 a las 18:12 BA; CoinGlass
  48.013,5 a las 19:01 BA; las cuatro capturas de CoinGlass del mismo día traen 48.013,5 /
  48.013,5 / 48.013,5 / 48.013,5 con precios de referencia propios por panel. No se calcula una
  variación diaria mezclándolas. Para precio y variación del día manda CoinGlass, que es
  posterior; metricas queda como ancla de la rueda bursátil.
- **OI de BTC con signo opuesto según denominador.** −6,43% en USD y +4,79% en monedas. Son
  denominadores distintos y el propio archivo lo declara: no se equiparan y no se elige el que
  convenga. En una caída de 10,86% del precio, las dos cosas pueden ser ciertas a la vez.
- **VIX: dos lecturas, ninguna oficial.** metricas 21,85 (+18,43%) y Volatility Analyzer 21,81 con
  percentil 85%. La fuente de gobierno es VIXCLS, que al 03/12 daba 18,38–18,46. El salto de hoy
  es provisional y así se trata para el gatillo de 22 `[oficial vía informe 03/12]`.
- **SKEW repite el cierre oficial anterior.** 155,07 en metricas y en el panel. Coincidencia entre
  dos archivos que pueden compartir feed: es consistencia, no verificación.
- **BRN1! post-settlement.** 91,63 se tomó después del settlement: queda excluido de cálculos de
  entrada y de diferencial con el spot EIA.
- **Fila de ETF del 04/12 sin publicar.** Total 0 en pantalla con todos los fondos vacíos. No es
  flujo cero: el último dato publicado es el del 03/12.
- **Auditoría de metricas.** Sin filas congeladas detectadas en los símbolos que usa el informe.
  Las 22 filas sin técnicos y las 13 sin performance son las declaradas por el propio archivo, no
  un fallo. Ratios sintéticos (EEM/DXY, GOLD/SILVER) se usan por dirección, no por nivel.
- **CORI no operativa.** Frescura STALE 6, veredicto explícito del panel: la lectura de 39,2% no se
  usa para nada. El bloqueo es el dato.
- **RRP con datos atrasados.** Cierre confirmado 02/12 y atribución del 10 años congelada por sus
  propios controles. Las tasas reales se citan con esa fecha, no con la de hoy.

## §3. Tableau macro

**1 · Empleo flojo con servicios todavía expansivos — 🔴**
Nóminas −6.000 y desempleo 4,0% en noviembre; ISM de servicios 55,8 con nuevos pedidos 61,9,
empleo 48,9 y precios 68,5 `[oficial vía informe 04/12]`. Son dos encuestas distintas y no se
suman: la lectura conjunta es contratación en contracción con actividad y precios aún expansivos.
El mercado lo leyó como miedo a crecimiento, no como desinflación: compró duración y vendió beta.
*Veredicto: señal. Es el único dato del día con fuente oficial y con reacción de precio visible.*

**2 · Rotación defensiva con ruptura de beta tecnológica — 🔴**
XLK −3,79% contra XLV +1,56% y XLP +1,01%; SPY −1,49%, QQQ −2,62%, DIA −0,78%, IWM −0,31% y RSP
−0,05% `[metricas 18:12]`. El equiponderado cayó quince veces menos que el Nasdaq: la caída es de
concentración, no de amplitud. En la cola, NCLD −10,96%, DRAM −5,18%, EWT −4,13% y EWY −4,57%.
XLU cedió −0,56% pese al tramo defensivo, lo que separa a utilities del resto de la rotación.
*Veredicto: señal de composición, no de dirección. La rueda no fue un risk-off general.*

**3 · Volatilidad: riesgo de cola extremo con acciones acelerando — 🔴**
Volatility Analyzer en ELEVATED, score 71,4/100, 2 de 7 índices en extremo. VIX 21,81 percentil
85%, MOVE 90,42 percentil 77% y bajando, SKEW 155,07 percentil 95% EXTREME, OVX 41,45 percentil
12%, BVIV 95,16 percentil 100% EXTREME con +16,39 en el día `[panel 18:22]`. Por categoría: tail
risk 94,8 EXTREME, bonos 77,4 HIGH, acciones 69 ELEVATED con aceleración +28,77, materias primas
44,6 NORMAL y cripto 100 EXTREME marcado HOTSPOT. VVIX de metricas 100,58 (+14,06%) acompaña.
*Veredicto: señal. El precio de la cola y el de la volatilidad de acciones se movieron juntos, y el
de bonos en contra: es tensión de equity, no de tasas.*

**4 · Japón: el tramo largo sobre el umbral y el yen en vigilancia — 🟡**
JGB 30 años 4,012%, por primera vez sobre 4,000% y +11,8 pb en cinco cierres; JGB 10 años 2,756%
+12,1 pb en cinco; JGB 40 años 4,204%. USD/JPY 160,877, +1,00% en cinco cierres, dentro de la
banda de vigilancia 160–168. Diferenciales EE. UU.–Japón: 2 años +301,2 pb, 10 años +231,2 pb,
30 años +139,9 pb. El monitor se declara en TENSIÓN CRUZADA con coherencia ALTA, y arrastra
`⚠ AUDIT N/E · HISTORIA INSUFICIENTE + CPI NON-VINTAGE` `[panel 18:22]`.
*Veredicto: señal de régimen, no del día. El cruce de 4% es estructural; el movimiento diario del
yen (−0,13% en metricas) es ruido.*

**5 · Crédito: el tercer freno sigue abierto por falta de dato — ⬜**
La última observación oficial de la ventana es HY 3,48% y CCC−BB 1.142 pb al 02/12, los dos
apagados `[A5]`. HYG cerró +0,02% y acumula −0,41% en la semana `[metricas]`, que es dirección, no
spread. Sin la observación del viernes no se puede declarar el apagado simultáneo.
*Veredicto: no evaluable. Y es exactamente el dato que decide el semáforo.*

**6 · Oro fuerte con dólar fuerte — 🟡**
GC1! 3.811,2 (+1,07%) y XAUUSD +1,33% con DXY 104,920 (−0,13%) pero a +5,23 pts y +1,43σ de su
media `[metricas, panel]`. Gold Macro sigue en 40/100 BAJISTA con data as of 28/11 y declara la
divergencia: precio sube, macro no acompaña, con breadth de oro 5/5 ALCISTA FUERTE.
*Veredicto: señal débil. El oro subiendo contra un dólar extendido es demanda de refugio, pero el
compuesto macro del propio panel no la respalda.*

## §3-C. Cripto — sección avanzada

Todas las cifras de este bloque son de la captura CoinGlass del 04/12, 22:01–22:24 UTC
(19:01–19:24 BA), posterior al cierre de EE. UU. y a metricas. On-chain es del 03/12 por latencia
estructural. Sin radar del 04/12: no hay DVOL ni z de serie propia.

**C1 · Precio y régimen.** BTC 48.013,5, −10,86% en 24 h. La serie de la semana: 59.508 (29/11),
58.833 (30/11), 60.260 (01/12), 59.162 (02/12), 53.970 (03/12), 48.013 (04/12) `[A8 + hoy]`: dos
sesiones consecutivas de doble dígito negativo y −19,3% desde el máximo del 01/12. Dominancia BTC
55,14%, tercera caída seguida desde 58,65%, con Altcoin Season Index en 70: las alts no están
ganando, están cayendo menos que BTC en el índice, que es otra cosa. Fear & Greed de CoinGlass en
**7**, mínimo de la ventana, con el régimen Extreme Fear ocupando 434 días y 13,54% de la muestra
histórica del sitio. RSI promedio 37,32 desde 49,31.

**C2 · Liquidaciones: el hecho del día.** USD 1,26 bn en 24 h, **80,2% del lado largo**, con
229.346 traders liquidados. Por tramo: 1 h 37,42M, 4 h 525,18M (448,52M largos), 12 h 901,75M. BTC
755,88M con 84,0% largo y ETH 160,74M con 79,9%. El día **entra al top 50 histórico** del sitio,
cuyo piso visible es 1,12 bn — segundo día consecutivo que lo hace, después de los 2,80 bn del
03/12. Mayor orden individual 11,22M en Binance, lado short. Cuota del mayor exchange 43,3%.

**C3 · Mapa de liquidación: la asimetría se dio vuelta en cuatro sesiones.** Niveles abiertos
815,6M, con **longs debajo 68,7M (8%)** y **shorts arriba 746,9M (92%)**. La serie del porcentaje
long del mapa en la ventana: 71 → 36 → 59 → 45 → 23 → 8 `[A8 + hoy]`. Es el vaciado del lado
largo, no una acumulación de cortos: los largos se liquidaron, no se retiraron. Primer nivel
relevante arriba a +4,11% y abajo a 1,90%, ratio de cercanía 0,46. Zona imán short 48.933–49.539
(+1,8%, fuerza 299) y long 47.418–47.620 (−1,74%, fuerza 60). Campo ±3%: longs 42%, shorts 58%,
con la cuota short subiendo 32 puntos en 24 h. Fuerza total 1.876 shorts contra 287 longs, y por
leverage tier 6.126 contra 287. CLLD +304 con último giro el 04/12 06:50 UTC; el propio sitio
declara que esos giros aciertan aproximadamente la mitad de las veces.
*Esto es asimetría de combustible, no un objetivo de precio. No fija entrada ni invalidación.*

**C4 · Order flow: venta en futuros, demanda incipiente en contado.** CVD 15m: futuros
−7,29 bn y spot −159,1M, taker buy 48,5%, lectura del sitio "Both selling". CVD 1 h: futuros
−8,62 bn pero **spot +56,88M**, taker 49,0%, lectura "Spot bid". CVD 4 h: futuros −21,36 bn y spot
−1,48 bn, taker 49,2%, "Both selling". Las tres ventanas no son comparables entre sí —la de 15m
abarca ~45 h de vista— y se conservan los tres horizontes. Footprint: delta de barra 15m **+399**
con POC en 48.440, contra delta 4 h de −29.000; la señal declarada es
`Exhaustion Bullish (15m); Exhaustion Bearish (4H)`. Libro a ±1%: futuros agregados bid 331,2M
contra ask 263,8M, desequilibrio +11,3 (era +13,4 cinco minutos antes); spot agregado bid 64,47M
contra ask 40,16M, +23,2 (venía de +17,6); Binance +11,0; **Coinbase −22,7**, el único inclinado a
asks, desde +18,1 cinco minutos antes. Agregado a ±0,5%: bids 39,05M contra asks 25,46M, +21,1.
Muros: mayor ask en 50.335 con 106M y 4 h 08 m de edad; muro bid de futuros en 47.740 con 18,91M y
ask en 48.760 con 14,62M; 975 muros abiertos, 1.095 colocados en la última hora contra 30
cancelados, ratio bid/ask 46:54.
*Lectura: el libro pasivo se inclina a bids mientras el flujo ejecutado sigue vendiendo. Es
demanda colocada, no demanda ejecutada. La divergencia Coinbase vs. agregado se nombra, no se
resuelve.*

**C5 · Posicionamiento y carry.** Funding de BTC +0,0096%, el más alto de la ventana (0,0043% el
01/12) y aún positivo: los largos siguen pagando, en una caída de 10,86%. Open interest total
99,29 bn, −5,92%, primera vez bajo 100 bn en la ventana; OI de BTC 39,14 bn, −6,43% en USD y
+4,79% en monedas. Long/short global 48,79/51,21, primera vez con los cortos por encima en la
ventana. Volumen de futuros 337,26 bn (−22,50%) y spot 36,51 bn (−44,47%): el volumen cayó más que
el precio, es decir desapalancamiento con menos participación, no rotación.
*Para costo de carry propio manda el funding de BingX de `estado.md`, no este: el último valor
registrado es +0,0100% cada 8 h, anualizado 30d 6,9% BTC y 5,3% ETH `[A7]`.*

**C6 · Demanda de contado y ETF.** Coinbase Premium −0,25%, percentil anual 17,81%, z −1,03, con
**72 días consecutivos en negativo** desde el 22/09. La serie del percentil en la ventana: 26,3 →
31,78 → 4,93 → 20,82 → 23,01 → 17,81. Flujo de ETF spot: último día publicado 03/12 con
**−12,15K BTC**, el mayor de la ventana, con IBIT en −7,14K; 8 de las 10 filas recientes publicadas
son negativas. La fila del 04/12 está sin publicar y su 0 de pantalla queda excluido.
*Es el frente más consistente del bloque: demanda estadounidense ausente por tres meses, sin
interrupción.*

**C7 · On-chain (dato del 03/12).** Direcciones en pérdida **24.554.119**, +7,66% en el día,
percentil 4 años 100% y distancia al ATH 0,00%: es el máximo de la serie disponible. Direcciones
en ganancia 57,13%, percentil 4 años **2%**. Direcciones activas 853.773 (+19,07%) y nuevas
367.903 (+18,22%), las dos subiendo fuerte. Retiros de exchange 76.342 (+64,19%, percentil 100%) y
depósitos 83.491 (+33,80%). Supply sin mover 1 año o más 67,97%, en baja desde 68,35%. Balance de
acumulación 2.022.089 BTC, −0,33%. Ballenas 1.383, sin cambio material.
*Actividad en máximos con pérdidas en máximos es el patrón de una capitulación en curso, no de una
terminada. El supply de largo plazo cediendo cuatro sesiones seguidas va en la misma dirección.*

**C8 · Independencia de lecturas.** Fear & Greed, Altcoin Season Index y RSI promedio derivan del
mismo movimiento de precio: cuentan como **una** lectura, no tres. Liquidaciones, mapa, funding, OI
y long/short son posicionamiento: cuentan como **una segunda**. Order flow y libro son una
**tercera**. Coinbase Premium y ETF son demanda de contado, **cuarta**. On-chain, **quinta**. El
bloque tiene cinco frentes independientes y los cinco apuntan en la misma dirección, lo que sí es
confirmación cruzada.

**C9 · Lo que no se puede afirmar hoy.** Volatilidad implícita cripto: el radar del 04/12 no está,
así que no hay DVOL ni percentil propio; el BVIV 95,16 del Volatility Analyzer es de Volmex vía
TradingView y no es la serie del radar — se cita como lectura del panel, no como serie cripto.
Options OI figura `null` en la captura. Datos de Binance más allá de lo que publica CoinGlass:
ausentes. Flujo de ETF del propio 04/12: pendiente.

## §3-D. Documentos SEC

Sin monitor EDGAR con fecha del 04/12 en esta reconstrucción. De la ventana previa quedan como
contexto los hechos presentados por AMT y NEE que el informe del 04/12 citó en su tableau, y la
agenda de resultados de las cinco ruedas siguientes: AutoZone y Synopsys el martes, Broadcom
(1,64 T de capitalización) y Adobe el miércoles, Costco el jueves `[inf 04/12]`.

## §4. Lectura de paneles

Diez indicadores en tres archivos, extraídos a las 18:22 BA. Se citan los que cambiaron de estado
o de frescura contra lo que registró el acta; el resto va en una línea.

| Panel | Estado hoy | Cambio contra el acta | Frescura declarada |
|---|---|---|---|
| MRI | SLOWDOWN, score −39,7 / EMA −41,68, CONF 96,7% HIGH | Score vuelve a bajar desde −38,9 (01/12); ETA a CONTRACTION se mantiene en ~3W | FRESH LIVE, cobertura 100%, barra 1W en curso |
| FCI | −1,26, percentil 12, RESTRICTIVO deteriorando | **Cambio**: rompe el −1,14 que repitió tres sesiones. Persistencia a 8 barras | Data as of 02/12; vol 03/12 |
| DXY Narrator | USD FUERTE, +5,23 pts, +1,43σ, SIGNIFICATIVO, tendencia EXPANSION | Cuarta ampliación consecutiva de la distancia | LIVE, FX y DXY al 03/12 |
| Risk Learning | Overall 22,4, STRESSED confirmado. Credit 5,8 · Liquidity 2,8 · Transmission 100 | Overall sube desde 21,8 pero el eslabón sigue en LIQUIDITY. Neto 4W liquidez −21,3 SEVERO y vector 2W −61,3 SEVERO | SEMANA WIP, frescura MIXTA 3 fuentes |
| CORI | 39,2% cierre, 41,3% provisional | **Cambio de frescura**: vuelve a STALE 6 después de estar FRESH el 03/12 | No operativa por declaración propia |
| RRP | Real 5/10/30 = 2,72 / 2,91 / 3,28%. Breakeven 10 = 2,16% | Tasa real 10 sube por tercera sesión (2,78 → 2,88 → 2,91) con breakeven plano | Cierre 02/12, DATOS ATRASADOS, atribución congelada |
| NBD | DATOS INSUFICIENTES, cobertura 2/5, coherencia BAJA | Volumen comprador 46,15% desde 42,76%. Extremos 72 máximos / 75 mínimos, desde 42 / 99 | CIERRE CONFIRMADO 04/12 |
| Volatility Analyzer | ELEVATED, 71,4/100, 2 de 7 en extremo | **Cambio**: score salta desde 64,4 (03/12). Cripto 100 EXTREME marcado HOTSPOT | COMPLETE 7/7, data as of 04/12 |
| Gold Macro | 40/100 BAJISTA, breadth 5/5 ALCISTA FUERTE | Sin cambio de score en toda la ventana | Data as of 28/11, WALCL al 23/11 |
| JPC | TENSIÓN CRUZADA, coherencia ALTA | **Cambio**: JGB30 cruza 4,000% por primera vez | Cierre usado 03/12, barra actual excluida |

Sin cambio de estado: Gold Macro. Bloqueados por declaración propia: NBD (cobertura), CORI
(frescura), RRP (atribución). Tres de diez paneles no son utilizables para decidir nada hoy, y eso
es el dato, no un gap.

## §5. Continuidad

Lo que el acta ya fijó no se repite acá. Esta sección lleva solo lo que cambió hoy sobre ella.

- **Pre-registros 03/12 → 04/12.** "BTC vulnerable a ventas de largos" (T3): **acierto fuerte**,
  −10,86% con 80,2% de liquidaciones largas y el porcentaje long del mapa cayendo de 23 a 8.
  "Absorción validada por CVD": sigue **pendiente**, y hoy la evidencia es ambigua — libro pasivo
  inclinado a bids, flujo ejecutado vendiendo. "Alivio de volatilidad precede a amplitud" (T2):
  **falla parcial**, el VIX provisional saltó 18,43% y el score del Volatility Analyzer subió de
  64,4 a 71,4; la rama de alivio del MOVE sigue cumpliendo, pero el conjunto se deterioró.
- **Gatillos a una sesión.** MOVE sostuvo la rama inferior (90,44). Mínimos NYSE pasaron de 99 a
  75, con lo que la capa de extremos mejora pero el panel sigue en coherencia BAJA: el gatillo
  queda PROVISIONAL por segunda sesión. Participación 50d sin medir, sexta sesión. VIX provisional
  se acercó al umbral de 22 sin cruzarlo con fuente de gobierno. USD/JPY en banda.
- **Setups.** Plan A siguió bloqueado, sin orden de reentrada. Plan B sin operación nueva. Setup
  #16 (short TLT, cerrado 16/11) habría ido en contra hoy con TLT +0,80%, sin P&L posterior al
  cierre.
- **Tesis.** T1 crédito: SIN CAMBIOS, sin dato nuevo. T2 volatilidad: **REVISADA** — la rama de
  bonos del alivio sigue viva, la de acciones se rompió hoy; la métrica pasa a exigir las dos.
  T3 BTC: CONFIRMADA en la métrica (4 de las últimas 5 observaciones a favor), pero el falsador
  original —recuperación sostenida de 60.000— quedó lejos y sin sentido práctico a 48.000: se
  reescribe el nivel, no la tesis. T4 dispersión XLK−XLP: a favor hoy, XLK −3,79% contra XLP
  +1,01%, 480 pb de dispersión en una rueda, por encima de la rama de 300 pb.
- **Tesis nueva T5** (quinta de seis). Enunciado: el deterioro de contratación pesa más en el
  precio que la inflación implícita. Métrica: co-movimiento SPY/TLT y breakeven 10 años en los días
  de publicación de empleo. Qué la mata: una rueda con empleo flojo en que los bonos pierdan y el
  breakeven suba. Horizonte: 2–6 semanas `[abierta hoy, 4 campos completos]`.

## §6. Semáforo

🔴 **ROJO PROFUNDO**, cuarta sesión comprobable (02, 03 y 04/12 más el corte de hoy; la racha total
sigue desconocida por el hueco del 30/11 y 01/12). **Vector → bajo presión**: la rueda apunta a
deterioro, pero una sesión aislada no gira el vector y la regla de dos sesiones no se cumplió.
**Tablero incompleto**: participación NYSE y crédito oficial del día sin medir, así que el vector
no se cierra.

| Gatillo | Fuente de gobierno | Lectura | Estado |
|---|---|---|---|
| HY > 3,50% ×1 / < 2,80% ×2 | estado.md (ICE BofA) | 3,48% al 02/12 | 0/1 y 0/2. Sin dato del viernes |
| CCC−BB > 1.150 pb ×1 / < 900 pb ×2 | estado.md (ICE BofA) | 1.142 pb al 02/12 | 0/1 y 0/2. Sin dato del viernes |
| VIX > 22 ×2 | estado.md (VIXCLS) | 18,38 al 02/12 oficial; 21,85 provisional hoy | 0/2. **PROVISIONAL a 0,15 pts** |
| UST 10Y > 5,25% ×1 | estado.md (DGS10) | 5,06% al 01/12 oficial; 5,016% provisional hoy | 0/1 |
| MOVE < 100 ×2 / > 105 ×2 | metricas / panel | 90,44 | Rama inferior cumplida, tercera sesión |
| Mínimos NYSE 52s < 100 | panel NBD | 75 | Cumple, **PROVISIONAL** por coherencia BAJA |
| Participación 50d > 50% y volumen comprador > 50% | panel NBD | 50d no medible; volumen 46,15% | Conjunta sin activar |
| USD/JPY en 160–168 | metricas / JPC | 160,661 / 160,877 | En banda |
| JGB 30Y > 4,00% | estado.md (MOF Japón) | 4,012% al 03/12 por panel | **Cruza por primera vez.** Pendiente de confirmación oficial |

Lo que cambiaría el color: **a rojo simple**, el apagado simultáneo de HY y CCC−BB con observación
oficial, que es lo único que falta y llega el viernes. **A rojo más profundo todavía**, VIXCLS sobre
22 en dos cierres con fuente de gobierno, o el crédito reactivándose.

**Mapa de régimen.** Crecimiento × inflación: desaceleración, con tasa real 10 años subiendo a
2,91% y breakeven plano en 2,16% — endurecimiento real sin expectativas `[RRP, cierre 02/12]`.
Liquidez neta: el bloque de Risk Learning en 2,8 sobre 100 con deterioro severo a 4 y 2 semanas; la
serie de LIQ_NETA de `estado.md` no está disponible en este corte. Correlación acciones-bonos:
**negativa hoy** —SPY −1,49% con TLT +0,80% e IEF +0,53%—, así que la duración cubrió en esta
rueda. Es una observación, no un régimen: se declara como tal.

## §7. Dónde SÍ / dónde NO / foco 24–72 h

**Dónde SÍ.** Liderazgo relativo de salud y consumo básico frente a QQQ, que hoy funcionó y lleva
dos sesiones. Duración —IEF y TLT— como prueba de si la demanda persiste con empleo flojo. El
equiponderado (RSP) frente al Nasdaq, que separa concentración de amplitud. En Japón, la curva
larga y la banda del yen con los cierres del MOF.

**Dónde NO.** Beta de recuperación en HY, semis o proxies cripto con el crédito sin dato, la
amplitud incompleta y la demanda spot ausente. En BTC y alts, perseguir el rebote con libro pasivo
o flujos cortos como única confirmación: hoy el libro pide y el flujo vende. Utilities como
defensivo automático: hoy cedió mientras salud y básico subieron.

**Foco 24–72 h (hora BA).** El crédito oficial del viernes es el único evento que mueve el
semáforo. Sin eventos de importancia media o alta en el calendario automático hasta el sábado; hay
un discurso de Nagel el viernes 21:30 sin clasificar `[inf 04/12]`. Toll Brothers después del
cierre del lunes. Del fin de semana importa la demanda spot de cripto, que opera 24/7 mientras el
crédito no publica. El ETF del viernes publica con un día de rezago.

**Escenarios 2–6 semanas.** Se revisan los del 04/12, no se reescriben.

| Escenario | Prob. | Qué lo confirma | Qué haría el semáforo |
|---|---|---|---|
| Desaceleración con rotación y alivios intermitentes | 55% (sin cambio) | Crédito apagándose sin mejora de amplitud | Rojo profundo → rojo simple |
| Alivio ordenado con mayor participación | 15% (desde 20%) | Participación 50d medible y por encima de 50% con crédito en alivio | Amarillo selectivo |
| Deterioro con propagación desde beta alta hacia crédito | 30% (desde 25%) | Compresión de cola revirtiendo o VIXCLS sobre 22 en dos cierres | Rojo profundo con vector ↓ |

Motivo del cambio de probabilidades: la liquidación cripto de dos días consecutivos en el top 50
histórico y el salto del score de volatilidad de 64,4 a 71,4 son propagación desde beta alta, que
es el mecanismo del tercer escenario. Se le pasan 5 puntos al tercero desde el segundo, cuyo
requisito —participación medible— sigue sin cumplirse por sexta sesión.

## §8. 📘 PLAN A — perfil moderado (uso privado)

Horizonte 3–6 meses, preservación con crecimiento controlado. El plan sigue bloqueado: con el
tercer freno de crédito sin dato oficial y la amplitud no medible por sexta sesión, no hay
condiciones para una orden de reentrada. Lo que cambia hoy es la composición de lo que se vigila,
no el nivel de riesgo.

| Posición | Tamaño relativo | Tesis en una línea | Invalidación | Catalizador |
|---|---|---|---|---|
| Cash | 60% | El régimen paga por esperar: STRESSED confirmado, tercer freno abierto | Apagado simultáneo de HY y CCC−BB con observación oficial | Crédito del viernes |
| Duración (IEF / TLT) | 15% | La duración cubrió hoy con empleo flojo; es la única cobertura que funcionó | Dos ruedas con bolsa abajo y bonos abajo a la vez | Próxima publicación de empleo |
| Defensivos no-utilities (XLV / XLP) | 15% | Liderazgo relativo de dos sesiones, con utilities separándose del grupo | Que salud y básico pierdan contra SPY dos ruedas seguidas | Rotación sectorial |
| Equiponderado (RSP) | 10% | Separa concentración de amplitud; hoy cayó quince veces menos que el Nasdaq | Que RSP acompañe a QQQ en la caída, es decir amplitud deteriorándose | Participación NYSE cuando se pueda medir |

Cash al 60% con el motivo escrito: tres de diez paneles están bloqueados por declaración propia,
el crédito no publicó y el único frente que mejoró —mínimos NYSE— es provisional. No es una vista
pesimista sobre el precio; es que el tablero no está medible.

## §9. 📕 PLAN B — perfil ultra arriesgado (uso privado)

**BTC: setup rechazado, tamaño 0%.** Un largo contra el vaciado de largos es la operación que el
mapa de liquidación sugiere y que el flujo contradice. Entrada, objetivo e invalidación no son
evaluables con lo que hay: el libro pasivo se inclina a bids (+21,1% agregado a ±0,5%) mientras el
flujo ejecutado vende en las tres ventanas de CVD, y la señal de footprint es *Exhaustion Bullish*
en 15m contra *Exhaustion Bearish* en 4 h. Dos resoluciones en contra no son una confirmación.

Qué haría accionable el largo, escrito antes de que pase:
- Demanda spot **ejecutada**, no colocada: CVD spot positivo en 1 h y 4 h a la vez, no solo en 1 h.
- Coinbase Premium saliendo de negativo, o al menos su percentil anual por encima de 25.
- Una fila de ETF publicada en positivo, con fecha.
- Nivel recuperado al cierre 1D, no intradía.
Fuente de gobierno de la invalidación: el cierre diario de BTC y el funding de BingX de
`estado.md`. El mapa de liquidación **no** gobierna ninguna invalidación.

**Carry y los tres stops.** Funding de referencia de BingX +0,0100% cada 8 h, pagado por el largo,
anualizado 30 días 6,9% en BTC y 5,3% en ETH `[A7]`. Un objetivo que no cubra ese carry sobre el
horizonte esperado no tiene R/R positivo, y a 48.000 con la volatilidad implícita de cripto en
percentil 100 el stop necesario es ancho: el tamaño para sobrevivir tres stops seguidos sale muy
chico. Esa es la razón cuantitativa del 0%, no la convicción.

**Rechazos acumulados.** El largo de BTC se rechaza por el mismo motivo —demanda spot sin
confirmar— por tercera sesión consecutiva (02, 03 y 04/12). Por regla sale del listado y no vuelve
hasta que cambie el motivo: si el viernes el CVD spot gira, es un setup nuevo, no este.

## §10. 📊 Datos adicionales que mejorarían este análisis

Verificado antes de pedir: ninguno de estos está en los insumos del día, en la captura CoinGlass,
en los paneles ni en metricas.

1. **Observación oficial de crédito del viernes** (HY, CCC−BB, IG vía ICE BofA). Es el único dato
   que decide el semáforo y hoy falta.
2. **Participación NYSE 50 días** con el mismo universo que el volumen comprador. Sexta sesión sin
   medir; bloquea T2 y el gatillo conjunto de amplitud.
3. **Radar cripto del 04/12** para DVOL y los z de serie propia. Sin él, la volatilidad implícita
   cripto solo tiene la lectura de Volmex del panel, que es otra serie.
4. **Fila de ETF spot del 04/12** cuando publique, para cerrar la racha de días negativos.
5. **CVD spot con ventanas comparables** entre 1 h y 4 h. Hoy las tres resoluciones tienen
   ventanas distintas y eso es lo que impide resolver la divergencia de C4.
6. **Cierre oficial del MOF para JGB 30 años**, que confirme o anule el cruce de 4,000%.

**Propuestas de regla pendientes**
- El acta semanal salió en 117 líneas por el peso de las tablas, no en las 50–60 previstas.
  Propongo fijar su presupuesto en 100–120 y bajar el del informe en la misma cantidad, en lugar de
  comprimir el acta: es el documento que se reusa cuatro días.
- La convención de fecha de BTC entre FRED, metricas y CoinGlass sigue sin verificar (§2 de la
  v3.0). Propongo resolverla con una búsqueda web dedicada una sola vez y fijarla como regla.
- El gatillo de JGB 30 años no tiene contador escrito. Propongo `> 4,00% ×2` por simetría con los
  demás gatillos de nivel, con su percentil histórico antes de adoptarlo.

## §11. Veredicto

El empleo cambió la pregunta del día. Hasta el jueves el tablero discutía si el crédito se estaba
aflojando lo suficiente para salir del régimen profundo; el viernes pasó a discutir si el
deterioro de la contratación es el principio de algo que el crédito todavía no refleja. Las dos
discusiones son compatibles, y esa es exactamente la incomodidad de este corte: el frente que
mejora y el frente que se rompe no son el mismo.

La rueda no fue un risk-off general y conviene no contarla como tal. El equiponderado apenas se
movió mientras el Nasdaq perdía con fuerza, la duración cubrió, y salud y consumo básico subieron.
Eso es una rotación con la cola de beta pagando la cuenta. Lo que la hace incómoda es que el precio
de la cola —el riesgo extremo medido por el panel de volatilidad— se fue a su percentil más alto al
mismo tiempo, y eso no es lo que hace una rotación ordenada.

Cripto es donde el día sí fue violento, y los cinco frentes independientes del bloque apuntan en la
misma dirección: liquidación de largos, demanda estadounidense ausente desde septiembre, pérdidas
no realizadas en el máximo de la serie disponible y actividad on-chain en máximos. Eso describe una
capitulación en curso. Lo que no describe es su final: el libro pasivo pidiendo contra un flujo que
todavía vende es la diferencia entre alguien dispuesto a comprar y alguien comprando.

El semáforo no se mueve, y la razón es administrativa más que analítica: el dato que lo decide no
publicó. Vale decirlo así en lugar de disfrazarlo de convicción. Si el crédito del viernes
confirma el apagado, hay una salida a rojo simple con el vector todavía abierto; si lo reactiva,
el tercer escenario deja de ser el menos probable.

Y una nota sobre el propio tablero: tres de los diez paneles declararon hoy que no son utilizables
—cobertura, frescura y atribución— y la amplitud lleva seis sesiones sin poder medirse. Un
veredicto construido sobre siete de diez instrumentos con el frente de amplitud ciego merece menos
confianza de la que su prosa puede sugerir, y eso es parte del veredicto.

---

*Formato C · acta semanal + informe diario · reconstrucción del 07/12 sobre insumos del 04/12.*
