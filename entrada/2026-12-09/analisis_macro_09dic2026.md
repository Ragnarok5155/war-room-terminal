# DAILY MARKET WAR ROOM — 09/12/2026

Miércoles 9 de diciembre de 2026 · Post-cierre de EE. UU. · Corte de redacción: metricas 18:22 BA,
paneles 18:20 BA, CoinGlass 18:36–18:48 BA, radar 19:11 BA · **v4.0, tercera corrida**.

> **Nota de procedencia.** Los cuatro workflows se dispararon desde esta sesión por la API REST de
> GitHub y los cinco terminaron en éxito con **retraso 0 min** ("Estado" lo arrastra "FRED arbitro").
> La capa se leyó **por la API de contenidos de los dos repositorios**, no por el conocimiento del
> proyecto. Desvío nuevo: el REST devolvía **HTTP 403** hasta que los dos repositorios se adjuntaron
> a la sesión con permiso de escritura; `gh auth status` sigue fallando por GraphQL (§10).

## §0. Resumen

🔴 **Rojo profundo, séptima sesión comprobable. Vector ↓ bajo presión, con tablero incompleto.** La
Fed subió y el tablero mejoró en cuatro frentes a la vez, por primera vez en la ventana.

- **La Fed subió 25 pb a 4,00–4,25%, voto unánime, y el dot plot puso la mediana de 2027 en 4,625%:
  dos subas más** `[web verificada]`. Warsh no presentó punto propio, pero el dot plot sí salió (§2).
- **El movimiento más grande del tablero es de tasas: la curva 10Y−3M se aplanó 10 pb a 0,54%, z −2,3**,
  con la 10Y−2Y en 0,14% y percentil 0 `[estado.md, obs 09/12]`.
- **El crédito comprimió por primera vez en la ventana y no alcanzó: HY OAS 3,60% al 08/12, −3 pb,
  z −0,6** —ruido por el protocolo— y sigue sobre 3,50%. **`VIX_rojo` volvió a 0 de 2** con VIXCLS 21,83.
- Catalizador: **el CPI mañana 10:30 BA**, consenso 3,7% interanual y 2,9% subyacente `[calendario]`.

## §1. Archivos, frescura y sincronía

Insumos del día: **10 archivos** en `war room / 09-12-26`, todos clasificados, sin insumo no
clasificado y sin salidas dentro de la carpeta de entrada.

Sellos por insumo: **metricas** captura 18:22 BA, 94 símbolos, post-cierre; los **tres paneles**
extracción 18:20 BA con `isFailed = 0` en los 10 estudios; los **cuatro CoinGlass** 21:36–21:48 UTC con
el on-chain del 08/12 y **13 anomalías** —libro spot agregado recuperado tras recarga, CVD de 4 h vacío,
ventanas "in view" degeneradas, Options OI sin cambio de 24 h—; y los **dos Google Docs de X** del 09/12
hasta ~21:00 UTC, con un titular usado como pilar que se verificó y **se corrigió** (§2). Todos al día.

**Los seis sellos, verificados por la API de contenidos tras disparar sus workflows.**

| # | Sello | Valor leído | Veredicto |
|---|---|---|---|
| 1 | Radar cripto · ULTIMO.md | Tomado el **09/12 a las 19:11 BA** | AL DÍA. Disparado en esta sesión; venía del 08/12 21:40 BA |
| 2 | Captura 18:00 · CAPTURA_18_ULTIMA.md | Hora real **09/12 19:11:20 BA** | AL DÍA. Disparada en esta sesión; venía del 08/12 20:51 BA. 0 errores de recolección |
| 3 | Árbitro FRED · README | "Ultima verificacion" **09/12 22:11:16Z**, origen **workflow_dispatch, retraso no aplica** | AL DÍA. Venía del 09/12 01:56:58Z, corrida del cron 16:23Z **con 573 min de retraso** |
| 4 | Capa de estado · estado.md | "Generado" **09/12 22:12:14Z** | AL DÍA, 58 s después del README: la capa corrió detrás del árbitro, que es lo normal. Integridad: 38 series leídas y en plazo |
| 5 | Calendario y resultados | "Generado" **22:12:46Z** y **22:13:11Z** | AL DÍA. Todas las fuentes respondieron en los dos |
| 6 | Monitor SEC EDGAR | Consultado **09/12 22:11:16Z**, vigencia hasta 10/12 16:11:16Z | AL DÍA, integridad **COMPLETA**, 33/33 empresas, 0 fallos. Venía del 09/12 08:00:51Z, cron 23:53Z **con 487 min de retraso** |

**Qué habría pasado sin ese disparo, y el desvío nuevo.** La corrida de las 01:56Z traía el crédito del
07/12 y el VIX en 23,26 —los dos gatillos decididos al revés de como quedaron— y el radar y la captura
18:00 eran del **08/12**. El desvío: el REST devolvía 403 hasta adjuntar los dos repositorios a la
sesión con permiso de escritura. El chequeo de sincronía se hizo **antes** del acta, por la misma
condición de las dos sesiones previas, y el acta no contiene ningún dato del 09/12. **Scan de
inyección:** limpio; ningún titular se usó como fuente de precio. **Acta:** cobertura 02/12–08/12 `[A1]`.

## §2. Verificación y correcciones

**Búsquedas web: 3 de 6**, en el objetivo. Las tres se gastaron en la decisión de la Fed, que
`calendario.md` **no trae** —ni en publicados ni en la agenda— y que la lista de X usaba como pilar.

