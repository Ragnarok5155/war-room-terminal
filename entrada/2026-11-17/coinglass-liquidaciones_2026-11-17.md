---
schema: 2
doc: liquidaciones
fecha: 2026-11-17
captura_utc_inicio: 2026-11-17T21:41:31Z
captura_utc_fin: 2026-11-17T21:42:36Z
btc_precio: 64390.20
liq_1h_total: 21020000
liq_4h_total: 31480000
liq_4h_long: 6500000
liq_4h_short: 24980000
liq_12h_total: 278690000
liq_24h_total: 362210000
liq_24h_long: 257960000
liq_24h_short: 104240000
liq_24h_long_pct: 71.2
liq_btc_24h: 112620000
liq_eth_24h: 70580000
liq_traders_24h: 94737
liq_orden_mayor_usd: 5180000
liq_orden_mayor_venue: Hyperliquid
liq_exchange_mayor_cuota: Binance
anomalias:
---


"C2 Liquidation Heatmap por precio (https://www.coinglass.com/pro/futures/LiquidationHeatMap): __diag devolvio 0 tablas y 1 canvas, sin cifras en el DOM. NO EXTRAIBLE. Registrado y omitido."

"Verificacion BTC long% del heatmap no computable: el panel por activo expone 112620000 USD y Long 70.1% para BTC, pero no el desglose long/short en USD, asi que no se puede recalcular el cociente. El 70.1% se transcribe tal como vino."

"Liquidaciones 24h: barra superior A1 364038283 (21:36:05Z) vs esta pagina 362206764 (21:41:31Z). Divergencia -0.50%, bajo el umbral del 5%."

"Tabla Exchange Liquidations ventana 4h: total All 31410000 vs 4h Rekt 31480000 del panel Total Liquidations. Divergencia 0.22%, dentro de tolerancia."

"El panel Live Liquidations declara 22 minutos de datos y advierte que puede estar por debajo del total de mercado: no se usa como fuente de totales."

# CoinGlass · Bloque C · Liquidaciones — 2026-11-17

Hora local (UTC-3): 18:41 a 18:42

Ventana UTC de captura: 21:41:31Z a 21:42:36Z

Metodo: extraccion por JavaScript sobre el DOM (sin captura de pantalla ni OCR), viewport 1600x1200

Anomalias: 5 registradas en el frontmatter

## Sintesis de liquidaciones

Las ultimas 24h liquidaron 362.21M USD con 94737 traders afectados, 71.2% del lado long. Es un dia de limpieza de longs, no de shorts.

El daño se concentro en las ventanas medias: 278.69M de los 362.21M (77%) caen en las ultimas 12h, y dentro de esas 12h el 71% fue long (197.70M contra 80.98M).

La inversion es nitida en lo mas reciente: en las ultimas 4h el 79.5% de lo liquidado fue SHORT (24.98M contra 6.50M) y en la ultima hora el 91.3% (19.20M contra 1.82M). El rebote intradia que marca el CVD 15m esta cobrando a los shorts.

Por activo en 24h: BTC 112.62M (Long 70.1%), ETH 70.58M (Long 65.3%), resto 37.40M (Long 79.3%). Las acciones tokenizadas pesan mucho: SOXL 15.96M y SNDK 14.87M superan a SOL (11.33M) y a NVDA (8.28M).

Por venue en 24h, Binance concentra el 42.9% (155.26M) y Hyperliquid el 22.7% (82.08M) con el sesgo long mas extremo (85.6%). En la ventana de 4h Hyperliquid pasa a 97.6% short: su libro es el que gira mas rapido.

La orden mas grande observada en 24h fue 5.18M en Hyperliquid, BTC-USD, lado long, a 63586.00.

Contexto historico: el evento mas grande de la serie sigue siendo 2025-10-10 con 19.16B (16.70B long) y 1.63M de traders. El dia de hoy es dos ordenes de magnitud menor; no es un evento de cola.

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations — captura 2026-11-17T21:41:31Z (ventana 24h por exchange recapturada 21:41:53Z)

Barra superior en esta captura: 24h Volume 201346460086 (+7.06%) · OI 110492740738 (+1.09%) · 24h Liquidation 362206764 (+23.04%) · 24h Long/Short 50.7%/49.3%

