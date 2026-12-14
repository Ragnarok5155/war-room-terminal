---
schema: 2
doc: liquidaciones
fecha: 2026-11-19
captura_utc_inicio: 2026-11-19T21:40:55Z
captura_utc_fin: 2026-11-19T21:41:47Z
btc_precio: 61481.9
liq_1h_total: 126680000
liq_4h_total: 205990000
liq_4h_long: 196530000
liq_4h_short: 9460000
liq_12h_total: 426160000
liq_24h_total: 531450000
liq_24h_long: 418750000
liq_24h_short: 112700000
liq_24h_long_pct: 78.8
liq_btc_24h: 186820000
liq_eth_24h: 80440000
liq_traders_24h: 112576
liq_orden_mayor_usd: 9260000
liq_orden_mayor_venue: "Bybit · BTCUSD · Long · 61589.10"
liq_exchange_mayor_cuota: "Binance 41.1 (24h)"
anomalias:
---


"C1: la tabla 'Top 10 Liquidation Events' de /liquidations vino con cabecera y sin ninguna fila de datos tras dos lecturas. Los datos de eventos historicos se tomaron de C3, que es su pagina propia."

"C1: la tabla 'Exchange Liquidations' carga por defecto la ventana de 4h, no de 24h. Las cuotas por exchange transcritas abajo son de 4h. La cuota de 24h disponible es solo la del panel de resumen: Binance 41.1%."

"C1: el panel declara '112.576 traders liquidated' usando el punto como separador de miles segun convencion europea. Se registra como 112576 traders."

"C1: el heatmap por activo muestra unos 50 tickers pero solo los primeros 17 traen cifra en el DOM; el resto virtualiza sin valor. Entre los sin cifra estan CRCL, MU, SPY y QQQ. Parcial."

"C2: /pro/futures/LiquidationHeatMap redirige a /LiquidationHeatMap/BTC y devuelve 0 tablas con 3 canvas, pero SI expone un panel de texto con niveles clave y resumen de mercado. Ese panel se transcribio. El heatmap grafico en si no es extraible."

"C2: el campo 'Liquidated in 24h' del panel de resumen requiere sesion ('Sign in') y devuelve '— / —' para el desglose long/short. No se capturo."

# CoinGlass · Liquidaciones · 2026-11-19

Hora local (UTC-3): 18:40 – 18:41

Ventana UTC de captura: 21:40:55 – 21:41:47

Metodo: extraccion por JavaScript sobre el DOM, viewport 1600x1200. Sin OCR ni captura de pantalla.

Anomalias: 6 registradas en el frontmatter. Ningun dato marcado como anomalia se usa como evidencia abajo.

## Sintesis de liquidaciones

531,45M USD liquidados en 24h, de los cuales 418,75M son longs: 78,8% del total. Es una purga de posiciones compradas, no un movimiento de dos lados.

El sesgo se vuelve mas extremo cuanto mas corta la ventana: 1h 97,8% long (123,88M de 126,68M), 4h 95,4%, 12h 85,9%, 24h 78,8%. La presion se aceleró en la ultima hora.

La hora mas reciente concentra 126,68M, el 23,8% del total de 24h. Con un reparto uniforme serian 22,1M por hora: el ritmo actual es casi 6 veces el promedio.

BTC aporta 186,82M (78,9% long) y ETH 80,44M (73,1% long). Entre ambos, el 50,3% del total.

La aritmetica cierra en las cuatro ventanas: 123,88+2,80=126,68; 196,53+9,46=205,99; 366,09+60,07=426,16; 418,75+112,70=531,45. El long% de BTC verifica: 147,45/186,82 = 78,93% contra 78,9% declarado.

Verificacion cruzada con A1: la barra superior marco 527.768.319 a las 21:36 y C1 marca 531.452.175 a las 21:40. Diferencia de 3,68M en 4 minutos, +0,70%, por debajo del umbral de 5%.

La orden mas grande observada en 24h fue de 9,26M en Bybit BTCUSD, lado long, a 61.589,10 — es decir a precio practicamente actual, no en una mecha lejana.

Entre los activos no cripto, XAG y XAU suman 49,99M de liquidaciones en 24h y SOXL 20,31M: el stress no es exclusivo de cripto. El dato de SOXL destaca por el salto de 12h a 24h, concentrado en la ventana de 12h.

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations

Captura: 2026-11-19T21:40:55Z – 21:41:06Z

Barra superior en esta pagina: 24h Volume $219,120,009,005 (+15.73%) · OI $108,604,550,825 (-1.70%) · 24h Liquidation $531,452,175 (+29.98%) · 24h Long/Short 50.63%/49.37%

### Totales por ventana