| Dato | Archivo / X | Verificado / oficial | Veredicto |
|---|---|---|---|
| Decisión y dot plot de la Fed | "hike 25 pb a 4,00–4,25%" y "**no entregó dot-plot**" `[X: @financialjuice, @KevRGordon, análisis de la lista]` | Confirmado el hike **unánime** a 4,00–4,25%. Pero el dot plot **sí salió**, con mediana de fin de 2027 en **4,625%** = dos subas más; lo que Warsh no presentó fue **su propio punto** | **Verificado y corregido.** El análisis de X confundió "sin punto del presidente" con "sin dot plot" |
| GDPNow Q4 | "1,6% desde 3,1%" `[X, 08/12]` | `calendario.md`, hoy 13:30 BA: **1,6% contra consenso 3,1%** | **Confirmado.** El 08/12 se rechazó por no publicar |
| NFIB optimismo nov. | "95,2, mínimo en 2 años" `[X, 08/12]` | `calendario.md`, hoy 08:00 BA: **95,2 contra consenso 98,0, anterior 97,8** | **Confirmado.** El 97,8 que no cerraba era octubre |

- **Dos de los tres huecos de §10 del 08/12 quedaron cerrados por fuente oficial, y los dos le dieron
  la razón a X.** La regla funcionó —no se usó una cifra sin confirmar— pero costó dos datos grandes un
  día: va a §10 como propuesta, no como mea culpa.
- **El JGB 30 años deja de estar cruzado y los tres archivos coinciden.** `estado.md` da **3,96% al
  08/12, −6,0 pb, z −1,6** por el MOF; el JPC lo declara **FUERA DE VIGILANCIA** y metricas da 3,907%.
  El marcador estructural que cruzó el 03/12 y se confirmó el 07/12 **se deshizo**.
- **El crudo exige explicar la diferencia de contrato.** `estado.md` trae **Brent spot EIA 101,36,
  +6,48%, z +1,5 al 08/12** y el **spread Brent−WTI en 17,15, +5,54 pts, z +1,7**; metricas da CL1!
  82,19 −0,12% y BRN1! 89,70 −1,16%. **No son comparables**: el EIA es spot físico con rezago y BRN1! es
  post-settlement. Lo citable del día es CL1!; el salto del Brent físico es del 08/12 y es el único
  canal donde la escalada de Ormuz aparece en una serie de gobierno.
- **El oro deja de contradecirse** —GC1! +1,76% y XAUUSD +1,88% coinciden hoy en signo—, **el SKEW
  confirma su rezago por tercera sesión** (metricas 145,27 = el valor que `estado.md` fecha al 08/12),
  **las cuatro lecturas del VIX cuentan como una** —metricas 20,72 y Volatility Analyzer 20,66 son de
  hoy; `estado.md` 21,83 es del 08/12 y es esa la que decide el gatillo— y **el libro spot agregado de
  CoinGlass volvió** tras dos días en HTTP 503, con la serie perdida para el 07 y el 08/12.
- Defectos sin cambio, en una línea: fila de ETF del día sin publicar y su 0 excluido; fila 10 de la
  tabla de ETF fusionada; Options OI sin cambio de 24 h; **CVD de 4 h vacío** y ventanas "in view"
  degeneradas; precio del nivel mayor del mapa y muro ask mayor no expuestos; liquidaciones de acciones
  tokenizadas y metales son pisos; 22 símbolos sin técnicos y 13 sin performance; BRN1! post-settlement.

## §3. Tableau macro

**1 · La Fed subió y el dot plot pidió dos más, con la curva en percentil 0 — 🔴**
25 pb al rango **4,00–4,25%, voto unánime**, con la mediana de fin de 2027 en **4,625%**: dos subas más
puestas por el comité `[web verificada]`. El tablero de tasas que lo recibe es el movimiento más grande
del día: **curva 10Y−3M 0,54%, −10 pb, z −2,3** y **10Y−2Y 0,14%, −4 pb, percentil 0**, las dos con obs
09/12; breakeven 10Y 2,11%, percentil 1; prima por plazo 0,90%, z −1,6; DGS2 4,83% (+4 pb), DGS10 5,01%
(0 pb) y DGS30 5,38% (+1 pb) al 08/12 `[estado.md]`. En metricas los tres plazos cedieron con la bolsa
arriba: US02Y −0,56%, US10Y −1,10%, US30Y −0,91%, con TLT +0,86% e IEF +0,43%.
*Veredicto: señal de régimen, y la más importante del día por z. La política se endurece contra una
curva que se aplana por el tramo largo, no por el corto: el mercado compra la suba y vende el
crecimiento, no revaloriza la inflación —el breakeven está en percentil 1—. Dos subas más en el dot
plot con el breakeven ahí es el conflicto central del tablero.*

**2 · El crédito comprimió por primera vez en la ventana, y no alcanzó — 🔴**
Primera observación oficial de compresión tras dos de ampliación: **HY OAS 3,60% al 08/12, −3 pb, z
−0,6, pct 97**; IG 0,95% −1 pb; BB 2,14% −3 pb; B 3,97% −2 pb; CCC 13,59% −5 pb; **CCC−BB 1.145 pb,
−2 pb** `[estado.md, obs 08/12]`. **Ninguno llega a |z| ≥ 1,5: el movimiento del día es ruido.** Lo que
importa es el nivel: 3,60% sigue sobre 3,50%, así que `HY_rojo` mantiene su 1 de 1, y el CCC−BB se alejó
a 5 pb. En canales que no comparten feed, CREDIT HEALTH de Risk Learning sube de 8,5 a **9,2** y HYG
cierra +0,17% con RSI 41,06 y media móvil en "strong sell".
*Veredicto: ruido en el cambio, señal en el nivel, y la distinción no es académica. El crédito es el
único freno encendido y hoy se movió en la dirección correcta por una cantidad que el protocolo no deja
llamar movimiento. Hacen falta tres o cuatro sesiones como esta para apagarlo.*

