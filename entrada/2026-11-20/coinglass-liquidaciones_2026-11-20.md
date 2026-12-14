---
schema: 2
doc: liquidaciones
fecha: 2026-11-20
captura_utc_inicio: 2026-11-20T21:42:03Z
captura_utc_fin: 2026-11-20T21:43:10Z
btc_precio: 59095.9
liq_1h_total: 41360000
liq_4h_total: 567290000
liq_4h_long: 528170000
liq_4h_short: 39120000
liq_12h_total: 1610000000
liq_24h_total: 1895868433
liq_24h_long: 1740000000
liq_24h_short: 159670000
liq_24h_long_pct: 91.6
liq_btc_24h: 727100000
liq_eth_24h: 427260000
liq_traders_24h: 291851
liq_orden_mayor_usd: 51710000
liq_orden_mayor_venue: Binance
liq_exchange_mayor_cuota: Binance
anomalias:
---


"C1: el panel 'Top 10 Liquidation Events' de esta pagina devolvio la cabecera (Rank, Time, Liquidations, Event) sin filas en dos lecturas. El ranking si se obtuvo completo en C3, que es su pagina propia."

"C1 Exchange Liquidations: la tabla se sirve con la ventana 4h seleccionada por defecto y sus cifras se movieron entre las dos lecturas (All 567,29 M a 21:42:03 y 571,29 M a 21:42:22), coherente con un panel en vivo. Se transcriben ambas lecturas con su hora."

"C1: el desglose long/short por activo de la tabla por ventana da, para BTC en 1h, 1,33 M long y 1,33 M short, mientras el panel 'Total Liquidations' de la misma pagina reporta 2,96 M de BTC en la ventana de 1h segun A1. Las ventanas de 1h se refrescan por minuto y las dos lecturas estan separadas por 6 minutos; no se usa el dato de 1h por activo como evidencia."

"C2 Liquidation Heatmap: el campo 'Liquidated in 24h' y su desglose long/short requieren inicio de sesion y devuelven 'Sign in' y guiones. No disponible."

"C1 Live Liquidations: el panel en vivo cubre solo los ultimos 30 minutos y el propio sitio advierte que puede estar por debajo del total de mercado. No se usa para agregados."

# CoinGlass · Liquidaciones · 2026-11-20

Fecha: 2026-11-20

Hora local (UTC-3): 18:42 – 18:43

Ventana UTC: 21:42:03Z – 21:43:10Z

Metodo: extraccion por JavaScript sobre el DOM (sin captura de pantalla ni OCR), viewport 1600x1200, navegador integrado.

Anomalias: 5 registradas en el frontmatter (Top 10 vacio en C1 y obtenido en C3; panel de exchanges en vivo con dos lecturas; desglose BTC de 1h no concluyente; campo de 24h del heatmap tras login; panel en vivo de 30 min).

## Sintesis de liquidaciones

1,90 B USD liquidados en 24 h, +251% contra el dia anterior, con 291.851 cuentas liquidadas. Es una purga, no un ajuste.

El 91,6% del total de 24 h fueron largos (1,74 B contra 159,67 M de cortos). En la ventana de 4 h la proporcion es todavia mas extrema: 93,1% largos.

La aceleracion esta hacia atras, no hacia adelante: 1,61 B en 12 h, 567 M en 4 h y solo 41,36 M en la ultima hora. El grueso del dano ya ocurrio.

BTC concentro 727,10 M (91,9% largos) y ETH 427,26 M (87,5% largos); juntos son el 61% del total. El resto se reparte en 166,29 M de "Other" mas oro sintetico (XAU 54,11 M), SOL 43,56 M y ZEC 39,00 M.

La cola de acciones sinteticas es significativa para un dia de cripto: SOXL 37,72 M, SNDK 30,90 M, NVDA 29,19 M, XYZ100 27,37 M. El estres cruzo desde los semis.

