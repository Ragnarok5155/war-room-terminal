# DAILY MARKET WAR ROOM — 07/12/2026

Lunes 7 de diciembre de 2026 · Post-cierre de EE. UU. · Corte de redacción: metricas 18:07 BA,
paneles 18:22 BA, CoinGlass 18:36–18:48 BA, radar 19:26 BA · **v4.0, primera corrida real**.

> **Nota de procedencia.** Los cuatro recolectores se dispararon desde esta sesión por la API REST de
> GitHub y la capa se leyó **directo del repositorio**, no por el conocimiento del proyecto. Los seis
> sellos quedaron al día antes de escribir.

## §0. Resumen

🔴 **Rojo profundo, quinta sesión comprobable. Vector ↓ con tablero incompleto.** El crédito no se
apagó: se amplió en todos sus tramos, y el gatillo que decidía el color disparó en contra.

- **HY OAS 3,55% al 04/12, +7 pb, z +1,2, percentil 97.** `HY_rojo` pasa a **1 de 1, dispara SÍ**.
  Con él se abrieron IG +1 pb, BB +6, B +7 y CCC +8: **CCC−BB a 1.148 pb, a 2 pb de su umbral**
  `[estado.md, obs 04/12]`.
- **VIXCLS 21,67 al 04/12, +3,21 pts, z +1,7, percentil 85**, a 0,33 pts del umbral de 22, con VXN
  en 30,33 (z +1,8) y VVIX en 101,44 (z +2,0) `[estado.md]`.
- **La caída dejó de ser de concentración**: RSP −0,91% contra SPY −0,96%, los mínimos NYSE de 52
  semanas de 75 a 160 y el volumen comprador en 31,49% `[metricas, panel NBD]`.
- Catalizador: **la Fed sube 25 pb el miércoles 16:00 BA** al rango 4,00–4,25%, con el OIS al 100%,
  y el CPI el jueves 10:30 `[calendario, web verificada]`.

## §1. Archivos, frescura y sincronía

Insumos del día: **16 archivos** en `war room / 07-12-26`, todos clasificados.

| Insumo | Sello temporal declarado | Veredicto |
|---|---|---|
| metricas_2026-12-07 | Captura 18:07 BA, 94 símbolos, cierre de EE. UU. | Al día. Post-cierre |
| mercado · regimen-macro · riesgo-credito | Extracción 18:22 BA, layout "Dashboard regimen" | Al día |
| coinglass-mercado | 21:35:59–21:38:22 UTC | Al día, posterior a metricas. 3 anomalías |
| coinglass-orderflow | 21:38:40–21:43:10 UTC | Al día. 5 anomalías, libro spot agregado en HTTP 503 |
| coinglass-liquidaciones | 21:43:51–21:45:12 UTC | Al día. 4 anomalías, sesión del sitio cerrada |
| coinglass-onchain | 21:45:33–21:48:01 UTC, dato del 06/12 | Al día con latencia estructural de 1 día |
| Recopilatorio y análisis de X | 07/12, hasta ~21:00 UTC | Presentes. Un titular se usó como pilar y se verificó |
| Cuatro CoinGlass del **06/12** | Fecha 06/12 | **No son insumo del día.** Fin de semana, se declaran y no se citan |
| Analisis_BTC_TradingView_2026-12-06 | Velas cerradas al 06/12 | **Insumo no clasificado** (Regla 4). Anexo temático, nunca fuente de precio. `instrucciones_war_room_v4.0` es documentación, no insumo |

**Los seis sellos, verificados contra el repositorio tras disparar sus workflows.**

| # | Sello | Valor leído | Veredicto |
|---|---|---|---|
| 1 | Radar cripto · ULTIMO.md | Tomado el **07/12 a las 19:26 BA** | AL DÍA. Disparado en esta sesión; venía del 06/12 18:49 BA |
| 2 | Captura 18:00 · CAPTURA_18_ULTIMA.md | Hora real **07/12 19:25:44 BA** | AL DÍA. Disparada en esta sesión |
| 3 | Árbitro FRED · README | "Ultima verificacion" **07/12 22:25:37Z** | AL DÍA. Venía del 05/12 02:04Z, **VENCIDO POR CORRIDA**: el historial del repo confirmó que no hubo corrida el 07/12 |
| 4 | Capa de estado · estado.md | "Generado" **07/12 22:26:11Z** | AL DÍA, 34 s después del README: la capa corrió detrás del árbitro, que es lo normal |
| 5 | Calendario y resultados | "Generado" **07/12 22:26:39Z** y **22:27:04Z** | AL DÍA. **CAL_BLS salió del ERROR**: "todas las fuentes respondieron" |
| 6 | Monitor SEC EDGAR | Consultado **07/12 22:25:38Z**, vigencia hasta 08/12 16:25:38Z | AL DÍA, integridad **COMPLETA**, origen manual, retraso 0 min |

**Qué habría pasado sin ese disparo, y es la lección del día.** El árbitro llevaba casi tres días sin
correr mientras FRED publicaba a las 9:15 CST la observación de crédito que decide el semáforo. El
primer corte la trajo por verificación web, con el límite que la regla de frescura impone a un sello
vencido; disparados los workflows, el gatillo queda decidido por su fuente de gobierno.

**Scan de inyección.** Posts de X, texto de CoinGlass, paneles y titulares del radar: limpio, sin
instrucciones embebidas ni enlaces fraudulentos. Ningún titular se usó como fuente de precio.

**Acta.** Cobertura 29/11–04/12, con dos sesiones sin informe pre-registrado; 05 y 06 fin de semana
`[A1]`.