**3 · La amplitud mejoró en todo lo que se puede medir — 🟡**
Y es el cambio que da vuelta la lectura de las dos sesiones previas. **Los mínimos NYSE de 52 semanas
bajan de 213 a 143** contra 31 máximos, y el **volumen comprador salta de 40,65% a 60,86%: el panel lo
reclasifica POSITIVO**, primera vez en la ventana `[NBD, cierre confirmado 09/12]`. El McClellan pasa
de −19,2 a **+15,17**, aunque el panel lo deja PARCIAL. Y por primera vez el cuerpo le ganó al índice:
**RSP +0,22% contra SPY +0,05%**, con IWM +0,74%, IJH +0,55% e **IWC +1,36%** contra QQQ +0,61% y DIA
+0,02% `[metricas]`. Liderazgo cíclico, no defensivo: XLB +1,27%, XLI +1,09%, XLK +0,83% contra XLV
−0,70%, XLP −0,64%, XLY −0,41%, XLC −0,38% y XLU plano.
*Veredicto: señal, y la contracara exacta del 07 y el 08/12: el cuerpo ganó en un día en que el índice
no se movió. Con todo, el panel sigue en DATOS INSUFICIENTES con cobertura 2/5, la participación a 50 y
200 días está en SIN DATOS por novena sesión y el gatillo conjunto no se activa con el volumen solo. La
dispersión XLK−XLP quedó en **147 pb**, tercera sesión de T4 entre sus ramas.*

**4 · El VIX rompió su contador y la volatilidad cede en todos los plazos — 🟡**
**VIXCLS 21,83 al 08/12, −1,43 pts, z −0,8, pct 85: `VIX_rojo` vuelve a 0 de 2** y el único gatillo con
muestra suficiente queda sin contador `[estado.md]`. Hoy siguieron las provisionales: VIX 20,72 −5,13%,
VXN 28,85 −5,41%, VXD 16,43 −5,63%, VVIX 98,49 −2,27% y **MOVE 88,84 −5,01%, sexta sesión bajo 100**
`[metricas]`. El Volatility Analyzer baja a **62,4/100**, extremos 1 de 7, con ACCIONES 64,3 y BONOS
75,4 **los dos DECELERANDO**, COLA 51,2 acelerando y CRIPTO 97,6 EXTREME como único hotspot.
*Veredicto: señal de composición, no de dirección. La rama de bonos de T2 se recompuso por segunda
sesión y la de acciones dejó de empeorar: el seguro se abarata de los dos lados por primera vez en la
ventana. El z del VIX es −0,8, así que el movimiento es ruido; el cruce roto no.*

**Japón, en una línea porque ya vive en §4 y §6:** los tres plazos cedieron juntos con |z| ≥ 1,5 —**JGB
10Y 2,72% (z −1,5), 30Y 3,96% (z −1,6), 40Y 4,02% (z −1,8)**, obs 08/12— y el JPC pasó a **PRESIÓN EN EL
TIPO DE CAMBIO** con los diferenciales congelados y USD/JPY en banda. *Señal de régimen: el canal
japonés se descomprimió del todo y es el frente que más lejos quedó de activarse.*

## §3-C. Cripto — sección avanzada

Captura CoinGlass 21:36–21:48 UTC (18:36–18:48 BA) · radar tomado el **09/12 19:11 BA** · dato on-chain
del **08/12**. **Se escribe por la condición (a)**: `OI_BTC_OKX` **z +2,2** y `LS_ETH` **z −1,6**, las
dos con n = 70 y muestra OK; `DOM_BTC` z +2,4 y `CAP_TOTAL` z +1,9 superan el umbral pero su muestra es
**corta (55)** y orientan, no deciden. Las otras tres condiciones no disparan y se nombran en C9.

**C1 · Precio y régimen.** BTC **50.179, +5,85% en 24 h** (21:36 UTC); el radar da 50.159,52 +5,97%
(19:11 BA) y metricas 50.296,16 +6,27% (18:22 BA): tres instantáneas, no se comparan como si midieran el
mismo instante. En FRED, **CBBTCUSD sigue con obs del 07/12** y no incorporó el rebote. A siete días el
precio es −15,35%, y el equity cripto acompañó: MSTR +8,84%, COIN +8,90%, CRCL +5,08% `[metricas]`.
**Tres índices de miedo y codicia, los tres en extremo: CoinGlass 6, CoinMarketCap 5, alternative.me
5** — no se mezclan. Dominancia 56,30%, **z +2,4 con muestra corta**; Altcoin Season **64** de CoinGlass
contra 57 de CMC; RSI promedio 50,9 (CoinGlass) contra 52,67 (radar, OKX).

**C2 · Liquidaciones.** **593,26 M en 24 h, con los cortos pagando: 368,93 M (62,2%) contra 224,34 M de
largos**, 117.756 traders; por tramo, 1 h 33,83 M · 4 h 197,09 M · 12 h 478,08 M. **Pero el signo se dio
vuelta dentro del día**: en 12 h los cortos dominaban y **en las últimas 4 h los largos son el 69,1%**.
La última hora aportó **5,70%** del total contra 4,17% uniforme: la purga sigue sobre el ritmo medio,
lejos de la ventana de 4 h. BTC absorbió 344,25 M con **short 71,1%**; mayor orden 11,44 M en Binance,
**lado long**, a 49.720,35; Binance 41,1% de cuota. **Hyperliquid aporta el 29,2% de las liquidaciones
de 4 h con el 5,78% del OI**: apalancamiento desproporcionado. **El día NO entra al top 50** (piso
1,14 bn): está 48% por debajo.