La orden individual mayor fue de 51,71 M USD en Binance BTCUSDT, lado largo, a 57.817,36: el minimo de la sesion fue donde se rompio la posicion mas grande.

Reparto por exchange en la ventana de 4 h: Binance 41,2% y Hyperliquid 29,2%, y en Hyperliquid el 99,0% fueron largos. HTX es el unico venue con sesgo corto (87,6%).

Contexto historico: con 1,90 B, el dia no entra al top 50 de eventos de liquidacion de la serie, cuyo umbral ronda 1,12 B pero cuyo primer puesto es 19,16 B (2025-10-10). Es un dia severo, no uno de los grandes.

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations

Captura: 2026-11-20T21:42:03Z, con relectura a 21:42:22Z

Totales por ventana (21:42:03Z):

| Ventana | Total | Long | Short |
|---|---|---|---|
| 1h Rekt | 41,36M | 31,81M | 9,55M |
| 4h Rekt | 567,29M | 528,17M | 39,12M |
| 12h Rekt | 1,61B | 1,49B | 120,30M |
| 24h Rekt | 1,90B | 1,74B | 159,67M |

Aritmetica verificada: 31,81+9,55=41,36; 528,17+39,12=567,29; 1,49B+120,30M=1,61B; 1,74B+159,67M=1,90B. Las cuatro ventanas cuadran.

Resumen declarado por el sitio: en las ultimas 24 horas se liquidaron 291.851 traders por un total de 1,90 B USD; la orden de liquidacion mayor observada fue en Binance BTCUSDT por 51,71 M USD.

| Metrica | Valor |
|---|---|
| Desglose 24h | Long 91,6% · Short 8,4% |
| Mayor cuota de exchange | Binance 44,6% |
| Orden mayor observada 24h | 51,71 M USD, Binance · BTCUSDT · Long · 57.817,36 |

Heatmap por activo, ventana 24 h:

| Activo | Liquidado | Sesgo |
|---|---|---|
| BTC | 727,10M | Long 91,9% |
| ETH | 427,26M | Long 87,5% |
| Other | 166,29M | - |
| XAU | 54,11M | - |
| SOL | 43,56M | - |
| ZEC | 39,00M | - |
| SOXL | 37,72M | - |
| SNDK | 30,90M | - |
| NVDA | 29,19M | - |
| XYZ:XYZ100 | 27,37M | - |
| XAG | 23,70M | - |
| HYPE | 19,50M | - |
| XRP | 19,08M | - |

Resto de celdas del heatmap sin cifra en el DOM, en orden decreciente del panel: XYZ:NVDA, XYZ:SOXL, BNB, MU, XYZ:SP500, DOGE, XYZ:GOLD, KORU, XYZ:ANT, NEAR, SKHYNIX, ANT, SKHY, SNXX, SOXS, QQQ, SPCX, XYZ:SKHX, GOOGL, AKE, UNI, XYZ:SILVER, SUI, 1000PEPE, WLD, ENA, XAUT, KPEPE, XYZ:IREN, XYZ:META, XYZ:DRAM, ADA, LTC, XYZ:SPCX, TRUMP, SPY, LINK.

Verificacion del sesgo de BTC: la tabla por activo da 24h long 667,97 M y short 59,13 M, es decir 91,86% largos, contra el 91,9% que declara el heatmap. Cuadra.

Liquidaciones por exchange, ventana 4 h. Primera lectura (21:42:03Z):