## §2. Verificación y correcciones

**Búsquedas web: 4 de 6**, hechas antes de que la capa estuviera al día. Las de gatillo quedaron
**confirmadas por la fuente de gobierno** y se conservan como contraste independiente.

| Dato | Archivo (primer corte) | Verificado / oficial | Veredicto |
|---|---|---|---|
| HY OAS | 3,48% al 03/12 | Web: 3,55% al 04/12 · **capa: 3,55%, +7 pb, z +1,2, pct 97** | Coinciden. Gana la capa por ser la fuente de gobierno |
| CCC−BB | 1.146 pb al 03/12 | Sin cierre publicado externamente · **capa: 1.148 pb, +2 pb al 04/12** | Resuelto por la capa. A **2 pb** del umbral, no a 4 |
| Tasa de la Fed del 09/12 | "Consenso 4,25% / anterior 4,00%", ambiguo | Alza de 25 pb al rango **4,00–4,25%**; OIS 25,2 pb, 100% | Resuelve la ambigüedad: era el techo del rango |
| WTI | 81,876 `[metricas]`, CL1! 81,29 | **Settle 81,59, −1,88%**; Brent 90,50 | Gana el verificado. metricas no es el settle |

- **Los tres paneles de crédito tenían razón y la capa vencida no.** MRI (OAS 3,55%), Risk Learning
  (HY Spread 3,55) y CORI (High Yield OAS 3,55%) traían el dato del 04/12 antes que `estado.md`. Que
  los tres coincidan sigue siendo **consistencia** —comparten feed—, pero FRED los confirmó. Primera
  vez en la ventana que los paneles adelantan a la capa determinista.
- **VIXCLS se movió mucho más de lo que el primer corte podía ver.** La observación oficial pasó de
  18,46 al 03/12 a **21,67 al 04/12**: el gatillo de 22 está a 0,33 pts, no a 3,54. metricas 23,34 y
  Volatility Analyzer 23,38 son **provisionales de hoy** y cruzan el umbral; el DXY Narrator cita
  21,66 fechado al 04/12, que es la misma serie oficial leída por un cuarto panel. Cuentan como una.
- **JGB 30 años: el panel se descarta por autocontradicción.** `estado.md` da 4,04% al 03/12 por el
  MOF; el JPC de hoy da 3,982% para el **mismo cierre del 04/12** que el 04/12 reportó como 4,012%.
  metricas acompaña al panel con 3,977%. Queda el gobierno: cruzó el 03/12, provisionales debajo.
- **SKEW de metricas trae un día de rezago**: imprime 152,23 y `estado.md` fecha ese mismo valor al
  04/12. Defecto nuevo; no se usa como dato del día de su captura.
- **Risk Learning se autodeclara bloqueado** ("STALE · 1 FUENTE"), con la acción escrita de no usar el
  régimen como señal; **CORI dejó de estar bloqueada** (LIVE, 8/8, cobertura 14/14). El bloqueo es el
  dato en los dos casos.
- Defectos y rarezas sin cambio, en una línea: oro con signo opuesto entre GC1! y XAUUSD (futuro
  contra spot, dirección con cautela); fila de ETF del 07/12 sin publicar y no es flujo cero; ceros
  finales de CoinGlass corregidos y verificados contra sus totales; libro spot agregado en HTTP 503;
  22 símbolos sin técnicos y 13 sin performance declarados por metricas; BRN1! post-settlement.

## §3. Tableau macro

**1 · El crédito se amplió en todos sus tramos — 🔴**
HY OAS **3,55% al 04/12**, +7 pb, z +1,2, percentil 97: cruza el umbral y `HY_rojo` queda en 1 de 1.
No fue un tramo suelto: IG 0,94% +1 pb (pct 97), BB 2,10% +6 pb (z +1,2), B 3,88% +7 pb, CCC 13,58%
+8 pb, y **CCC−BB en 1.148 pb, a 2 pb de disparar** `[estado.md, obs 04/12]`. Lo acompañan canales que
no comparten feed: HYG −0,26% con RSI 14 en 35,08 y "strong sell", el bloque CREDIT HEALTH de Risk
Learning en 8,5 sobre 100 —posición 9% de su rango de 452 semanas— y, en la lista de X, bonos de
Oracle +30 pb, seis bonos basura en caída, CDS ensanchando y el colapso de United Fidelity Bank
`[@zerohedge, @themarketear, @DeItaone]`: sentimiento e hipótesis, no precio, y así se usan.
*Veredicto: señal, la más importante del día. El informe del 04/12 esperaba este dato para salir a
rojo simple; salió y fue en contra. El Anexo B advierte 4 racimos independientes para este gatillo:
n insuficiente, así que confirma el régimen y no se lee como anticipo de dirección.*

**2 · La Fed sube 25 pb el miércoles con el empleo contrayéndose — 🔴**
Rango a **4,00–4,25%**; OIS con 25,2 pb puestos en precio y una encuesta del 02/12 a 93 economistas
unánime `[web verificada]`. Enfrente, nóminas de noviembre **−6.000** con desempleo 4,0% y privadas
+6.000 contra un consenso de 86.000 `[calendario]`. El resto del tablero cuelga de ahí: tasa real a 10
años 2,95% en **percentil 100** contra breakeven 2,11% en **percentil 0**, DGS10 cediendo 7 pb con z
−1,6, curva 10Y−3M con z −1,6, FCI en −1,26 percentil 12 y DXY a +1,49σ `[estado.md, paneles]`.
*Veredicto: señal de régimen, no del día. Política endureciéndose contra expectativas de inflación en
el piso anual y contratación en contracción. Las dos lecturas son ciertas a la vez.*