**C3 · Mapa y niveles de liquidación.** Total abierto **594,9 M**: longs abajo 399,1 M (**67%**), shorts
arriba 195,8 M (33%); la serie del porcentaje long suma **67** hoy `[A8 + hoy]`, así que tras el 8, el
54 y el 49 la carga volvió a inclinarse abajo. En 24 h se ejecutaron 121,3 M (36,1 / 85,2). **Pero lo
cercano está arriba, lo contrario del 08/12**: primer nivel a favor del largo a **+0,88%**, primero en
contra a **−1,92%**, ratio de cercanía **2,18**. Imán short más cercano a +1,34% fuerza 167; imán long
a −2,64% fuerza 258, y los dos mayores a −8,22% y −6,98%. **Campo cercano ±3%: shorts 67% (694) contra
longs 33% (345), cuota short −13 puntos en 24 h**. Fuerza hasta ±10%: shorts 1.057 contra longs 2.131,
con el **64% de la fuerza larga entre −5% y −10%**. CLLD +174, giro **bajista** hoy 14:54 UTC, y el
sitio declara que aciertan la mitad.
*Esto es asimetría de combustible, no un objetivo de precio. No fija entrada ni invalidación.*

**C4 · Order flow: el footprint compra el día y el CVD vende la ventana.** CVD 15m: futuros **−2,28 M**,
spot −145 K, "Both selling". CVD 1 h: futuros **−129,1 M** y spot **−21,70 M**, taker 43,7%, y **los
ocho mercados son vendedores netos sin excepción**. **CVD de 4 h: panel vacío, no se cita** (C9), y las
ventanas "in view" vinieron degeneradas, así que ninguna cifra lleva duración asignada. El vendedor de
contado es el mismo: **Coinbase spot −919 K en 15m y −1,92 M en 1 h**. Footprint: barra de 4 h con delta
**+2,6 K BTC** y delta de la vista +19 K, **pero con el OI cayendo 977 contratos: parte del movimiento
es cierre de cortos, no apertura de largos**; la señal cambió a **`Bear div · Bearish`, hace 12 h**.
Libro: futuros agregados ±1% **−18,9%** (desde +9,9% cinco minutos antes), Binance Perp −6,3%, spot
agregado −4,3% y **Coinbase Spot +0,4%**, el único a bids aunque venía de +4,6%. Muros ≥1 M: bid:ask
**57:43**, 552 abiertos, 138 colocados y **0 cancelados** en la última hora; el mayor sigue siendo el
bid de 28,9 M en 39.075, 22% debajo del precio, y el de corto plazo el **bid de 28,27 M en 49.000**.
*Lectura: agresión inmediata contra profundidad pasiva, el patrón de un rebote de takers. La demanda
está colocada en los perpetuos (+195 M Binance Perp, +86,6 M OKX Perp) y el contado distribuye
(−56,6 M Binance Spot). Demanda ejecutada que todavía vende.*

**C5 · Posicionamiento y carry.** Funding de BTC +0,0022% en el agregado y **mixto por venue** (Binance
+0,0030%, OKX −0,0046%, WhiteBIT +0,0073%): casi plano, sin prima direccional detrás del movimiento. El
radar da `FUND_BTC` **−3,84% anualizado (OKX)**, donde paga el corto. OI total 95,58 bn (+3,93%); OI de
BTC **38,30 bn, +7,00% en USD contra +1,86% en monedas** —el precio subió 5,85%, no son el mismo dato—;
`OI_BTC_OKX` 1,6 bn con **+10,30% y z +2,2**, muestra OK. Long/short global 50,51/49,49, y el radar da
`LS_BTC` 1,41 (−0,52) y **`LS_ETH` 2,21 (−0,81, z −1,6)**: el sesgo largo se deshizo. Volumen de futuros
216,92 bn (**+30,60%**) y spot 19,19 bn (**+14,11%**): el rebote llegó con volumen real.
*Para costo propio manda BingX de `estado.md`: **+0,0032% vigente**, anualizado 30 d 5,7%.*

**C6 · Demanda de contado y ETF: el frente que cambió de signo.** **El ETF spot publicó el 08/12 con
+8.820 BTC netos, segunda fila positiva consecutiva y la mayor de la ventana**, con FBTC +6,29 K e
**IBIT en +2,87 K: dejó de drenar**. El contexto sigue en contra pero menos: **6 de los 9 días legibles
son negativos** —la fila 10 está fusionada con el acumulado— y la del 09/12 está sin publicar, con su 0
excluido. Coinbase Premium **−0,02%**, percentil anual de 43,01% a **53,7%**, z +0,15 "Normal", por
encima de su media de 30 días, y **77 días consecutivos en negativo** desde el 22/09.
*El frente que el 04/12 era el único inequívoco quedó dado vuelta: la racha de descuento es el dato
duro, pero el premio está casi plano, el percentil pasó a la mitad superior del rango anual y el flujo
publicó dos días positivos seguidos.*

**C7 · On-chain (dato del 08/12).** Sin cambio de estado: **Addresses in Loss 25,66 M, percentil 100 a
cuatro años y en toda la historia, +79,24% en 30 días**, a −6,52% del máximo del 05/12; su espejo,
**Addresses in Profit 55,14%, percentil 2**, a 3 puntos del piso anual. La red se vació de actividad en
el rebote: Active 664,10 K (**−10,04% en el día**, percentil 25) y New 287,09 K (percentil 22). Las
manos largas siguen comprando —**Accumulation Balance 2,07 M BTC en el techo de su rango anual**— pero
con **1.372 ballenas cayendo −0,87% en 30 días**. Depósitos a exchanges en **percentil 2** contra
retiros en 77. Y la contradicción sigue siendo el dato: **Highly Liquid Supply 4,32 M en percentil 100**
con Supply 1y+ cayendo a 65,71% es distribución al mismo tiempo que la acumulación está en su techo.