### Totales por ventana

| Ventana | Total | Long | Short | Verificacion long+short |
|---|---|---|---|---|
| 1h | 21.02M | 1.82M | 19.20M | 21.02M OK |
| 4h | 31.48M | 6.50M | 24.98M | 31.48M OK |
| 12h | 278.69M | 197.70M | 80.98M | 278.68M OK (0.004%) |
| 24h | 362.21M | 257.96M | 104.24M | 362.20M OK (0.003%) |

Desglose 24h: Long 71.2% / Short 28.8%. Verificacion: 257.96 / 362.21 = 71.22% OK.

Texto del sitio: "in the past 24 hours, 94.737 traders liquidated. Total liquidations were $362.21M. The largest observed liquidation order was on Hyperliquid - BTC-USD, valued at $5.18M."

Largest exchange share (24h): Binance 42.9%

Largest observed order (24h): 5.18M — Hyperliquid · BTC-USD · Long · 63586.00

### Heatmap por activo (ventana 24h)

| Activo | Liquidado | Sesgo |
|---|---|---|
| BTC | 112.62M | Long 70.1% |
| ETH | 70.58M | Long 65.3% |
| Other | 37.40M | Long 79.3% |
| SOXL | 15.96M | - |
| SNDK | 14.87M | - |
| SOL | 11.33M | - |
| ZEC | 8.82M | - |
| NVDA | 8.28M | - |
| XYZ:XYZ100 | 5.66M | - |
| BREV | 5.62M | - |

Activos siguientes del heatmap, sin cifra expuesta en el DOM (orden decreciente tal como los lista la pagina): MU, XRP, XAU, XYZ:BABA, XYZ:SOXL, KORU, XYZ:NVDA, BLESS, SNXX, SKHYNIX, XYZ:SKHX, HYPE, XYZ:MU, XYZ:SNDK, DOGE, NEAR, LIT, 1000PEPE, EVAA, XYZ:SP500, FIL, PENGU, INJ, SOXS, SKHY, XYZ:DRAM, CRCL, QQQ, XYZ:GOOGL, PUMP, IO:NVDA, MMT, INTC, SPY, HUMA, ENA, XYZ:CXMT, SPCX, GOOGL, XAG.

### Liquidaciones por exchange, ventana 24h

| Exchange | Liquidaciones | Long | Short | Cuota | Sesgo |
|---|---|---|---|---|---|
| All | 362.21M | 257.96M | 104.24M | 100.0% | Long 71.2% |
| Binance | 155.26M | 106.62M | 48.64M | 42.9% | Long 68.7% |
| Hyperliquid | 82.08M | 70.26M | 11.82M | 22.7% | Long 85.6% |
| OKX | 48.60M | 31.35M | 17.25M | 13.4% | Long 64.5% |
| Bybit | 32.12M | 20.79M | 11.34M | 8.9% | Long 64.7% |
| Gate | 22.83M | 16.20M | 6.63M | 6.3% | Long 71.0% |
| Bitget | 13.84M | 9.53M | 4.31M | 3.8% | Long 68.9% |
| HTX | 3.74M | 984.94K | 2.75M | 1.0% | Short 73.7% |
| Aster | 2.81M | 1.64M | 1.17M | 0.8% | Long 58.3% |
| Lighter | 895.78K | 567.01K | 328.76K | 0.2% | Long 63.3% |
| Bitfinex | 22.01K | 18.70K | 3.31K | 0.0% | Long 85.0% |

Verificacion: suma por exchange 362.20M vs 362.21M declarado (0.003%). Suma de cuotas 100.0%.

### Liquidaciones por exchange, ventana 4h

