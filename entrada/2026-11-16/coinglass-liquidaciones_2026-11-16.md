---
schema: 2
doc: liquidaciones
fecha: 2026-11-16
captura_utc_inicio: 2026-11-16T21:52:30Z
captura_utc_fin: 2026-11-16T21:53:14Z
btc_precio: 65344.8
liq_1h_total: 5940000
liq_4h_total: 25770000
liq_4h_long: 14680000
liq_4h_short: 11090000
liq_12h_total: 195710000
liq_24h_total: 291160000
liq_24h_long: 152380000
liq_24h_short: 138770000
liq_24h_long_pct: 52.3
liq_btc_24h: 96920000
liq_eth_24h: 65850000
liq_traders_24h: 81158
liq_orden_mayor_usd: 4150000
liq_orden_mayor_venue: Hyperliquid
liq_exchange_mayor_cuota: Binance
anomalias:
---


"C2 Liquidation Heatmap por precio (https://www.coinglass.com/pro/futures/LiquidationHeatMap): 0 tablas y 1 canvas en el DOM, sin panel de texto. NO EXTRAIBLE. No se transcribio nada."

"C1 tabla 'Exchange Liquidations': el panel abre por defecto en la ventana 4h, no 24h. Las cuotas de mercado por exchange transcritas son de la ventana 4h. La cuota 24h solo esta disponible como el dato agregado 'Largest exchange share: Binance 39.2%'."

"C1 heatmap por activo: el panel abre en 24h y lista 50 activos, pero solo los 13 primeros traen cifra; los 37 restantes aparecen con nombre y sin valor. Transcritos como estan; los sin cifra no son cero."

"btc_precio tomado de B5 a las 21:52:01Z (misma ventana que C1). C1 no expone precio de BTC en su DOM."

# CoinGlass · Bloque C — Liquidaciones

Fecha: 2026-11-16

Hora local (UTC-3): 18:52 – 18:53

Ventana UTC: 21:52:30 – 21:53:14

Metodo: extraccion por JavaScript sobre el DOM. Viewport 1600x1200.

Anomalias: 4 (ver frontmatter). Ningun dato marcado como anomalia se usa como evidencia en la sintesis.

## Sintesis de liquidaciones

$291.16M en 24h, -60.6% respecto del dia anterior. La ventana esta en calma: la actividad de liquidacion se derrumbo mas de la mitad.

El reparto 24h es casi simetrico: long $152.38M (52.3%) contra short $138.77M (47.7%). No hay un lado siendo barrido; se esta purgando apalancamiento en ambas direcciones por igual.

La escalada temporal muestra donde ocurrio: 12h $195.71M contra 4h $25.77M y 1h $5.94M. El 67% del total de 24h se liquido en la ventana de 12h a 4h atras, y desde entonces el mercado esta quieto.

Dentro de la ventana de 12h el sesgo se invierte: short $107.17M contra long $88.54M. Lo que se barrio primero fueron shorts, no longs.

En la ventana de 1h el sesgo es extremo: short $5.14M contra long $798K (86.5% short). El ultimo movimiento, aunque chico, lastimo a vendedores.

Concentracion por activo: BTC $96.92M (64.4% short) y ETH $65.85M (61.4% short) = 56% del total. Los dos majors se liquidaron predominantemente del lado short; el grupo "Other" ($23.24M) fue 76.7% long. El apalancamiento long esta en las colas, no en los majors.

81,158 traders liquidados en 24h. La orden mayor observada fue de $4.15M en Hyperliquid (BTC-USD, short, a $65,234.00) — un short, consistente con el resto del cuadro.

Verificacion aritmetica: las cuatro ventanas cierran exactas (1h 0.798+5.14=5.94 · 4h 14.68+11.09=25.77 · 12h 88.54+107.17=195.71 · 24h 152.38+138.77=291.15 ≈ 291.16). El reparto long 24h 152.38/291.16 = 52.34%, coincide con el 52.3% declarado.