| Ventana | Total | Long | Short | Long% |
|---|---|---|---|---|
| 1h Rekt | $126.68M | $123.88M | $2.80M | 97.79% |
| 4h Rekt | $205.99M | $196.53M | $9.46M | 95.41% |
| 12h Rekt | $426.16M | $366.09M | $60.07M | 85.90% |
| 24h Rekt | $531.45M | $418.75M | $112.70M | 78.79% |

Las cuatro ventanas verifican long + short = total.

### Resumen declarado por la pagina

112576 traders liquidados en 24h. Total 531,45M USD.

Desglose 24h: Long 78.8% · Short 21.2%.

Mayor cuota por exchange (24h): Binance 41.1%.

Mayor orden observada (24h): $9.26M · Bybit · BTCUSD · Long · $61,589.10.

### Heatmap por activo (ventana 24h, solo los que traen cifra en el DOM)

| Activo | Liquidaciones 24h | Sesgo |
|---|---|---|
| BTC | $186.82M | Long 78.9% |
| ETH | $80.44M | Long 73.1% |
| Other | $47.77M | Long 79.0% |
| XAU | $30.93M | - |
| SOXL | $20.31M | - |
| XAG | $20.07M | - |
| SNDK | $12.58M | - |
| NVDA | $12.07M | - |
| SOL | $11.16M | - |
| XYZ:SP500 | $8.30M | - |
| XYZ:ANT | $8.01M | - |
| ANT | $7.92M | - |
| ZEC | $7.34M | - |
| XYZ:NVDA | $7.06M | - |
| MMT | $5.31M | - |
| XRP | $4.78M | - |
| XYZ:SOXL | $4.68M | - |

Tickers presentes en el heatmap sin cifra en el DOM: MU, XYZ:GOLD, XYZ:SILVER, NEAR, XYZ:XYZ100, XAUT, IO:NVDA, SPCX, PIEVERSE, XYZ:CRCL, GOOGL, EVAA, QQQ, HYPE, XYZ:NBIS, KORU, DOGE, XYZ:GOOGL, CRCL, 1000PEPE, CL, PAXG, SKHY, XYZ:SPCX, SPY, FIL, IO:ANTH, SKY, ANTHROPIC, SOXS, ICNT, IRYS, PEPE.

### Liquidaciones por exchange — ventana 4h (la que carga por defecto)

| Exchange | Liquidaciones | Long | Short | Cuota | Sesgo |
|---|---|---|---|---|---|
| All | $205.99M | $196.53M | $9.46M | 100.0% | 95.4% Long |
| Binance | $83.66M | $80.42M | $3.24M | 40.6% | 96.1% Long |
| Hyperliquid | $45.39M | $44.30M | $1.09M | 22.0% | 97.6% Long |
| Bybit | $24.74M | $24.16M | $573.35K | 12.0% | 97.7% Long |
| Gate | $24.71M | $24.11M | $596.11K | 12.0% | 97.6% Long |
| OKX | $15.67M | $14.32M | $1.34M | 7.6% | 91.4% Long |
| Bitget | $7.34M | $6.59M | $748.16K | 3.6% | 89.8% Long |
| HTX | $1.85M | $185.63K | $1.67M | 0.9% | 90.0% Short |
| Aster | $1.33M | $1.25M | $76.49K | 0.6% | 94.2% Long |
| Lighter | $1.05M | $918.59K | $129.50K | 0.5% | 87.6% Long |
| Bitfinex | $272.98K | $272.98K | $0 | 0.1% | 100.0% Long |

Suma de cuotas: 100.0%. Suma de valores: 205.99M, igual al total declarado.