| Exchange | Liquidaciones | Long | Short | Cuota | Sesgo |
|---|---|---|---|---|---|
| All | 31.41M | 6.44M | 24.98M | 100.0% | Short 79.5% |
| Binance | 13.76M | 3.08M | 10.68M | 43.8% | Short 77.6% |
| Hyperliquid | 4.79M | 115.92K | 4.68M | 15.3% | Short 97.6% |
| OKX | 4.76M | 1.64M | 3.12M | 15.2% | Short 65.5% |
| Bybit | 3.49M | 664.88K | 2.82M | 11.1% | Short 80.9% |
| Gate | 2.60M | 505.97K | 2.09M | 8.3% | Short 80.5% |
| Bitget | 1.31M | 240.51K | 1.07M | 4.2% | Short 81.7% |
| Aster | 341.95K | 17.71K | 324.24K | 1.1% | Short 94.8% |
| HTX | 206.14K | 164.64K | 41.50K | 0.7% | Long 79.9% |
| Lighter | 158.14K | 1.42K | 156.72K | 0.5% | Short 99.1% |
| Bitfinex | 0 | - | - | 0.0% | - |

Verificacion: suma por exchange 31.42M vs 31.41M declarado. Cuotas suman 100.2% (dentro de 1 punto).

### Flujo en vivo (referencia, no fuente de totales)

Panel "Liquidation data · 30m": 16.84M en 1003 ordenes, 22 minutos de datos, ventana 18:11 a 18:41 (hora local del sitio). Ordenes recientes: BREVUSDT short 1.84K · UNIUSDT long 1.32K · SNDK-USDT-SWAP long 5.98K · SOXLUSDT long 42.66K · SOLUSDC long 8.31K · XAU_USDT long 49.98K · BTCUSDT long 2.38K a 64390.20.

## C2 · Liquidation Heatmap por precio

URL: https://www.coinglass.com/pro/futures/LiquidationHeatMap — captura 2026-11-17T21:42:11Z

NO EXTRAIBLE. __diag() devolvio 0 tablas, 1 canvas y 4684 caracteres de texto que corresponden al menu lateral de categorias. La pagina no expone cifras de niveles de liquidacion en el DOM. Queda registrado en anomalias.

## C3 · Top eventos de liquidacion

URL: https://www.coinglass.com/pro/futures/liquidation-events — captura 2026-11-17T21:42:36Z