**3 · La caída dejó de ser de concentración — 🔴**
El 04/12 el equiponderado cayó quince veces menos que el Nasdaq; hoy cayó casi igual: **RSP −0,91%
contra SPY −0,96%**, con QQQ −1,58%, IWM −1,58% e IWC −2,37% `[metricas]`. La amplitud interna va en la
misma dirección: mínimos de 52 semanas de 75 a **160** contra 49 máximos y volumen comprador de 46,15%
a **31,49%**, con el panel reclasificando a "MÍNIMOS DOMINAN · ↓ DETERIORO · CAMBIO MATERIAL" `[NBD,
cierre confirmado 07/12]`. Un único sector al alza, XLC +1,75%, contra XLK −2,22% y XLY −2,19%; XLV y
XLP ya no suben, caen menos. Volumen flojo: SPY 0,47× y QQQ 0,52× su promedio de diez ruedas.
*Veredicto: señal, y cambio de carácter contra la sesión anterior. La dispersión XLK−XLP se comprimió
a 201 pb desde 480, así que T4 vuelve a quedar entre sus ramas.*

**4 · Volatilidad: la oficial ya está donde la provisional avisaba — 🔴**
VIXCLS **21,67 al 04/12**, +3,21 pts, z +1,7, pct 85; VXNCLS 30,33, z +1,8, pct 90; VVIX 101,44, z
+2,0 `[estado.md]`. Las tres con |z| ≥ 1,5: señal por el criterio del protocolo. Hoy el Volatility
Analyzer marca ELEVATED con score **72,7/100** pero extremos **1 de 7** desde 2 de 7: VIX 23,38, MOVE
**94,25** pct 80% subiendo por tercera sesión, OVX 40,92 pct 12%, BVIV 82,6 (−11,73). Por categoría,
ACCIONES 77,6 con **aceleración +4,7** y BONOS 80,2 acelerando, COLA 86,1 **saliendo de EXTREME**.
*Veredicto: señal de composición. El seguro catastrófico se enfría mientras el riesgo direccional se
calienta: la tensión se está mudando de la cola al cuerpo.*

**5 · El crudo cayó con tres petroleros alcanzados en Ormuz — 🟡**
WTI settle **81,59, −1,88%**; Brent 90,50, −1,23% `[web verificada]`. Enfrente, Irán declaró tres
petroleros alcanzados por minas en una hora y UKMTO un proyectil sobre un buque `[X: @zerohedge,
@FirstSquawk, @Osint613]`. El mercado pagó menos igual por dos razones que las fuentes nombran:
expectativa de superávit de oferta este trimestre y la declaración del canciller Araghchi de estar
listo para pasos del IAEA si se reanudan las conversaciones nucleares. **OVX en percentil 12 del año**.
*Veredicto: señal, y la más incómoda. Un shock de oferta que el mercado de opciones no quiere cubrir no
es un shock de oferta todavía. El spread Brent−WTI spot ya traía z −1,5 al 01/12.*

## §3-C. Cripto — sección avanzada

Captura CoinGlass 21:35–21:48 UTC (18:36–18:48 BA) · radar tomado el **07/12 19:26 BA** · dato
on-chain del **06/12**. **El bloque se escribe por la condición (a)**: tres series del radar con
|z| ≥ 1,5 y muestra OK — `OI_BTC_OKX` z +2,9, `DVOL_BTC` z −3,0 con n = 252 y `DVOL_ETH` z −1,7. Las
otras tres condiciones no disparan y se nombran en C9.

**C1 · Precio y régimen.** BTC **47.599, +1,90% en 24 h** (21:36 UTC). La serie de la ventana está en
el acta `[A8]`; el fin de semana agrega que la semana 30/11–06/12 cerró en **46.428,74** con mínimo en
**40.832,87**, −22,64%, y el domingo rebotó +7,78% con volumen muy inferior al del sábado `[anexo BTC
06/12]`. En FRED, **CBBTCUSD 45.904,19 al 06/12, +6,60%, z +2,9, percentil 1 del año**: el rebote es
estadísticamente grande y el nivel sigue en el piso anual. Dos fuentes por índice y no se mezclan:
**Fear & Greed de CoinGlass en 7** y **de CoinMarketCap en 3** (pct 6 de 63 días); dominancia 55,36%
contra 54,46% (pct 3); Altcoin Season 58 "Neutral" contra 64 en pct 97, con Obs del 06/12. RSI 46,11
y 44,45.

**C2 · Liquidaciones.** **546,15 M en 24 h**, 54,7% long (298,78 M contra 247,37 M), 121.168 traders.
Por tramo: 1 h 5,11 M · 4 h 35,85 M · 12 h 296,55 M. **La purga se está apagando**: la última hora
aportó 0,94% del total de 24 h contra 4,17% uniforme, y la ventana de 4 h se dio vuelta —**shorts 19,54
M contra longs 16,32 M**—. BTC absorbió 300,40 M con el reparto invertido, **short 55,9%**. Mayor orden
6,48 M en Gate, lado long, a 45.681; cuota del mayor exchange, Binance 35,5%. **El día NO entra al top
50**, cuyo piso es 1,14 bn; el evento del 03/12 sí figura con **3,67 bn, 5.º de la historia registrada**
—y corrige el 2,80 bn del acta, que medía otro ámbito.