**C8 · Independencia de lecturas, y hoy dos frentes se limpiaron.** Los cinco frentes: (1) sentimiento
y RSI, (2) liquidaciones, mapa, funding, OI y long/short, (3) order flow y libro, (4) Coinbase Premium y
ETF, (5) on-chain. El 04/12 los cinco coincidían; el 07/12 cuatro mezclados y uno claro; el 08/12
ninguno limpio. **Hoy el 1 y el 4 se definieron, en direcciones opuestas**: el 1 marca miedo extremo en
los tres índices con el precio +5,85%, y el **4 cambió de signo**. El 2 sigue mezclado, el 3 partido
entre footprint y CVD, y el 5 mantiene su contradicción. **Dos frentes definidos que apuntan al revés y
tres mezclados: sigue sin haber confirmación cruzada**, pero ya no es "ninguno concluyente". DVOL sigue
como propuesta en §10: **DVOL_BTC 75,78, z −0,6, percentil 98 de 252 días** (obs 08/12).

**C9 · Lo que no se puede afirmar hoy.** Las otras tres condiciones del gatillo no dispararon:
liquidaciones de 24 h fuera del top 50, ETF con dos días positivos y no tres, y asimetría del mapa en
67/33, debajo de 80/20. Bloqueados o nulos: **CVD de la vista 4 h** (panel vacío, dato perdido), las
**ventanas "in view" de las tres vistas** (etiqueta degenerada), cambio de 24 h de **Options OI**,
precio del nivel mayor del mapa, muro ask mayor, décima fila diaria de la tabla de ETF, y los totales de
acciones tokenizadas y metales, que son pisos. Nada de esto se estima.

## §3-D. Documentos SEC

Monitor al día: consultado 22:11:16Z, integridad **COMPLETA**, 33/33 empresas, 0 fallos, vigencia hasta
el 10/12 16:11:16Z. Tres presentaciones nuevas, dos de **prioridad ALTA y las dos de NVDA**: un **8-K
con ítem 5.02 (dirección)** y el **10-Q**, aceptados 21:39 y 21:41Z. Más **MSFT, 8-K con ítem 5.07**,
NORMAL. Del histórico de siete días quedan META (5.02, ALTA) y JNJ del 08/12, JPM (5.02, ALTA), LLY y
TSLA del 07/12, y AMZN, NEE, AMT (5.02, ALTA) y TSLA (5.07) del 04/12. El 10-Q de NVDA trae
comparativos XBRL del **mismo filing** —ingresos 115,84 bn contra 57,01 bn, período 27/07 → 25/10—, que
**puede estar reexpresado** y no se cruza con `resultados.md`, que declara `sec_verified=false`. Los
8-K se citan **por sus ítems, no por su contenido**, y **prioridad es orden de lectura, nunca señal**.

## §4. Lectura de paneles

Diez indicadores, extraídos a las 18:20 BA. Se citan los que cambiaron de estado o de frescura.

| Panel | Estado hoy | Cambio contra el acta | Frescura |
|---|---|---|---|
| MRI | SLOWDOWN, score **−42,3** / EMA −43,99, CONF 77,1% | **El score vuelve a romper rango** (−41,8 → −42,3) y la confianza cae de 82,2% a 77,1%. Health 49/100 FRAGILE, amplitud 1/5, `PERSIST 2/2 W CONFIRMED`, ETA a CONTRACTION estable en ~2W con rate RAW −3,68/W. Trigger propio en −50. Su componente de crédito usa OAS 3,55%, dos observaciones atrás | FRESH LIVE · COB 100% |
| Risk Learning | Overall **28,5 ↑ MEJORANDO**, STRESSED confirmado | **Cambio de frescura y es mejora parcial**: de STALE · 1 FUENTE a **MIXTO · 2 FUENTES** (faltan HY e IG OAS en el snapshot 1W). CREDIT de 8,5 a 9,2, **LIQUIDITY de 4,4 a 16** con vector 2W +9,7 MEJORA, TRANSMISSION 100. STRESSED lleva 9 semanas y declara **SIN EPISODIO ACTIVO** | SEMANA WIP |
| NBD | DATOS INSUFICIENTES, cobertura 2/5, coherencia BAJA | **Tercer cambio material en tres sesiones**: mínimos de 52s de 213 a **143** contra 31 máximos; **volumen comprador de 40,65% a 60,86% y pasa a POSITIVO**; McClellan de −19,2 a +15,17, PARCIAL; avances/descensos en SIN DATOS con ratio 1,57; acumulado −2.912,4 | CIERRE CONFIRMADO 09/12 |
| Volatility Analyzer | ELEVATED, **62,4/100**, 1 de 7 en extremo | **Cambio**: el score cae de 67,5 a 62,4 y ACCIONES (64,3) y BONOS (75,4) siguen DECELERANDO. COLA 51,2 acelerando, CRIPTO 97,6 EXTREME, único hotspot. Alerta de desacople solo en COMM | COMPLETE 7/7, data as of 09/12 |
| JPC | **PRESIÓN EN EL TIPO DE CAMBIO**, coherencia ALTA | **Cambio de régimen declarado** desde TENSIÓN CRUZADA: las tasas japonesas dejan de activarse y la tensión queda unilateral en el yen. JGB 30 años **FUERA DE VIGILANCIA** (§2); diferenciales congelados | Cierre usado 08/12, ⚠ AUDIT N/E |

Sin cambio de estado o con cambio menor, en una línea: **CORI** cede su provisional de 44,4% a 41,3%
con el drift de +5,21 a +2,08 puntos y la amplitud interna de 88% a 75% DETERIORATING; el **DXY
Narrator reanuda la ampliación** a +1,47σ, data as of 08/12; el **RRP** avanza a cierre 07/12 con la
atribución congelada; FCI −1,26 percentil 12 y Gold Macro 36/100 BAJISTA, los dos con data anterior.
**Bloqueados por declaración propia: NBD y RRP** — dos de diez, uno menos que el 07 y el 08/12, porque
**Risk Learning salió del bloqueo total**. Las cuatro lecturas del VIX cuentan como una.

## §5. Continuidad