### Tabla por activo y ventana

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $61481.9 | -1.40% | $34.60M | $1.03M | $79.37M | $2.57M | $124.95M | $16.80M | $147.45M | $39.37M |
| 2 | ETH | $1738.29 | -1.48% | $20.21M | $625.78K | $25.38M | $2.03M | $55.05M | $12.10M | $58.80M | $21.65M |
| 3 | SOL | $72.07 | -1.34% | $1.21M | $29.46K | $2.22M | $386.02K | $5.93M | $1.82M | $6.75M | $4.41M |
| 4 | HYPE | $66.128 | -0.72% | $133.99K | $15.07K | $403.68K | $221.16K | $981.31K | $379.96K | $1.25M | $452.59K |
| 5 | XAU | $3632.62 | -2.64% | $15.33M | $325.82K | $16.66M | $424.83K | $23.49M | $1.26M | $29.17M | $1.76M |
| 6 | XRP | $0.9538 | -1.65% | $503.32K | $5.13K | $1.01M | $59.37K | $2.68M | $559.14K | $3.93M | $846.38K |
| 7 | ZEC | $882.67 | -3.39% | $1.02M | $18.57K | $2.41M | $88.67K | $4.48M | $616.86K | $5.55M | $1.79M |
| 8 | NVDA | $144.95 | -3.78% | $5.77M | $2.02K | $7.36M | $2.20K | $11.35M | $292.95K | $11.74M | $330.50K |
| 9 | BNB | $576.89 | -0.14% | $218.76K | $3.28K | $297.42K | $7.57K | $516.94K | $33.76K | $548.81K | $105.10K |
| 10 | SOXL | $44.07 | -10.18% | $2.16M | $6.88K | $3.20M | $227.07K | $15.59M | $3.15M | $15.94M | $4.37M |
| 11 | SPCX | $137.04 | -4.39% | $79.72K | $11.05K | $272.27K | $11.05K | $1.73M | $78.69K | $1.80M | $137.08K |
| 12 | DOGE | $0.05751 | -1.91% | $502.91K | $2.32K | $724.40K | $9.11K | $1.26M | $94.38K | $1.49M | $170.90K |
| 13 | NEAR | $3.184 | -2.90% | $473.63K | $159.10 | $661.36K | $5.03K | $1.12M | $47.79K | $1.46M | $690.30K |
| 14 | MU | $680.71 | -3.24% | $1.02M | $0 | $1.29M | $19.16K | $2.55M | $460.73K | $2.58M | $610.07K |
| 15 | XAUT | $3620.99 | -2.64% | $888.27K | $917.30 | $907.17K | $942.88 | $1.71M | $3.94K | $1.98M | $29.89K |
| 16 | SNDK | $745.7 | -3.83% | $2.24M | $28.66K | $2.97M | $52.56K | $8.34M | $2.81M | $8.95M | $3.63M |
| 17 | ANT | $92.38 | -7.39% | $384.41K | $20.22K | $1.30M | $498.44K | $5.51M | $2.25M | $5.52M | $2.40M |
| 18 | XAG | $43.11 | -4.56% | $14.79M | $67.53K | $15.22M | $67.60K | $18.36M | $135.99K | $19.82M | $252.69K |
| 19 | GOOGL | $273.07 | -3.55% | $546.65K | $448.07 | $1.40M | $2.79K | $1.77M | $9.14K | $1.77M | $14.88K |
| 20 | SKHYNIX | $826.85 | -1.12% | $288.36K | $8.31K | $324.04K | $8.31K | $460.62K | $40.32K | $488.96K | $197.32K |

### Live liquidations (ventana de 30m, al momento de captura)

$16.64M · 1051 ordenes · +$434.16K desde la apertura del panel · 25 minutos de datos (puede estar por debajo del total de mercado).

| Par | Lado | Precio | Monto | Hora |
|---|---|---|---|---|
| ETH-USDT | Short | $1,733.13 | $1.21K | 19/11 18:40:50 |
| SPCXUSDT | Long | $137.00 | $49.91K | 19/11 18:40:49 |
| SNDKUSDT | Long | $745.63 | $8.54K | 19/11 18:40:49 |
| SOXLUSDT_UMCBL | Long | $43.5891 | $23.39K | 19/11 18:40:49 |
| SOXLUSDT | Long | $43.959 | $40.12K | 19/11 18:40:48 |
| ETHUSDT | Long | $1,737.51 | $1.54K | 19/11 18:40:46 |
| SNDKUSDT | Long | $745.46 | $1.17K | 19/11 18:40:44 |

## C2 · Liquidation Heatmap por precio

URL solicitada: https://www.coinglass.com/pro/futures/LiquidationHeatMap

URL final tras redireccion: https://www.coinglass.com/LiquidationHeatMap/BTC

Captura: 2026-11-19T21:41:26Z – 21:41:30Z

Diagnostico: 0 tablas, 3 canvas. El heatmap grafico no es extraible; el panel de texto adjunto si lo es y se transcribe completo.

Instrumento: Binance BTCUSDT · Model 1 · rango 24 hour · actualizado 18:41

Escala de intensidad: >= 0% (0) hasta <= 100% (32.5M)

### Niveles clave de liquidacion — por encima del precio (liquidaciones de shorts)

| Precio | Monto | Distancia |
|---|---|---|
| 64,432 | 27.6M | +4.65% |
| 63,013 | 40.3M | +2.35% |
| 62,750 | 27.7M | +1.92% |
| 62,224 | 28.8M | +1.07% |

### Niveles clave de liquidacion — por debajo del precio (liquidaciones de longs)

| Precio | Monto | Distancia |
|---|---|---|
| 61,225 | 28.4M | -0.56% |
| 60,963 | 22.1M | -0.98% |
| 60,384 | 9.5M | -1.92% |
| 59,964 | 12.3M | -2.60% |

### Market overview del panel