**C3 · Mapa y niveles de liquidación.** Total abierto **713,6 M**: longs abajo 383,5 M (**54%**),
shorts arriba 330,1 M (46%). La serie del porcentaje long está en el acta y hoy suma **54** `[A8 +
hoy]`: la asimetría volvió al medio tras el 8 del 04/12. El riesgo está más cerca que el premio —
primer nivel contra el largo a **−1,04%**, primero a favor a **+2,05%**, ratio 0,51—. Imán short
48.271–48.882 a +2,30% fuerza 392; long 46.617–46.904 a −1,60% fuerza 275, y la long de mayor fuerza
(462) a −4,29%. Campo ±3%: **longs 58% (637) contra shorts 42% (458)**, cuota short −2 pts en 24 h.
Fuerza total hasta ±10%: shorts 736 contra longs 2.407; por leverage tier, 736 contra 3.734. CLLD +882,
último giro alcista el 05/12 03:17 UTC, con el sitio declarando que aciertan la mitad de las veces.
*Esto es asimetría de combustible, no un objetivo de precio. No fija entrada ni invalidación.*

**C4 · Order flow: los perpetuos compran el día y el contado vende el mes.** CVD 15m (~45 h): futuros
**+1,18 bn**, spot −43,12 M, taker 50,6%, "Perp-driven". CVD 1 h (~7,5 días): futuros **−9,48 bn**,
spot −256,5 M, "Both selling". CVD 4 h (~30 días): futuros **−20,48 bn**, spot −1,51 bn, "Both
selling". **Las tres ventanas no son comparables entre sí** y se conservan las tres. El quiebre es
geográfico: Coinbase spot aporta **+151,0 M en 15m** pero **−282,8 M en 1 h y −1,46 bn en 4 h**, el
mayor delta negativo del lado spot. Footprint: barra de 15m en formación con delta −65,5 y POC 47.600
contra delta de la vista 4 h de **+7,4 K**; señales declaradas `Absorption · Bullish — selling absorbed
at the low · 4h ago` y, en 4 h, `Exhaustion · Bearish · 11d`. Libro: futuros agregados ±1% **+0,7%**
(desde +3,9% cinco minutos antes), Binance Perp **+6,6%** (desde +3,7%), **Coinbase Spot −12,2%**
(desde −9,2%) —el único inclinado a asks— y agregado ±0,5% **+9,7%**. Muros ≥1 M en 48:52, el mayor un
**bid de 105 M en 46.134** con 6 h 50 m de edad; 853 abiertos, 349 colocados, 2 cancelados en la última
hora; por venue, Hyperliquid Perp +208 M contra **Coinbase Spot −431 M**.
*Lectura: la absorción que el pre-registro pedía aparece declarada por el footprint, pero el flujo
ejecutado del contado sigue vendiendo en los dos horizontes largos. Demanda colocada, no ejecutada, y
el único libro que vende es el estadounidense. La divergencia se nombra, no se resuelve.*

**C5 · Posicionamiento y carry.** Funding de BTC +0,0033% en CoinGlass y **3,01% anualizado en el
radar (OKX), +1,71 pp**: positivo, el largo paga. OI total 93,15 bn (−0,33%); OI de BTC **37,20 bn,
+1,99% en USD contra +0,46% en monedas** —denominadores distintos, no se equiparan—; el radar aporta
`OI_BTC_OKX` 1,6 bn con **+13,06% y z +2,9**, pct 4 de 68 días, y OI agregado de CoinGecko 61,2 bn.
Long/short global 49,83/50,17, cortos arriba por segunda vez en la ventana. Volumen de futuros 219,19
bn (**+32,37%**) y spot 22,86 bn (+8,99%): a diferencia del 04/12, el volumen subió más que el precio.
*Para costo propio manda el funding de BingX de `estado.md`: **+0,0092% vigente**, anualizado 7 d 5,6%
y 30 d 6,2%. El largo paga, y corrige la lectura del corte anterior, que leyó la capa del 06/12.*

**C6 · Demanda de contado y ETF.** Coinbase Premium **−0,05%**, percentil anual **22,19%**, z −0,86,
con **75 días consecutivos en negativo** desde el 22/09. ETF spot: último día **publicado** el **04/12
con −10,14 K BTC**, IBIT −10,00 K; **8 de 9 días publicados son negativos** y el único positivo fue el
02/12 con +3,19 K. La fila del 07/12 está sin publicar y su 0 queda excluido.
*Sigue siendo el frente más consistente: demanda estadounidense ausente por tres meses.*

**C7 · On-chain (dato del 06/12).** Dato dominante: **Addresses in Loss 26,06 M, percentil 100 a cuatro
años y en toda la historia**, +85,58% en 30 días, con el máximo histórico marcado el 05/12 en 27,45 M.
Su espejo: **Addresses in Profit 54,49%, percentil 2 de cuatro años**, a 2,4 puntos del piso anual; las
dos se movieron un día a favor. La actividad se enfrió tras el pico de pánico: Active 714,84 K (−18,84%
en el día, +23,93% en siete) y New 321,94 K (−16,38% y +25,28%). Las manos largas no se movieron:
**Accumulation Balance 2,1 M BTC, +1,71%, en el techo de su rango anual**, y 1.396 ballenas sin cambio.
La oferta inmóvil cede: Supply 1y+ **65,91%, −2,66%**. Highly Liquid 4,24 M, percentil 99. Flujos de
exchange enfriándose: depósitos 60,87 K (pct 13) y retiros 58,29 K (pct 90).