- **Pre-registros 08/12 → 09/12.** "Un segundo cierre de VIXCLS sobre 22 completaría el único gatillo
  con muestra suficiente": **FALLÓ, y a favor** — 21,83 rompió el contador, como el informe dijo que era
  más probable. "El equiponderado y la amplitud como medidores": **ACERTÓ como prueba y por primera vez
  el resultado fue el bueno**. "La duración en la víspera del dot plot": **ACERTÓ al mínimo**, TLT
  +0,86%. "Al tramo largo lo mueve el dot plot": **evaluable y a favor** — el dot plot existió (§2) y el
  10 años cedió 1,10% en metricas. "El software, rotación o beta": **RESUELTO y en contra** — IGV −1,38%
  con XLK +0,83%, así que ayer era beta.
- **Gatillos a una sesión.** El **VIX se apagó: de 1 de 2 a 0 de 2**. El HY **comprimió pero no se
  apagó** y el CCC−BB se alejó de 3 a **5 pb**. Los **mínimos NYSE mejoraron** de 213 a 143 sin cumplir.
  El **volumen comprador cumple por primera vez** (60,86%), pero la conjunta no se activa: participación
  50d sin medir, **novena sesión**. El MOVE sostiene la rama inferior por sexta sesión, el **JGB 30Y
  dejó de estar cruzado** y la curva 10Y−2Y sigue en percentil 0.
- **Tesis.** **T1 crédito: CONFIRMADA, con la primera observación en contra** —comprimió 3 pb, bajo el
  umbral de significancia, y el nivel sigue sobre el gatillo—. **T2 volatilidad: sale de FALLA a
  PARCIAL**: la rama de bonos lleva dos sesiones recompuesta y la de acciones dejó de empeorar, pero la
  métrica exige las dos y la participación sigue sin medirse. **T3 BTC: A FAVOR con el falsador a medio
  cumplir por segunda sesión**. Sin novedad: **T4 INCONCLUSO** en 147 pb, **T5 A FAVOR** en su tercera
  observación.
- **Setups.** Plan A bloqueado para reentrada, y los defensivos no-utilities **volvieron a perder
  contra SPY en absoluto y en relativo: segunda rueda seguida, su invalidación se cumplió** `[§8]`.
  Plan B sin operación nueva; el largo de BTC sigue fuera y su motivo **cambió a medias por segunda
  sesión** `[§9]`. Correcciones al registro: ninguna nueva.

## §6. Semáforo

🔴 **ROJO PROFUNDO**, séptima sesión comprobable (02, 03, 04, 07, 08/12 más hoy; racha total desconocida
por el hueco del 30/11 y 01/12). **Vector ↓ BAJO PRESIÓN, sin cambiar**: hoy es la primera sesión que
apunta en contra y la regla exige dos consecutivas. **Con tablero incompleto**: participación NYSE a 50
y 200 días sin medir, avances/descensos en SIN DATOS, McClellan acumulado sin referencia y RRP con la
atribución congelada — **cuatro frentes no medibles**, uno menos que el 08/12.

| Gatillo | Fuente de gobierno | Lectura (obs) | Estado | Racimos |
|---|---|---|---|---|
| HY > 3,50% ×1 | estado.md (ICE BofA) | **3,60% al 08/12**, −3 pb, z −0,6, pct 97 | **DISPARA 1 de 1** | 4 · n insuficiente |
| HY < 2,80% ×2 | estado.md (ICE BofA) | 3,60% al 08/12 | 0/2, a 80 pb | 5 · n insuficiente |
| CCC−BB > 1.150 pb ×1 | estado.md (ICE BofA) | **1.145 pb al 08/12**, −2 pb | 0/1, **a 5 pb**, se alejó otra vez | 1 · n insuficiente |
| VIX > 22 ×2 | estado.md (VIXCLS) | **21,83 al 08/12**, pct 85; 20,72 provisional hoy | **0 de 2, se apagó** | **13 · único con muestra** |
| UST 10Y > 5,25% ×1 | estado.md (DGS10) | 5,01% al 08/12 | 0/1, a 24 pb | 1 · n insuficiente |
| MOVE < 100 ×2 | metricas / panel | 88,84 | Rama inferior, 6.ª sesión, cayendo | no medido |
| Mínimos NYSE 52s < 100 | panel NBD | 143 | NO CUMPLE, pero mejora | no medido |
| Participación 50d y volumen > 50% | panel NBD | 50d no medible; **volumen 60,86%, cumple** | Conjunta sin activar, 9.ª sesión | no medido |
| USD/JPY en 160–168 | metricas / JPC | 161,120 / 160,746 | En banda | no medido |
| JGB 30Y > 4,00% | estado.md (MOF) | **3,96% al 08/12**, z −1,6 | **Dejó de estar cruzado** | 2 · propuesta retirada |

Las tasas base ahora salen de la **sección 8 de `estado.md`** (§10): `VIX_rojo` pasa a **13 racimos** y
es el único calibrable, con 20d −1,35% contra una base incondicional de +1,05%. Lo que cambiaría el
color: **a rojo simple**, el apagado simultáneo de HY y CCC−BB con observación oficial —hoy el HY se
acercó por primera vez y el CCC−BB se alejó, así que el conjunto **no se movió**—. Dentro del color,
mejoraría con una **segunda sesión de amplitud en alza** y empeoraría si el HY retoma la ampliación.