| Exchange | Liquidaciones | Long | Short | Cuota | Sesgo |
|---|---|---|---|---|---|
| All | 567,29M | 528,17M | 39,12M | 100,0% | 93,1% Long |
| Binance | 233,63M | 216,84M | 16,79M | 41,2% | 92,8% Long |
| Hyperliquid | 165,54M | 163,81M | 1,73M | 29,2% | 99,0% Long |
| Bybit | 62,19M | 57,62M | 4,58M | 11,0% | 92,6% Long |
| Gate | 33,99M | 28,20M | 5,79M | 6,0% | 83,0% Long |
| OKX | 30,61M | 26,76M | 3,86M | 5,4% | 87,4% Long |
| Bitget | 25,00M | 23,37M | 1,63M | 4,4% | 93,5% Long |
| Lighter | 5,76M | 5,51M | 249,95K | 1,0% | 95,7% Long |
| Aster | 5,04M | 4,89M | 146,06K | 0,9% | 97,1% Long |
| HTX | 4,68M | 580,16K | 4,10M | 0,8% | 87,6% Short |
| Bitfinex | 847,40K | 594,60K | 252,80K | 0,1% | 70,2% Long |

Segunda lectura (21:42:22Z), 19 segundos despues:

| Exchange | Liquidaciones | Long | Short | Cuota | Sesgo |
|---|---|---|---|---|---|
| All | 571,29M | 528,20M | 43,09M | 100,0% | 92,5% Long |
| Binance | 235,19M | 216,83M | 18,36M | 41,2% | 92,2% Long |
| Hyperliquid | 167,28M | 163,77M | 3,51M | 29,3% | 97,9% Long |
| Bybit | 62,42M | 57,61M | 4,82M | 10,9% | 92,3% Long |
| Gate | 34,05M | 28,20M | 5,84M | 6,0% | 82,8% Long |
| OKX | 30,83M | 26,85M | 3,98M | 5,4% | 87,1% Long |
| Bitget | 25,13M | 23,36M | 1,77M | 4,4% | 93,0% Long |
| Lighter | 5,82M | 5,51M | 310,91K | 1,0% | 94,7% Long |
| Aster | 5,04M | 4,89M | 151,10K | 0,9% | 97,0% Long |
| HTX | 4,68M | 583,54K | 4,10M | 0,8% | 87,5% Short |
| Bitfinex | 847,40K | 594,60K | 252,80K | 0,1% | 70,2% Long |

Tabla por activo y ventana (top 20 por ranking):

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | 59095,9 | -3,94% | 1,33M | 1,33M | 247,89M | 18,20M | 625,75M | 42,38M | 667,97M | 59,13M |
| 2 | ETH | 1624,17 | -6,57% | 1,17M | 1,93M | 119,18M | 9,61M | 344,49M | 42,31M | 373,64M | 53,62M |
| 3 | SOL | 68,76 | -4,70% | 1,70M | 273,48K | 10,05M | 675,59K | 36,36M | 2,33M | 40,62M | 2,94M |
| 4 | HYPE | 61,423 | -7,21% | 158,17K | 2,21K | 2,51M | 60,17K | 16,19M | 308,85K | 19,15M | 348,16K |
| 5 | XAU | 3534,72 | -2,67% | 146,15K | 5,57K | 7,42M | 155,02K | 18,13M | 775,66K | 51,59M | 2,51M |
| 6 | XRP | 0,9071 | -4,92% | 391,74K | 117,35K | 5,08M | 190,04K | 16,14M | 760,38K | 18,15M | 922,81K |
| 7 | ZEC | 752,9 | -14,67% | 3,04M | 98,83K | 7,58M | 1,17M | 30,52M | 3,13M | 35,46M | 3,54M |
| 8 | NVDA | 128,52 | -11,36% | 1,85M | 117,33K | 11,72M | 431,70K | 22,65M | 724,82K | 28,44M | 748,35K |
| 9 | BNB | 540,39 | -6,34% | 43,54K | 2,79K | 3,55M | 283,67K | 13,21M | 329,59K | 13,89M | 332,54K |
| 10 | SOXL | 32,84 | -25,41% | 1,66M | 450,32K | 7,42M | 1,27M | 26,98M | 2,90M | 34,42M | 3,31M |
| 11 | SPCX | 128,66 | -6,12% | 445,24K | 3,70K | 920,99K | 42,84K | 4,36M | 408,30K | 5,29M | 418,74K |
| 12 | DOGE | 0,05389 | -6,31% | 103,59K | 14,19K | 1,73M | 154,84K | 9,80M | 414,04K | 10,96M | 447,29K |
| 13 | NEAR | 2,828 | -11,13% | 14,39K | 3,52K | 1,54M | 98,47K | 5,31M | 267,44K | 8,75M | 312,49K |
| 14 | MU | 605,14 | -11,13% | 805,36K | 9,29K | 2,21M | 50,94K | 10,65M | 316,40K | 13,16M | 324,53K |
| 15 | ANT | 88,38 | -5,06% | 27,68K | 69,94K | 477,74K | 217,48K | 4,65M | 1,20M | 5,52M | 1,26M |
| 16 | XAUT | 3522,08 | -2,70% | 10,25K | 154,79 | 325,14K | 15,63K | 779,15K | 47,44K | 3,76M | 142,05K |
| 17 | XAG | 41,23 | -4,29% | 223,95K | 8,85K | 1,82M | 47,04K | 6,57M | 248,24K | 23,01M | 694,20K |
| 18 | CL | 83,82 | +0,65% | 2,77K | 33,56K | 95,33K | 199,84K | 690,22K | 369,76K | 1,12M | 404,38K |
| 19 | SKHYNIX | 752,63 | -8,98% | 221,16K | 21,13K | 1,92M | 23,28K | 5,65M | 109,10K | 6,71M | 207,46K |
| 20 | GOOGL | 270,12 | -1,11% | 549,80K | 2,88K | 2,05M | 2,88K | 3,12M | 12,06K | 5,35M | 12,69K |