**C8 · Independencia de lecturas, y hoy es lo que cambia.** Los cinco frentes: (1) sentimiento y RSI,
(2) liquidaciones, mapa, funding, OI y long/short, (3) order flow y libro, (4) Coinbase Premium y ETF,
(5) on-chain. El 04/12 los cinco coincidían y eso era confirmación cruzada. **Hoy no.** El 2 se apagó
—purga desvaneciéndose, OI subiendo, funding positivo, mapa al medio—, el 3 está partido entre
perpetuos que compran y contado que vende, el 5 tiene pérdidas en máximo histórico y acumulación en
techo anual a la vez, y solo el 4 sigue inequívoco. **Cuatro frentes mezclados y uno claro no son
confirmación cruzada: son un mercado sin dirección decidida.** La volatilidad implícita de Deribit no
está en la lista del protocolo y no deriva del precio; queda como propuesta en §10, no como sexto.

**C9 · Lo que no se puede afirmar hoy.** Las otras tres condiciones del gatillo no dispararon:
liquidaciones de 24 h fuera del top 50, ETF con dos días negativos publicados y no tres, asimetría del
mapa en 54/46. Bloqueados o nulos: **libro spot agregado** (HTTP 503 tras cuatro intentos),
**"Liquidated in 24h" del mapa** (sesión cerrada), cambio de 24 h de **Options OI**, precio del nivel
mayor del mapa, muro ask mayor, neto de Bybit Perp, y liquidaciones de acciones tokenizadas
(parciales). Nada de esto se estima.

## §3-D. Documentos SEC

Monitor al día: consultado el 07/12 22:25:38Z, integridad **COMPLETA**, vigencia hasta el 08/12
16:25:38Z. Una presentación de **prioridad ALTA**: **JPM, 8-K con ítem 5.02 (dirección)**, detectada
el 07/12 a las 21:16:23Z. Dos NORMAL del mismo día: **TSLA** y **LLY**, los dos con ítem 8.01. Del
histórico de siete días quedan AMZN, NEE, AMT (5.02, ALTA) y TSLA (5.07), todos del 04/12.

El 8-K de TSLA cae el mismo día en que la lista de X reportó la cancelación de la fusión con SpaceX,
pero **se cita por sus ítems, no por su contenido**: el monitor no interpreta anexos. **Prioridad es
orden de lectura, nunca impacto de mercado ni señal.**

## §4. Lectura de paneles

Diez indicadores, extraídos a las 18:22 BA. Se citan los que cambiaron de estado o de frescura.

| Panel | Estado hoy | Cambio contra el acta | Frescura |
|---|---|---|---|
| MRI | SLOWDOWN, score −41,9 / EMA −44,09, CONF 81,2% | **Cambio triple**: rompe el rango −38,9/−39,7 de la ventana, el **ETA a CONTRACTION baja de ~3W a ~2W** y la amplitud cae de 2/5 a **1/5 DÉBIL**. Confianza de 96,7% a 81,2%. Trigger propio en −50 | FRESH MIXTO, barra 1W en curso |
| Risk Learning | Overall 24, STRESSED confirmado. Credit 8,5 · Liquidity 4,4 · Transmission 100 | **Cambio de frescura**: se autodeclara **STALE · 1 fuente (STLFSI4)** y escribe que no se use como señal operativa. Los tres bloques suben; el eslabón sigue en LIQUIDITY. Vector 2W de liquidez de −61,3 SEVERO a −1,8 ESTABLE; neto 4W sigue SEVERO. STRESSED lleva 9 semanas contra 8,8 de media histórica | SEMANA WIP |
| CORI | 39,2% cierre al 04/12, NORMAL; provisional 36,1% | **Cambio de frescura y es mejora**: de STALE 6 a **LIVE, usables 8/8, cobertura 14/14**. Declara "sin evidencia de capitulación" y 17,01 puntos hasta Advertencia, con la tensión subiendo 12,15 puntos en cuatro semanas | LIVE |
| NBD | DATOS INSUFICIENTES, cobertura 2/5, coherencia BAJA | **Cambio material declarado**: extremos de 52 semanas de EQUILIBRIO a MÍNIMOS DOMINAN, 49 máximos contra **160 mínimos**; volumen comprador a **31,49%**; avances/descensos de NEGATIVO a SIN DATOS y McClellan de POSITIVO a PARCIAL | CIERRE CONFIRMADO 07/12 |
| Volatility Analyzer | ELEVATED, 72,7/100, **1 de 7** en extremo | **Cambio**: el score sube pero los extremos bajan de 2 a 1 y la cola sale de EXTREME | COMPLETE 7/7, data as of 07/12 |
| Gold Macro | **36/100 BAJISTA**, breadth 5/5 ALCISTA FUERTE | **Cambio**: el score se mueve por primera vez en la ventana, de 40 a 36. Mantiene ⚠ DIVERGENCIA y agrega ⚠ Cobre/Oro elevado | Data as of 05/12, WALCL al 30/11 |
| RRP | Real 5/10/30 = 2,77 / 2,95 / 3,30% | Tasa real a 10 años **+22 pb en cinco observaciones** con breakeven plano. Coincide con REAL10 de la capa, percentil 100 | Cierre 03/12, DATOS ATRASADOS, panel 1 de 3 |
| JPC | TENSIÓN CRUZADA, coherencia ALTA | Diferenciales EE. UU.–Japón abriéndose: 2 años +304,3 pb (+15,4 en cinco cierres), 10 años +232,9, 30 años +144,6. Su JGB 30 años queda descartado (§2) | Cierre usado 04/12, ⚠ AUDIT N/E |