Verificacion cruzada: barra superior de A1 a las 21:36:31 marco $288,356,583; C1 a las 21:52:30 marca $291,157,791. Diferencia +$2.80M = +0.97% en 16 minutos, dentro de la tolerancia del 5%. Sin anomalia.

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations

Captura UTC: 2026-11-16T21:52:30Z

Barra superior: 24h Volume $188,561,733,793 (-3.53%) · Open Interest $109,419,781,311 (+2.31%) · 24h Liquidation $291,157,791 (-60.53%) · 24h Long/Short 50.3%/49.7%

Totales por ventana

| Ventana | Total | Long | Short | Sesgo |
|---|---|---|---|---|
| 1h Rekt | $5.94M | $798.41K | $5.14M | 86.5% short |
| 4h Rekt | $25.77M | $14.68M | $11.09M | 57.0% long |
| 12h Rekt | $195.71M | $88.54M | $107.17M | 54.8% short |
| 24h Rekt | $291.16M | $152.38M | $138.77M | 52.3% long |

Resumen de la pagina (verbatim): "in the past 24 hours, 81.158 traders liquidated. Total liquidations were $291.16M. The largest observed liquidation order was on Hyperliquid - BTC-USD, valued at $4.15M."

Desglose 24h: Long 52.3% · Short 47.7% · Largest exchange share Binance 39.2% · Largest observed order $4.15M (Hyperliquid · BTC-USD · Short · $65,234.00)

Heatmap por activo (ventana 24h)

| Activo | Liquidaciones | Sesgo |
|---|---|---|
| BTC | $96.92M | Short 64.4% |
| ETH | $65.85M | Short 61.4% |
| Other | $23.24M | Long 76.7% |
| SOL | $11.20M | - |
| SOXL | $9.64M | - |
| SNDK | $7.79M | - |
| ZEC | $7.48M | - |
| XYZ:NVDA | $6.26M | - |
| NVDA | $4.27M | - |
| XRP | $3.79M | - |
| LIT | $3.69M | - |
| XYZ:DRAM | $3.19M | - |
| XAU | $3.14M | - |

Activos listados en el heatmap sin cifra servida (no son cero): BLESS, EVAA, XYZ:XYZ100, HYPE, SKHYNIX, XYZ:SKHX, XYZ:SOXL, RARE, XAG, ASTER, XYZ:SP500, DOGE, XYZ:GOOGL, AKE, CL, KORU, 1000PEPE, NEAR, XYZ:NBIS, SPCX, JCT, MU, PARA:TTWO, AIOT, SNXX, UNI, BULLA, SKHY, PEPE, HUMA, SUI, SPACE, INTC, FIL, ENA, SOPH, INJ.

Liquidaciones por exchange — VENTANA 4h (por defecto del panel)

| Exchange | Liquidaciones | Long | Short | Cuota | Sesgo |
|---|---|---|---|---|---|
| All | $25.77M | $14.68M | $11.09M | 100.0% | 57.0% Long |
| Binance | $10.95M | $5.64M | $5.31M | 42.5% | 51.5% Long |
| Hyperliquid | $7.44M | $5.80M | $1.65M | 28.9% | 77.9% Long |
| OKX | $3.60M | $2.11M | $1.48M | 14.0% | 58.8% Long |
| Bybit | $2.01M | $527.57K | $1.49M | 7.8% | 73.8% Short |
| Gate | $715.36K | $284.61K | $430.75K | 2.8% | 60.2% Short |
| Bitget | $571.29K | $264.00K | $307.30K | 2.2% | 53.8% Short |
| Aster | $394.02K | $8.02K | $386.00K | 1.5% | 98.0% Short |
| HTX | $66.39K | $32.43K | $33.96K | 0.3% | 51.1% Short |
| Lighter | $22.29K | $11.49K | $10.80K | 0.1% | 51.5% Long |
| Bitfinex | $0 | - | - | 0.0% | - |

Verificacion: suma de cuotas 4h = 100.1% (42.5+28.9+14.0+7.8+2.8+2.2+1.5+0.3+0.1+0.0), dentro de la tolerancia de 1 punto. Suma de montos = $25.77M, coincide con el total declarado.