**Mapa de régimen.** *Crecimiento × inflación:* desaceleración con endurecimiento; el cuadrante propio
y MRI **coinciden**, con la curva 10Y−3M en z −2,3 contra el breakeven en percentil 1. *Liquidez neta:*
LIQ_NETA 5.774,2 bn, z −0,9, percentil 33, obs 02/12 y sin dato nuevo —es semanal—, con NFCI −0,42 y
**STLFSI4 −0,45, z −1,7**, que es alivio de estrés. *Correlación acciones-bonos:* la **sección 7 de
`estado.md` ya la publica** y reemplaza al Anexo B: **ρ20 +0,490 · ρ60 +0,364 · ρ252 −0,081**, última
fecha común 08/12. Con la convención índice contra RENDIMIENTO, positiva = la duración cubre; hoy subió
el índice y bajó el rendimiento, así que **la lectura del día es negativa**, aunque en un día verde eso
favorece a la cartera. Una rueda es una observación, no un régimen.

## §7. Dónde SÍ / dónde NO / foco 24–72 h

**Dónde SÍ.** El equiponderado y la amplitud **como medidores, tercera sesión**: hoy midieron
participación del cuerpo y de que se repita depende el vector. El volumen comprador, que cumple por
primera vez y es la mitad del gatillo conjunto. La duración, que cubrió al mínimo dos ruedas y ahora
tiene el dot plot a favor. Y los cíclicos —XLB, XLI— para ver si el liderazgo es rotación o un día.

**Dónde NO.** Leer la compresión del crédito como apagado: 3 pb con z −0,6 es ruido y el nivel sigue
sobre el umbral. Beta de recuperación en semis o proxies cripto con el crédito en régimen disparado. El
software, que ayer lideró y hoy perdió 1,38% con su sector arriba. Y usar el VIX de hoy como señal de
alivio: el gatillo se apagó, que es un hecho del contador, no del régimen.

**Foco 24–72 h (hora BA).** **Jueves 10/12 10:30, CPI**: consenso 3,7% interanual, 2,9% subyacente,
−0,1% mensual y subyacente mensual 0,2% contra 0,3% anterior, las cuatro de importancia alta
`[calendario]`. Viernes 16:00, Waller, importancia media. Resultados: **Broadcom publicó hoy tras el
cierre, 1,49 T, consenso 3,45 con EPS pendiente** —megacapitalización, se menciona siempre—, más Adobe;
mañana **Costco, 481 B, consenso 4,90 contra 4,34** `[resultados.md]`. La observación de crédito del
09/12 publica mañana y decide si la compresión fue una sesión o una tendencia.

**Escenarios 2–6 semanas.** Se revisan los del 08/12, no se reescriben.

| Escenario | Prob. | Qué lo confirma | Qué haría el semáforo |
|---|---|---|---|
| Desaceleración con rotación y alivios intermitentes | **45%** (desde 40%) | Crédito volviendo a comprimir con observación oficial y amplitud estabilizándose. **Las dos piezas aparecieron hoy por primera vez** | Rojo profundo → rojo simple |
| Alivio ordenado con mayor participación | 10% (sin cambio) | Participación 50d medible y por encima de 50% con crédito en alivio. El volumen ya cumple; la participación sigue sin medirse | Amarillo selectivo |
| Deterioro con propagación desde beta alta hacia crédito | **45%** (desde 50%) | Su mecanismo perdió dos piezas: el VIX se apagó y el crédito comprimió | Rojo profundo con vector ↓ confirmado |

Motivo del cambio, en una línea: el primero gana 5 puntos porque sus dos requisitos —compresión de
crédito con observación oficial y amplitud estabilizándose— se dieron el mismo día por primera vez en
la ventana, y el tercero los cede porque su mecanismo perdió el cruce del VIX y la segunda ampliación.
El segundo no se mueve porque su condición sigue siendo no medible.

## §8. 📘 PLAN A — perfil moderado (uso privado)

Horizonte 3–6 meses. Sigue bloqueado para reentrada, y **hoy se ejecuta una invalidación
pre-registrada**: los defensivos no-utilities perdieron contra SPY en absoluto y en relativo por
**segunda rueda consecutiva** (XLV −0,70% y XLP −0,64% contra SPY +0,05%), la condición escrita el
07/12. La posición se cierra y el producto va a cash hasta tener regla de reentrada escrita.

| Posición | Tamaño | Tesis en una línea | Invalidación | Catalizador |
|---|---|---|---|---|
| Cash | **75%** (desde 60%) | Absorbe el 15% de defensivos por invalidación cumplida, no por vista de mercado | Apagado simultáneo de HY y CCC−BB con observación oficial | Crédito del 09/12, publica mañana |
| Duración (IEF / TLT) | 15% | Cubrió al mínimo dos ruedas seguidas y el dot plot salió a favor del tramo largo | Dos ruedas con bolsa abajo y bonos abajo a la vez | CPI de mañana |
| Equiponderado (RSP) | 10% | **Medidor de amplitud**: hoy midió que el cuerpo sí participó | Que vuelva a no separarse de QQQ en los dos sentidos | Participación NYSE cuando se mida |
| ~~Defensivos no-utilities~~ | **0%** (desde 15%) | **CERRADO por invalidación**: dos ruedas perdiendo contra SPY, como estaba escrito | — | Reentrada sin regla: no vuelve hasta tenerla |

Cash al 75% con el tablero mejorando no es una contradicción: es una regla que se cumplió. El crédito
sigue en régimen disparado, la amplitud mejoró un solo día y la participación lleva nueve sesiones sin
medirse. **Pre-registro de reentrada**, escrito antes de que pase: dos observaciones oficiales de
compresión de crédito, o participación 50d medible sobre 50% junto al volumen comprador.

## §9. 📕 PLAN B — perfil ultra arriesgado (uso privado)

**Sin setup accionable. Tamaño 0% en todo, y el motivo sigue siendo cuantitativo.**