| # | Fecha | Liquidaciones | Long | Short | Traders | Amplitud BTC (%) | Evento |
|---|---|---|---|---|---|---|---|
| 1 | 2025-10-10 | 19.16B | 16.70B | 2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 2 | 2021-04-17 | 9.94B | 9.03B | 911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 3 | 2021-05-18 | 9.01B | 7.87B | 1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 4 | 2021-02-21 | 4.10B | 3.69B | 403.31M | 427.14K | 14.88 | Overheated rally correction |
| 5 | 2021-09-06 | 3.65B | 3.33B | 318.16M | 371.77K | 20.62 | El Salvador BTC law launch dump |
| 6 | 2025-09-21 | 3.62B | 2.99B | 626.67M | 448.40K | 3.36 | Over-leveraged longs flushed |
| 7 | 2021-02-22 | 3.15B | 2.43B | 727.04M | 456.25K | 17.3 | Yellen anti-BTC remarks |
| 8 | 2026-08-18 | 2.99B | 248.10M | 2.74B | 175.06K | 9.76 | US Treasury Buybacks + SEC Crypto Reg. Tailwinds |
| 9 | 2021-04-22 | 2.92B | 2.35B | 567.26M | 473.15K | 13.98 | U.S. capital-gains tax hike plan |
| 10 | 2021-04-15 | 2.77B | 1.91B | 854.44M | 544.09K | 6.06 | Turkey crypto-payment ban |
| 11 | 2026-01-30 | 2.56B | 2.41B | 154.70M | 423.65K | 10.38 | Over-leveraged longs flushed |
| 12 | 2021-05-12 | 2.47B | 2.08B | 386.28M | 271.38K | 18.23 | Tesla BTC payment halt |
| 13 | 2021-01-10 | 2.32B | 1.88B | 436.89M | 251.55K | 21.82 | - |
| 14 | 2025-08-13 | 2.12B | 1.68B | 433.33M | 242.09K | 6.12 | - |
| 15 | 2021-03-14 | 2.12B | 1.94B | 178.45M | 182.70K | 10.54 | - |
| 16 | 2021-02-19 | 2.04B | 1.58B | 455.39M | 252.39K | 6.77 | - |
| 17 | 2021-03-23 | 1.98B | 1.75B | 228.74M | 265.53K | 10.24 | - |
| 18 | 2021-04-21 | 1.86B | 1.47B | 390.97M | 282.81K | 6.81 | - |
| 19 | 2021-04-13 | 1.85B | 1.40B | 448.59M | 316.39K | 4.08 | - |
| 20 | 2021-12-03 | 1.84B | 1.44B | 401.60M | 325.34K | 24.25 | - |
| 21 | 2021-01-03 | 1.84B | 1.54B | 294.87M | 138.71K | 18.33 | - |
| 22 | 2021-04-06 | 1.81B | 1.60B | 201.92M | 309.72K | 5.27 | - |
| 23 | 2021-02-14 | 1.79B | 1.59B | 194.00M | 273.86K | 7.71 | - |
| 24 | 2021-05-03 | 1.78B | 1.40B | 383.86M | 202.08K | 8.1 | - |
| 25 | 2025-07-31 | 1.74B | 1.51B | 232.02M | 230.61K | 2.89 | - |
| 26 | 2025-02-02 | 1.72B | 1.25B | 469.55M | 514.16K | 11.6 | - |
| 27 | 2024-12-08 | 1.71B | 1.55B | 154.59M | 569.05K | 7.17 | - |
| 28 | 2021-05-09 | 1.68B | 1.41B | 274.01M | 233.72K | 5.14 | - |
| 29 | 2025-08-24 | 1.67B | 1.35B | 320.49M | 218.71K | 3.88 | - |
| 30 | 2021-01-28 | 1.67B | 881.32M | 784.40M | 276.05K | 21.86 | - |
| 31 | 2021-05-16 | 1.59B | 1.18B | 412.65M | 216.98K | 9.7 | - |
| 32 | 2021-05-22 | 1.49B | 1.08B | 400.30M | 288.13K | 19.14 | - |
| 33 | 2021-01-09 | 1.45B | 1.21B | 245.88M | 140.72K | 7.17 | - |
| 34 | 2021-05-15 | 1.42B | 1.17B | 251.03M | 194.43K | 12.17 | - |
| 35 | 2021-07-25 | 1.39B | 361.71M | 1.03B | 135.66K | 38.01 | - |
| 36 | 2021-03-21 | 1.38B | 1.25B | 134.15M | 191.38K | 8.47 | - |
| 37 | 2021-04-09 | 1.32B | 605.74M | 717.67M | 156.30K | 6.71 | - |
| 38 | 2021-05-20 | 1.31B | 1.01B | 303.49M | 222.55K | 21.9 | - |
| 39 | 2021-02-07 | 1.25B | 338.25M | 911.77M | 119.80K | 20.18 | - |
| 40 | 2021-01-20 | 1.24B | 1.01B | 229.32M | 144.90K | 13.7 | - |
| 41 | 2021-09-19 | 1.23B | 1.11B | 123.21M | 266.06K | 10.32 | - |
| 42 | 2025-09-24 | 1.20B | 1.09B | 107.05M | 266.69K | 4.32 | - |
| 43 | 2025-08-23 | 1.19B | 841.12M | 353.12M | 143.71K | 4.47 | - |
| 44 | 2021-02-25 | 1.19B | 750.54M | 442.63M | 168.47K | 9.21 | - |
| 45 | 2024-03-04 | 1.17B | 879.66M | 291.25M | 319.05K | 14.99 | - |
| 46 | 2022-06-12 | 1.15B | 685.47M | 468.12M | 273.93K | 18.74 | - |
| 47 | 2025-02-24 | 1.15B | 947.97M | 201.89M | 255.44K | 7.08 | - |
| 48 | 2021-04-02 | 1.14B | 986.82M | 153.38M | 187.71K | 5.12 | - |
| 49 | 2021-03-30 | 1.14B | 843.07M | 293.42M | 173.46K | 5.1 | - |
| 50 | 2021-02-09 | 1.12B | 908.31M | 208.38M | - | - | - |

Nota: la fila 50 quedo cortada en la lectura (faltan traders y amplitud). El ranking continua mas alla del puesto 50 en la pagina; se transcribieron los primeros 50.