Live Liquidations (ventana rodante 30m): $5.19M · 371 ordenes · -$7.76K desde apertura · rango 18:22 – 18:52 (hora local de la pagina). La pagina advierte "30 minutes of data · May be below the market total".

## C2 · Liquidation Heatmap por precio

URL: https://www.coinglass.com/pro/futures/LiquidationHeatMap

Captura UTC: 2026-11-16T21:52:54Z

Diagnostico del DOM: 0 tablas · 1 canvas · 4,682 caracteres de texto (todo navegacion de menu)

Resultado: NO EXTRAIBLE. La intensidad de liquidacion por nivel de precio vive exclusivamente en el canvas. No hay panel de texto, tabla ni cifra en el DOM. Registrado como anomalia; no se transcribio nada.

Variantes listadas en el menu de esa seccion, no probadas en esta corrida: Liquidation Map, Hyperliquid Liquidation Map, Liquidation Heatmap (Model 2), Liquidation Heatmap (Model 3), Liquidation History Heatmap.

## C3 · Top eventos de liquidacion

URL: https://www.coinglass.com/pro/futures/liquidation-events

Captura UTC: 2026-11-16T21:53:14Z

Tabla completa servida: 52 filas. "BTC Amplitude (%)" es la amplitud del rango de BTC ese dia.