| Campo | Valor |
|---|---|
| Open liquidation levels (total) | 902.0M |
| Longs (below price) | 240.0M · 27% |
| Shorts (above price) | 662.0M · 73% |
| Liquidated in 24h | requiere sesion ("Sign in") |
| de los cuales longs / shorts | — / — (no disponible sin sesion) |
| Largest single level | 49.2M |
| Price step / column period | 52.57 / 5m |

Nota de lectura: 240.0M + 662.0M = 902.0M, igual al total declarado. Los porcentajes 27% y 73% verifican.

## C3 · Top eventos de liquidacion

URL: https://www.coinglass.com/pro/futures/liquidation-events

Captura: 2026-11-19T21:41:47Z

| # | Fecha | Liquidaciones | Long | Short | Traders liq. | Amplitud BTC (%) | Evento |
|---|---|---|---|---|---|---|---|
| 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 4 | 2021-02-21 | $4.10B | $3.69B | $403.31M | 427.14K | 14.88 | Overheated rally correction |
| 5 | 2021-09-06 | $3.65B | $3.33B | $318.16M | 371.77K | 20.62 | El Salvador BTC law launch dump |
| 6 | 2025-09-21 | $3.62B | $2.99B | $626.67M | 448.40K | 3.36 | Over-leveraged longs flushed |
| 7 | 2021-02-22 | $3.15B | $2.43B | $727.04M | 456.25K | 17.3 | Yellen anti-BTC remarks |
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
| 24 | 2021-05-03 | $1.78B | $1.40B | $383.86M | 202.08K | 8.1 | - |
| 25 | 2025-07-31 | $1.74B | $1.51B | $232.02M | 230.61K | 2.89 | - |
| 26 | 2025-02-02 | $1.72B | $1.25B | $469.55M | 514.16K | 11.6 | - |
| 27 | 2024-12-08 | $1.71B | $1.55B | $154.59M | 569.05K | 7.17 | - |
| 28 | 2021-05-09 | $1.68B | $1.41B | $274.01M | 233.72K | 5.14 | - |
| 29 | 2025-08-24 | $1.67B | $1.35B | $320.49M | 218.71K | 3.88 | - |
| 30 | 2021-01-28 | $1.67B | $881.32M | $784.40M | 276.05K | 21.86 | - |
| 31 | 2021-05-16 | $1.59B | $1.18B | $412.65M | 216.98K | 9.7 | - |
| 32 | 2021-05-22 | $1.49B | $1.08B | $400.30M | 288.13K | 19.14 | - |
| 33 | 2021-01-09 | $1.45B | $1.21B | $245.88M | 140.72K | 7.17 | - |
| 34 | 2021-05-15 | $1.42B | $1.17B | $251.03M | 194.43K | 12.17 | - |
| 35 | 2021-07-25 | $1.39B | $361.71M | $1.03B | 135.66K | 38.01 | - |
| 36 | 2021-03-21 | $1.38B | $1.25B | $134.15M | 191.38K | 8.47 | - |
| 37 | 2021-04-09 | $1.32B | $605.74M | $717.67M | 156.30K | 6.71 | - |
| 38 | 2021-05-20 | $1.31B | $1.01B | $303.49M | 222.55K | 21.9 | - |
| 39 | 2021-02-07 | $1.25B | $338.25M | $911.77M | 119.80K | 20.18 | - |
| 40 | 2021-01-20 | $1.24B | $1.01B | $229.32M | 144.90K | 13.7 | - |
| 41 | 2021-09-19 | $1.23B | $1.11B | $123.21M | 266.06K | 10.32 | - |
| 42 | 2025-09-24 | $1.20B | $1.09B | $107.05M | 266.69K | 4.32 | - |
| 43 | 2025-08-23 | $1.19B | $841.12M | $353.12M | 143.71K | 4.47 | - |
| 44 | 2021-02-25 | $1.19B | $750.54M | $442.63M | 168.47K | 9.21 | - |
| 45 | 2024-03-04 | $1.17B | $879.66M | $291.25M | 319.05K | 14.99 | - |
| 46 | 2022-06-12 | $1.15B | $685.47M | $468.12M | 273.93K | 18.74 | - |
| 47 | 2025-02-24 | $1.15B | $947.97M | $201.89M | 255.44K | 7.08 | - |
| 48 | 2021-04-02 | $1.14B | $986.82M | $153.38M | 187.71K | 5.12 | - |
| 49 | 2021-03-30 | $1.14B | $843.07M | $293.42M | 173.46K | 5.1 | - |
| 50 | 2021-02-09 | $1.12B | $908.31M | $208.38M | - | - | - |

Contexto para la corrida de hoy: los 531,45M de 24h no entran al top 50 historico, cuyo piso esta en 1,12B. Es un dia de purga de longs, no un evento de liquidacion sistemico.