Panel en vivo (ultimos 30 min, 21:42 UTC): 8,52 M USD en 626 ordenes, +1,60 M desde la apertura del panel. El sitio advierte que estos 30 minutos pueden estar por debajo del total de mercado. Ultimas ordenes listadas en la relectura: BTCUSDT short 59.392,10 por 2,32 K; BTCUSDT short 59.377,20 por 7,66 K; BTCUSDT short 59.195,50 por 43,09 K; DASHUSDT long 32,96 por 4,98 K; DOTUSDT long 0,668957 por 1,93 K; SEIUSDT long 0,03497 por 1,29 K; BTCUSDC short 59.103,20 por 443,27 K. Todas 20/11 18:42:19.

Top 10 Liquidation Events en esta pagina: PARCIAL, cabecera sin filas. El ranking completo esta en C3.

Barra superior en el momento de esta pagina (21:42 UTC): volumen 24 h 308.999.711.414 USD (+40,99%); OI 104.837.486.758 USD (-3,47%); liquidacion 24 h 1.895.868.433 USD (+251,12%); long/short 48,16% / 51,84%.

## C2 · Liquidation Heatmap por precio

URL solicitada: https://www.coinglass.com/pro/futures/LiquidationHeatMap (redirige a https://www.coinglass.com/LiquidationHeatMap/BTC)

Captura: 2026-11-20T21:42:48Z

Instrumento: Binance BTCUSDT, Model 1, rango 24 horas, actualizado 18:42

Diagnostico: 0 tablas, 3 canvas, pero SI hay panel de texto con niveles clave y resumen de mercado. Es extraible hoy y se transcribe completo.

Intensidad del mapa: >= 0% en 0 hasta <= 100% en 66,8 M.

Niveles clave de liquidacion, por encima del precio (liquidaciones de cortos):

| Precio | Monto | Desde el precio |
|---|---|---|
| 62.582 | 52,0M | +5,61% |
| 62.043 | 39,1M | +4,70% |
| 60.844 | 57,2M | +2,68% |
| 59.586 | 74,0M | +0,56% |

Niveles clave de liquidacion, por debajo del precio (liquidaciones de largos):