El largo de BTC sigue fuera del listado y no se reargumenta: **su motivo cambió a medias por segunda
sesión** —la segunda fila de ETF en positivo se cumplió (+8.820 BTC el 08/12) y el **CVD spot ejecutado
no**, con 1 h en −21,70 M y la vista de 4 h sin dato, así que hoy ni siquiera es evaluable `[C4, C6]`—.
Si el CVD gira, es un setup nuevo. Con DVOL en percentil 98 de 252 días el stop sigue ancho y el tamaño
para sobrevivir tres stops sale muy chico: esa es la razón del 0%. El carry se abarató otra vez —BingX
vigente **+0,0032%**, anualizado 30 días **5,7%**—. Direccional en acciones tampoco: la decisión y el
dot plot ya pasaron y mañana paga el CPI, información no publicada, así que no hay R/R estimable.

**Condiciones pre-registradas, escritas antes de que pase.** Largo de BTC: CVD spot **ejecutado**
positivo en 1 h y 4 h a la vez **con la vista de 4 h legible**, más una **tercera** fila de ETF
publicada en positivo. Duración: dos cierres con bolsa abajo y rendimiento abajo tras el CPI, con el
breakeven saliendo del percentil 1. Beta de crédito: CCC−BB bajo 900 pb en dos observaciones oficiales.
Gobierno de toda invalidación: `estado.md`; el mapa de liquidación no gobierna ninguna.

## §10. 📊 Datos adicionales que mejorarían este análisis

1. **Observación de crédito del 09/12**, que publica mañana: decide si la compresión fue una sesión o
   una tendencia, y es la única vía a rojo simple.
2. **Participación NYSE a 50 días**: novena sesión sin medir y ahora el **único** bloqueo del gatillo
   conjunto, porque el volumen comprador ya cumple. El gap más antiguo y el más caro.
3. **CVD de 4 h de CoinGlass** (panel vacío) y **décima fila diaria de la tabla de ETF** (fusionada con
   el acumulado): las dos rompen series que §3-C usa.

**Cerrado hoy:** las **secciones 7, 8 y 9 de `estado.md` están implementadas** —correlación
acciones-bonos, tasas base por racimos y revisiones detectadas—, así que el punto 1 del Anexo C queda
cerrado entero y el Anexo B sale de uso para esos tres puntos. Gaps heredados sin cambio: NBD por
cobertura, RRP por atribución, libro de riesgo sin conciliar `[A9]`. **Quedó fuera por tope de
líneas**: la pieza del crudo del tableau —**OVX 37,04, percentil 9%**, tercera sesión con el seguro
abaratándose mientras el Brent físico salta 6,48%—, las escaleras de libro de C4 y los titulares.

**Propuestas de regla pendientes**
- **Actualizar el Anexo B con la sección 9 de `estado.md`**: detectó **326 revisiones** en fechas ya
  existentes, concentradas en `NFCI` y `THREEFYTP10`, contra el "0 revisiones en 149 chequeos" que el
  anexo afirma. Queda desactualizado: se cita la sección 9, no el anexo.
- **`VIX_rojo` pasó a 13 racimos y es calibrable por primera vez**: 20d −1,35% contra una base de
  +1,05% con 39% de negativos. Proponer medir si la diferencia sobrevive a 60 ruedas antes de usarla.
- **Incorporar el paso previo de adjuntar los repositorios a la sesión** antes del disparo por REST:
  sin eso devuelve 403 y los seis sellos quedan ilegibles (§1).
- **Una cifra de X sin confirmar debería quedar "pendiente de publicación" con su fecha esperada, no
  descartarse**: GDPNow y NFIB publicaron hoy dándole la razón a X (§2).
- **Mínimos NYSE 52s: no calibrable, confirmado** (160 → 213 → 143 en tres sesiones). **La asimetría del
  HY sigue sin calibrar**: entrar exige percentil 97, salir el 43.

## §11. Veredicto

Hoy la Fed subió y el tablero mejoró, y eso tampoco es una contradicción. El mercado llegó a la reunión
con la suba enteramente en el precio, así que lo único que quedaba por saber era cuánto más venía
después, y la respuesta fue dos subas en 2027 con el comité unánime. Esa respuesta no era dovish y el
mercado la absorbió sin romperse: el índice cerró plano, el cuerpo del mercado subió y el seguro se
abarató en los dos lados. Lo que se endureció fue la curva, no el crédito ni la volatilidad.

Y ahí está el dato que vale: por primera vez en siete sesiones el deterioro no se amplió, se contrajo.
Los mínimos de 52 semanas bajaron un tercio, el volumen comprador cumplió su umbral por primera vez, el
contador del VIX se apagó y el crédito comprimió. El problema es que cada mejora es pequeña o
incompleta: la compresión del crédito es ruido estadístico, el gatillo del VIX se apaga por apagarse y
no por régimen, y la amplitud mejoró en las dos capas que el panel mide mientras las tres que no mide
siguen en blanco por novena sesión. Un tablero que mejora en lo medible y calla en lo demás no es una
reversión: es la primera sesión de algo que todavía no tiene segunda. En cripto pasó lo mismo en
espejo: la demanda estadounidense publicó dos días de entradas y el premio dejó de descontar mientras
el contado sigue vendiendo en toda ventana legible. Dos frentes definidos apuntando al revés es más
información que cinco mezclados, y ninguno alcanza para un setup.

El plan tuvo que ejecutar hoy una decisión que no eligió. Los defensivos perdieron dos ruedas seguidas
contra el índice, que es la invalidación escrita hace dos sesiones, así que la posición se cerró el
mismo día en que el mercado mejoró. Eso se siente mal y es exactamente lo que vale una regla
pre-registrada: el momento incómodo es cuando deja de ser gratis cumplirla. El cash sube a 75% no
porque el riesgo haya crecido, sino porque la cartera se quedó sin la posición que lo amortiguaba y la
reentrada necesita una condición escrita antes, no un argumento inventado hoy.

---

*v4.0 · sesión del 09/12/2026, post-cierre · 3 de 6 búsquedas web · seis sellos al día y disparados desde la sesión.*