Sin cambio de estado: FCI, en −1,26 percentil 12 RESTRICTIVO deteriorando con data as of 02/12. El DXY
Narrator marca USD FUERTE a +1,49σ en su quinta ampliación consecutiva, pero su data as of es el 04/12
y no habla de hoy. **Bloqueados por declaración propia: NBD por cobertura, Risk Learning por
frescura, RRP por atribución.** Siguen siendo tres de diez, pero no los mismos: CORI se liberó y Risk
Learning se bloqueó. Las cuatro lecturas del VIX —metricas, Volatility Analyzer, DXY Narrator y el
estrés VIX de Gold Macro— son la misma serie y cuentan como una.

## §5. Continuidad

- **Pre-registros 04/12 → 07/12.** "El crédito del viernes es el único dato que puede apagar el tercer
  freno": **FALLÓ de la peor manera** — publicó y lo encendió, en todos los tramos; el informe del
  04/12 escribió que una reactivación dejaría al tercer escenario de ser el menos probable, y es lo que
  pasó. "Absorción validada por CVD": **PENDIENTE y hoy cambió de forma** — el footprint la declara, el
  CVD spot ejecutado sigue negativo en 1 h y 4 h `[C4]`. "Liderazgo de salud y básico": **ACERTÓ en
  relativo, falló en absoluto**. "Duración como prueba": **ACERTÓ al mínimo**. "El equiponderado separa
  concentración de amplitud": **ACERTÓ como prueba y el resultado fue el malo** — dejó de separar.
- **Gatillos a una sesión.** El HY **disparó** 1 de 1 con observación oficial y el CCC−BB se acercó de
  4 a **2 pb**. El VIX oficial pasó de 18,46 a **21,67**, a 0,33 pts, con la provisional de hoy ya
  cruzada. Los **mínimos NYSE dejaron de cumplir**: de 75 a 160. El MOVE sostiene la rama inferior por
  cuarta sesión pero **subiendo tres seguidas**. Participación 50d sin medir, **séptima sesión**.
- **Tesis.** **T1 crédito: CONFIRMADA** con observación oficial y ampliación en todos los tramos,
  primera confirmación dura de la ventana. **T2 volatilidad: FALLA completa** — la métrica revisada
  exigía las dos ramas; la de acciones sigue rota y la de bonos se agrietó con el MOVE subiendo. **T3
  BTC: A FAVOR con el falsador más cerca** — el rebote de +6,60% del 06/12 con z +2,9 y el vaciado de
  largos deshecho van contra lo que describe, pero su falsador exige recuperación sostenida con flujo
  spot válido y eso no se cumplió. **T4 XLK−XLP: INCONCLUSO**, 201 pb. **T5: A FAVOR en su primera
  observación**, con el breakeven en percentil 0 y la duración cubriendo.
- **Setups.** Plan A siguió bloqueado, sin orden de reentrada. Plan B sin operación nueva; el largo de
  BTC sigue fuera del listado y su motivo no cambió `[§9]`. Setup #16 (short TLT, cerrado 16/11)
  habría ido levemente en contra, sin P&L posterior al cierre.
- **Correcciones al registro:** el evento del 03/12 queda en **3,67 bn, 5.º histórico**, no 2,80 bn.

## §6. Semáforo

🔴 **ROJO PROFUNDO**, quinta sesión comprobable (02, 03, 04 y 07/12 más el corte de hoy; racha total
desconocida por el hueco del 30/11 y 01/12). **Vector ↓**: la regla de dos sesiones se cumplió, así
que gira oficialmente. **Con tablero incompleto**: participación NYSE sin medir por séptima sesión, la
capa de avances/descensos en SIN DATOS, el McClellan acumulado sin referencia y Risk Learning
autodeclarado STALE. Cuatro frentes no medibles, no dos, así que el vector se reporta sin cerrar.

| Gatillo | Fuente de gobierno | Lectura (obs) | Estado | Racimos |
|---|---|---|---|---|
| HY > 3,50% ×1 | estado.md (ICE BofA) | **3,55% al 04/12**, z +1,2, pct 97 | **DISPARA 1 de 1** | 4 · n insuficiente |
| HY < 2,80% ×2 | estado.md (ICE BofA) | 3,55% al 04/12 | 0/2, a 75 pb | 5 · n insuficiente |
| CCC−BB > 1.150 pb ×1 | estado.md (ICE BofA) | **1.148 pb al 04/12**, +2 pb | 0/1, **a 2 pb** | 1 · n insuficiente |
| VIX > 22 ×2 | estado.md (VIXCLS) | **21,67 al 04/12**, z +1,7; 23,38 provisional hoy | 0/2, **a 0,33 pts** | 12 · único con muestra |
| UST 10Y > 5,25% ×1 | estado.md (DGS10) | 5,01% al 04/12, z −1,6 | 0/1, a 24 pb | 1 · n insuficiente |
| MOVE < 100 ×2 | metricas / panel | 94,25 | Rama inferior cumplida, 4.ª sesión, subiendo | no medido |
| Mínimos NYSE 52s < 100 | panel NBD | 160 | **DEJA DE CUMPLIR.** Cambio de estado | no medido |
| Participación 50d y volumen > 50% | panel NBD | 50d no medible; volumen 31,49% | Conjunta sin activar, 7.ª sesión | no medido |
| USD/JPY en 160–168 | metricas / JPC | 160,392 / 160,726 | En banda | no medido |
| JGB 30Y > 4,00% | estado.md (MOF) | 4,04% al 03/12 | Cruzado por gobierno; provisionales debajo después | 2 · propuesta retirada |