| # | Fecha | Liquidaciones | Long | Short | Traders liq. | Amplitud BTC % | Evento |
|---|---|---|---|---|---|---|---|
| 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 4 | 2021-02-21 | $4.10B | $3.69B | $403.31M | 427.14K | 14.88 | Overheated rally correction |
| 5 | 2021-09-06 | $3.65B | $3.33B | $318.16M | 371.77K | 20.62 | El Salvador BTC law launch dump |
| 6 | 2025-09-21 | $3.62B | $2.99B | $626.67M | 448.40K | 3.36 | Over-leveraged longs flushed |
| 7 | 2021-02-22 | $3.15B | $2.43B | $727.04M | 456.25K | 17.30 | Yellen anti-BTC remarks |
| 8 | 2026-08-18 | $2.99B | $248.10M | $2.74B | 175.06K | 9.76 | US Treasury Buybacks + SEC Crypto Reg. Tailwinds |
| 9 | 2021-04-22 | $2.92B | $2.35B | $567.26M | 473.15K | 13.98 | U.S. capital-gains tax hike plan |
| 10 | 2021-04-15 | $2.77B | $1.91B | $854.44M | 544.09K | 6.06 | Turkey crypto-payment ban |
| 11 | 2026-01-30 | $2.56B | $2.41B | $154.70M | 423.65K | 10.38 | Over-leveraged longs flushed |
| 12 | 2021-05-12 | $2.47B | $2.08B | $386.28M | 271.38K | 18.23 | Tesla BTC payment halt |
| 13 | 2021-01-10 | $2.32B | $1.88B | $436.89M | 251.55K | 21.82 | - |
| 14 | 2025-08-13 | $2.12B | $1.68B | $433.33M | 242.09K | 6.12 | - |
| 15 | 2021-03-14 | $2.12B | $1.94B | $178.45M | 182.70K | 10.54 | - |
| 16 | 2021-02-19 | $2.04B | $1.58B | $455.39M | 252.39K | 6.77 | - |
| 17 | 2021-03-23 | $1.98B | $1.75B | $228.74M | 265.53K | 10.24 | - |
| 18 | 2021-04-21 | $1.86B | $1.47B | $390.97M | 282.81K | 6.81 | - |
| 19 | 2021-04-13 | $1.85B | $1.40B | $448.59M | 316.39K | 4.08 | - |
| 20 | 2021-12-03 | $1.84B | $1.44B | $401.60M | 325.34K | 24.25 | - |
| 21 | 2021-01-03 | $1.84B | $1.54B | $294.87M | 138.71K | 18.33 | - |
| 22 | 2021-04-06 | $1.81B | $1.60B | $201.92M | 309.72K | 5.27 | - |
| 23 | 2021-02-14 | $1.79B | $1.59B | $194.00M | 273.86K | 7.71 | - |
| 24 | 2021-05-03 | $1.78B | $1.40B | $383.86M | 202.08K | 8.10 | - |
| 25 | 2025-07-31 | $1.74B | $1.51B | $232.02M | 230.61K | 2.89 | - |
| 26 | 2025-02-02 | $1.72B | $1.25B | $469.55M | 514.16K | 11.60 | - |
| 27 | 2024-12-08 | $1.71B | $1.55B | $154.59M | 569.05K | 7.17 | - |
| 28 | 2021-05-09 | $1.68B | $1.41B | $274.01M | 233.72K | 5.14 | - |
| 29 | 2025-08-24 | $1.67B | $1.35B | $320.49M | 218.71K | 3.88 | - |
| 30 | 2021-01-28 | $1.67B | $881.32M | $784.40M | 276.05K | 21.86 | - |
| 31 | 2021-05-16 | $1.59B | $1.18B | $412.65M | 216.98K | 9.70 | - |
| 32 | 2021-05-22 | $1.49B | $1.08B | $400.30M | 288.13K | 19.14 | - |
| 33 | 2021-01-09 | $1.45B | $1.21B | $245.88M | 140.72K | 7.17 | - |
| 34 | 2021-05-15 | $1.42B | $1.17B | $251.03M | 194.43K | 12.17 | - |
| 35 | 2021-07-25 | $1.39B | $361.71M | $1.03B | 135.66K | 38.01 | - |
| 36 | 2021-03-21 | $1.38B | $1.25B | $134.15M | 191.38K | 8.47 | - |
| 37 | 2021-04-09 | $1.32B | $605.74M | $717.67M | 156.30K | 6.71 | - |
| 38 | 2021-05-20 | $1.31B | $1.01B | $303.49M | 222.55K | 21.90 | - |
| 39 | 2021-02-07 | $1.25B | $338.25M | $911.77M | 119.80K | 20.18 | - |
| 40 | 2021-01-20 | $1.24B | $1.01B | $229.32M | 144.90K | 13.70 | - |
| 41 | 2021-09-19 | $1.23B | $1.11B | $123.21M | 266.06K | 10.32 | - |
| 42 | 2025-09-24 | $1.20B | $1.09B | $107.05M | 266.69K | 4.32 | - |
| 43 | 2025-08-23 | $1.19B | $841.12M | $353.12M | 143.71K | 4.47 | - |
| 44 | 2021-02-25 | $1.19B | $750.54M | $442.63M | 168.47K | 9.21 | - |
| 45 | 2024-03-04 | $1.17B | $879.66M | $291.25M | 319.05K | 14.99 | - |
| 46 | 2022-06-12 | $1.15B | $685.47M | $468.12M | 273.93K | 18.74 | - |
| 47 | 2025-02-24 | $1.15B | $947.97M | $201.89M | 255.44K | 7.08 | - |
| 48 | 2021-04-02 | $1.14B | $986.82M | $153.38M | 187.71K | 5.12 | - |
| 49 | 2021-03-30 | $1.14B | $843.07M | $293.42M | 173.46K | 5.10 | - |
| 50 | 2021-02-09 | $1.12B | $908.31M | $208.38M | 186.62K | 8.18 | - |
| 51 | 2021-04-12 | $1.12B | $397.23M | $719.20M | 153.15K | 6.74 | - |
| 52 | 2024-12-04 | $1.10B | $816.82M | $279.63M | 208.19K | 14.62 | - |

Observacion para la serie historica: solo dos eventos del top 52 son predominantemente short — 2026-08-18 ($2.74B de $2.99B) y 2021-07-25 ($1.03B de $1.39B). El resto son purgas de longs. El dia de hoy, con reparto casi 50/50, no se parece a ninguno de estos eventos: es un dia de calma, no de evento.