| Precio | Monto | Desde el precio |
|---|---|---|
| 57.849 | 66,8M | -2,37% |
| 57.250 | 33,4M | -3,38% |
| 56.651 | 14,3M | -4,40% |

Resumen de mercado del panel:

| Metrica | Valor |
|---|---|
| Niveles de liquidacion abiertos (total) | 1,17B |
| Largos (por debajo del precio) | 152,9M · 13% |
| Cortos (por encima del precio) | 1,02B · 87% |
| Liquidado en 24h | requiere inicio de sesion, no disponible |
| De los cuales largos / cortos | no disponible |
| Nivel individual mayor | 74,0M |
| Paso de precio / periodo de columna | 59,91 / 5m |

Barra superior en el momento de esta pagina (21:42 UTC): volumen 24 h 309.289.713.821 USD (+41,12%); OI 104.940.300.550 USD (-3,37%); liquidacion 24 h 1.895.868.433 USD (+251,12%); long/short 48,2% / 51,8%.

## C3 · Top eventos

URL: https://www.coinglass.com/pro/futures/liquidation-events

Captura: 2026-11-20T21:43:10Z

| # | Fecha | Liquidaciones | Long | Short | Traders liq. | Amplitud BTC (%) | Evento |
|---|---|---|---|---|---|---|---|
| 1 | 2025-10-10 | 19,16B | 16,70B | 2,46B | 1,63M | 17,26 | U.S. tariff hike on China |
| 2 | 2021-04-17 | 9,94B | 9,03B | 911,75M | 1,03M | 15,33 | AML crackdown rumor + mining halt |
| 3 | 2021-05-18 | 9,01B | 7,87B | 1,15B | 838,42K | 25,64 | Tesla stance reversal + regulatory tightening |
| 4 | 2021-02-21 | 4,10B | 3,69B | 403,31M | 427,14K | 14,88 | Overheated rally correction |
| 5 | 2021-09-06 | 3,65B | 3,33B | 318,16M | 371,77K | 20,62 | El Salvador BTC law launch dump |
| 6 | 2025-09-21 | 3,62B | 2,99B | 626,67M | 448,40K | 3,36 | Over-leveraged longs flushed |
| 7 | 2021-02-22 | 3,15B | 2,43B | 727,04M | 456,25K | 17,3 | Yellen anti-BTC remarks |
| 8 | 2026-08-18 | 2,99B | 248,10M | 2,74B | 175,06K | 9,76 | US Treasury Buybacks + SEC Crypto Reg. Tailwinds |
| 9 | 2021-04-22 | 2,92B | 2,35B | 567,26M | 473,15K | 13,98 | U.S. capital-gains tax hike plan |
| 10 | 2021-04-15 | 2,77B | 1,91B | 854,44M | 544,09K | 6,06 | Turkey crypto-payment ban |
| 11 | 2026-01-30 | 2,56B | 2,41B | 154,70M | 423,65K | 10,38 | Over-leveraged longs flushed |
| 12 | 2021-05-12 | 2,47B | 2,08B | 386,28M | 271,38K | 18,23 | Tesla BTC payment halt |
| 13 | 2021-01-10 | 2,32B | 1,88B | 436,89M | 251,55K | 21,82 | - |
| 14 | 2025-08-13 | 2,12B | 1,68B | 433,33M | 242,09K | 6,12 | - |
| 15 | 2021-03-14 | 2,12B | 1,94B | 178,45M | 182,70K | 10,54 | - |
| 16 | 2021-02-19 | 2,04B | 1,58B | 455,39M | 252,39K | 6,77 | - |
| 17 | 2021-03-23 | 1,98B | 1,75B | 228,74M | 265,53K | 10,24 | - |
| 18 | 2021-04-21 | 1,86B | 1,47B | 390,97M | 282,81K | 6,81 | - |
| 19 | 2021-04-13 | 1,85B | 1,40B | 448,59M | 316,39K | 4,08 | - |
| 20 | 2021-12-03 | 1,84B | 1,44B | 401,60M | 325,34K | 24,25 | - |
| 21 | 2021-01-03 | 1,84B | 1,54B | 294,87M | 138,71K | 18,33 | - |
| 22 | 2021-04-06 | 1,81B | 1,60B | 201,92M | 309,72K | 5,27 | - |
| 23 | 2021-02-14 | 1,79B | 1,59B | 194,00M | 273,86K | 7,71 | - |
| 24 | 2021-05-03 | 1,78B | 1,40B | 383,86M | 202,08K | 8,1 | - |
| 25 | 2025-07-31 | 1,74B | 1,51B | 232,02M | 230,61K | 2,89 | - |
| 26 | 2025-02-02 | 1,72B | 1,25B | 469,55M | 514,16K | 11,6 | - |
| 27 | 2024-12-08 | 1,71B | 1,55B | 154,59M | 569,05K | 7,17 | - |
| 28 | 2021-05-09 | 1,68B | 1,41B | 274,01M | 233,72K | 5,14 | - |
| 29 | 2025-08-24 | 1,67B | 1,35B | 320,49M | 218,71K | 3,88 | - |
| 30 | 2021-01-28 | 1,67B | 881,32M | 784,40M | 276,05K | 21,86 | - |
| 31 | 2021-05-16 | 1,59B | 1,18B | 412,65M | 216,98K | 9,7 | - |
| 32 | 2021-05-22 | 1,49B | 1,08B | 400,30M | 288,13K | 19,14 | - |
| 33 | 2021-01-09 | 1,45B | 1,21B | 245,88M | 140,72K | 7,17 | - |
| 34 | 2021-05-15 | 1,42B | 1,17B | 251,03M | 194,43K | 12,17 | - |
| 35 | 2021-07-25 | 1,39B | 361,71M | 1,03B | 135,66K | 38,01 | - |
| 36 | 2021-03-21 | 1,38B | 1,25B | 134,15M | 191,38K | 8,47 | - |
| 37 | 2021-04-09 | 1,32B | 605,74M | 717,67M | 156,30K | 6,71 | - |
| 38 | 2021-05-20 | 1,31B | 1,01B | 303,49M | 222,55K | 21,9 | - |
| 39 | 2021-02-07 | 1,25B | 338,25M | 911,77M | 119,80K | 20,18 | - |
| 40 | 2021-01-20 | 1,24B | 1,01B | 229,32M | 144,90K | 13,7 | - |
| 41 | 2021-09-19 | 1,23B | 1,11B | 123,21M | 266,06K | 10,32 | - |
| 42 | 2025-09-24 | 1,20B | 1,09B | 107,05M | 266,69K | 4,32 | - |
| 43 | 2025-08-23 | 1,19B | 841,12M | 353,12M | 143,71K | 4,47 | - |
| 44 | 2021-02-25 | 1,19B | 750,54M | 442,63M | 168,47K | 9,21 | - |
| 45 | 2024-03-04 | 1,17B | 879,66M | 291,25M | 319,05K | 14,99 | - |
| 46 | 2022-06-12 | 1,15B | 685,47M | 468,12M | 273,93K | 18,74 | - |
| 47 | 2025-02-24 | 1,15B | 947,97M | 201,89M | 255,44K | 7,08 | - |
| 48 | 2021-04-02 | 1,14B | 986,82M | 153,38M | 187,71K | 5,12 | - |
| 49 | 2021-03-30 | 1,14B | 843,07M | 293,42M | 173,46K | 5,1 | - |
| 50 | 2021-02-09 | 1,12B | 908,31M | 208,38M | - | - | - |

La fila 50 quedo cortada en el DOM despues de la columna Short; los campos de traders y amplitud no se leyeron y no se completan.