Lo que cambiaría el color: **a rojo simple**, el apagado simultáneo de HY y CCC−BB con observación
oficial, hoy más lejos que el viernes. Dentro del color, lo que empeoraría la lectura es el CCC−BB
cruzando sus 2 pb o VIXCLS sus 0,33 pts en dos cierres: **los dos están a un movimiento normal de
distancia**, y el del VIX es el único gatillo del tablero con muestra suficiente.

**Mapa de régimen.** *Crecimiento × inflación:* desaceleración con endurecimiento — tasa real a 10
años en percentil 100 contra breakeven en percentil 0, y la Fed subiendo el miércoles; el cuadrante
propio y el régimen de MRI **coinciden**. *Liquidez neta:* **LIQ_NETA está implementada** en 5.774,2
bn, −55,5 bn, z −0,9, percentil 33, obs 02/12, con NFCI en −0,41 y z +1,3; SYS. LIQUIDITY de Risk
Learning contrasta en 4,4 sobre 100 con neto 4W SEVERO, pero ese panel se autodeclara STALE.
*Correlación acciones-bonos:* con la convención índice contra RENDIMIENTO, hoy bajaron los dos, así que
la lectura es **positiva: la duración cubrió**, consistente con ρ20 +0,479 al 03/12 `[Anexo B]`.
Magnitud mínima: una rueda es una observación, no un régimen.

## §7. Dónde SÍ / dónde NO / foco 24–72 h

**Dónde SÍ.** El equiponderado y los defensivos siguen siendo las lecturas que valen, pero cambia el
motivo: ya no por liderazgo, sino **como medidores**. RSP contra QQQ dejó de separar concentración de
amplitud, y eso es lo que hay que mirar mañana. La duración en la víspera del FOMC: con 25 pb puestos
en precio, al tramo largo lo mueve el dot plot. En Japón, los diferenciales a 2 años abriéndose con el
yen en banda. Y XLC, el único sector que subió, para ver si es rotación o rebote.

**Dónde NO.** Beta de recuperación en HY, semis o proxies cripto: el crédito ya no es un dato que
falta, es uno que salió en contra y en todos los tramos. Perseguir el rebote de cripto con cuatro de
cinco frentes mezclados y la demanda spot estadounidense ausente por 75 días `[C8]`. Utilities como
defensivo automático, que cedió por segunda sesión. Y leer el VIX de hoy como gatillo: es provisional.

**Foco 24–72 h (hora BA).** **Miércoles 09/12 16:00, FOMC**: decisión, comunicado y proyecciones, más
la conferencia a las 16:30, las cuatro de importancia alta. **Jueves 10/12 10:30, CPI**: consenso 3,7%
interanual, 2,9% subyacente y −0,1% mensual. Miércoles 06:10, Lagarde. Resultados: Toll Brothers tras
el cierre de hoy con EPS **pendiente** y consenso 4,88 según Nasdaq; martes BHP, Synopsys y AutoZone
`[resultados.md, 07/12 22:27Z]`. La observación de crédito del 07/12 publica mañana por el rezago de un
día hábil de ICE BofA, y el árbitro ya puede tomarla.

**Escenarios 2–6 semanas.** Se revisan los del 04/12, no se reescriben.

| Escenario | Prob. | Qué lo confirma | Qué haría el semáforo |
|---|---|---|---|
| Desaceleración con rotación y alivios intermitentes | 40% (desde 55%) | Crédito volviendo a comprimir con observación oficial y amplitud estabilizándose | Rojo profundo → rojo simple |
| Alivio ordenado con mayor participación | 10% (desde 15%) | Participación 50d medible y por encima de 50% con crédito en alivio | Amarillo selectivo |
| Deterioro con propagación desde beta alta hacia crédito | **50%** (desde 30%) | **Su mecanismo ya se confirmó**: el HY cruzó. Lo extendería el CCC−BB en 2 pb o VIXCLS en 0,33 pts | Rojo profundo con vector ↓ confirmado |

Motivo del cambio, en una línea: el tercero pasa a ser el más probable porque **su gatillo se
cumplió** —"compresión de cola revirtiendo", y revirtió en los cinco tramos de crédito—; el primero
cede 15 puntos porque su requisito era el contrario, y el segundo cede 5 porque la amplitud, lejos de
estabilizarse, empeoró y sigue sin poder medirse.

## §8. 📘 PLAN A — perfil moderado (uso privado)

Horizonte 3–6 meses. El plan sigue bloqueado y hoy por una razón distinta: hasta el viernes faltaba el
dato que habilitaba la reentrada; hoy está y dijo que no.

| Posición | Tamaño | Tesis en una línea | Invalidación | Catalizador |
|---|---|---|---|---|
| Cash | 60% | El gatillo que gobernaba la reentrada disparó en contra, y en los cinco tramos de crédito | Apagado simultáneo de HY y CCC−BB con observación oficial | Crédito del 07/12, publica mañana |
| Duración (IEF / TLT) | 15% | Cubrió dos ruedas seguidas, aunque al mínimo; es la única cobertura que funcionó | Dos ruedas con bolsa abajo y bonos abajo a la vez | Dot plot del miércoles, no la decisión |
| Defensivos no-utilities (XLV / XLP) | 15% | El liderazgo se degradó a amortiguación: ganan en relativo, ya pierden en absoluto | Que pierdan contra SPY dos ruedas seguidas | Rotación sectorial tras el FOMC |
| Equiponderado (RSP) | 10% | **Medidor de amplitud, no apuesta**: hoy dejó de separar concentración de amplitud | Que siga acompañando a QQQ, confirmando deterioro | Participación NYSE cuando se mida |

Cash al 60% sin cambio: tres de diez paneles bloqueados por declaración propia, amplitud sin medir por
séptima sesión, crédito ampliado y política monetaria en 48 horas con el dot plot sin conocer. No es
una vista sobre el precio: es que el dato que sí se midió salió mal.

## §9. 📕 PLAN B — perfil ultra arriesgado (uso privado)

**Sin setup accionable. Tamaño 0% en todo, y el motivo es cuantitativo.**

El largo de BTC sigue fuera del listado por tres rechazos con el mismo motivo, y **ese motivo no
cambió**: de las cuatro condiciones pre-registradas el 04/12 no se cumple ninguna `[A7, C4, C6]`. No se
reargumenta. Lo que sí cambió es el carry, en contra del largo: funding de BingX vigente **+0,0092%**
—el largo paga—, anualizado a 30 días 6,2%. Con DVOL de BTC en percentil 99 de 252 días el stop
necesario sigue siendo ancho y el tamaño para sobrevivir tres stops sale muy chico: esa es la razón del
0%. Direccional en acciones tampoco: con 25 pb puestos en precio, el miércoles no paga por acertar la
decisión sino el dot plot, que es información no publicada, y sin R/R estimable no hay setup.

**Condiciones pre-registradas, escritas antes de que pase.** Largo de BTC: CVD spot **ejecutado**
positivo en 1 h y 4 h a la vez, no solo en 15m, más una fila de ETF publicada en positivo con fecha.
Duración: dos cierres con bolsa abajo y rendimiento abajo tras el dot plot, con el breakeven saliendo
del percentil 0. Beta de crédito: CCC−BB bajo 900 pb en dos observaciones oficiales. Fuente de gobierno
de toda invalidación: `estado.md`. El mapa de liquidación **no** gobierna ninguna invalidación.

## §10. 📊 Datos adicionales que mejorarían este análisis

Los seis sellos quedaron al día en esta sesión: las peticiones de sincronía del corte anterior están
resueltas y salen de la lista.

1. **Participación NYSE a 50 días** con el mismo universo que el volumen comprador. Séptima sesión sin
   medir; bloquea el gatillo conjunto de amplitud y es el gap más antiguo del tablero.
2. **Observación de crédito del 07/12**, que publica mañana: con el CCC−BB a 2 pb, decide si el segundo
   freno acompaña al primero.
3. **Libro spot agregado de CoinGlass** (HTTP 503) y **sesión del sitio iniciada** para desbloquear
   "Liquidated in 24h" del mapa.

Gaps heredados sin cambio: NBD por cobertura, RRP por atribución, fila de ETF del día, libro de riesgo
sin conciliar `[A9]`.

**Propuestas de regla pendientes**
- **Actualizar el Anexo C.** Su punto 1 queda parcialmente cerrado: `LIQ_NETA` **sí está
  implementada**; faltan las secciones 7, 8 y 9. Su punto 3 queda **cerrado**: CAL_BLS salió del ERROR.
- **Incorporar el disparo de workflows desde la sesión por la API REST**, con rama explícita: elimina
  la dependencia del Sync, causa del único fallo material de hoy. `gh workflow run` no sirve (GraphQL).
- **DVOL de Deribit como frente independiente en C8**: no está en la lista de cinco y no deriva del
  precio; hoy traía z −3,0 con n = 252, la única serie cripto con muestra robusta.
- **El SKEW de metricas imprime el cierre anterior**: tratarlo como serie con un día de rezago.
- **Mínimos NYSE 52s < 100: no calibrable**, sin racimos ni contador; hoy cambió de estado en una
  sesión, de 75 a 160. **La asimetría del HY sigue sin calibrar**: entrar exige pct 97 y salir el 43.

## §11. Veredicto

El viernes el tablero tenía una excusa y hoy no la tiene. La lectura del 04/12 descansaba en que el
dato que decidía el color no había publicado, y eso permitía llamar administrativa a la quietud del
semáforo. Publicó, cruzó su umbral y arrastró a los otros cuatro tramos con él.

Lo que hace al día distinto no es la caída, modesta y con poco volumen, sino que cambió de forma. La
semana pasada el daño estaba concentrado en la cola de beta tecnológica y el cuerpo del mercado apenas
se movía; hoy el cuerpo se movió casi lo mismo que el índice. Esa es la diferencia entre una rotación y
un deterioro, y conviene llamarla por su nombre aunque la magnitud invite a restarle importancia. Y el
contenido verdadero del miércoles no es la suba, que ya está en los precios, sino lo que diga el
documento de proyecciones sobre lo que viene después.

En cripto el informe cambió de opinión en una hora: el primer corte no escribió el bloque porque el
radar estaba desincronizado, y con el radar al día tres series superan el umbral. No cambió el
criterio, cambió el insumo. Lo que el bloque muestra es menos concluyente que el viernes, no más:
entonces los cinco frentes coincidían y eso era confirmación cruzada, hoy cuatro están mezclados. Un
mercado que rebota con los perpetuos comprando y el contado vendiendo no está decidido, y los
indicadores propios no están para forzarlo a parecerlo.

Queda una lección que no es analítica. El dato que cambió el día estaba publicado desde las nueve de
la mañana y el sistema no lo tenía, porque el recolector llevaba casi tres días sin correr. Se arregló
en esta sesión, pero el problema estructural no era el sello vencido: era que el tablero dependía de un
sincronizado manual, y la vez que eso salga mal no va a avisar.

---

*v4.0 · sesión del 07/12/2026, post-cierre · 4 de 6 búsquedas web · seis sellos al día.*
