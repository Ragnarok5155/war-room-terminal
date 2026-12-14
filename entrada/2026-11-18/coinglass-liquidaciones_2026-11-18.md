---
schema: 2
doc: liquidaciones
fecha: 2026-11-18
captura_utc_inicio: 2026-11-18T21:41:06Z
captura_utc_fin: 2026-11-18T21:42:22Z
btc_precio: 62332.4
liq_1h_total: 8430000
liq_4h_total: 26340000
liq_4h_long: 22290000
liq_4h_short: 4040000
liq_12h_total: 306180000
liq_24h_total: 404360000
liq_24h_long: 297530000
liq_24h_short: 106830000
liq_24h_long_pct: 73.6
liq_btc_24h: 164010000
liq_eth_24h: 81760000
liq_traders_24h: 90646
liq_orden_mayor_usd: 5390000
liq_orden_mayor_venue: "Hyperliquid BTC-USD"
liq_exchange_mayor_cuota: "Binance 37.3"
anomalias:
---


"C1: la tabla 'Top 10 Liquidation Events' de la pagina de liquidaciones vino vacia (cabecera sin filas). Los eventos historicos se tomaron de C3."

"C1: el panel 'Exchange Liquidations' abre en ventana 4h. Se capturaron ambas versiones (4h a las 21:41:06Z y 24h a las 21:41:45Z) cambiando la pestana."

"C1: el panel 'Live Liquidations' advierte '29 minutes of data - May be below the market total': ese subtotal de 30m ($5,78M) no es comparable con las ventanas agregadas."

"C2 (LiquidationHeatMap) SI resulto extraible hoy, contra lo esperado por el metodo: el DOM expone un panel de texto con niveles clave y totales. Se transcribe."

"C2: el campo 'Liquidated in 24h' del panel de heatmap requiere sesion ('Sign in'); longs/shorts de ese campo quedan sin leer (null)."

"Verificacion cruzada: liquidaciones 24h en la barra de A1 $401.321.767 a las 21:36:22Z contra $404,36M en C1 a las 21:41:06Z (0,76% de diferencia, dentro de tolerancia)."

# CoinGlass · Liquidaciones · 2026-11-18

Hora local (UTC-3): 18:41 a 18:42

Ventana UTC de captura: 21:41:06Z a 21:42:22Z

Metodo: extraccion por JavaScript sobre el DOM (sin captura de pantalla ni OCR). Viewport 1600x1200.

Anomalias: 6 (ver frontmatter).

## Sintesis de liquidaciones

24h: $404,36M liquidados, 73,6% del lado long ($297,53M contra $106,83M short), con 90.646 cuentas liquidadas. Es un dia de limpieza de longs, no un evento de magnitud historica (el top-10 de todos los tiempos arranca en $2,77B).

La mayor parte del dano se concentro en la ventana de 12h ($306,18M, el 75,7% del total de 24h), con 84,6% long dentro de esa ventana. Las ultimas 4h ($26,34M) y la ultima hora ($8,43M) son relativamente calmas.

BTC ($164,01M, 74,7% long) y ETH ($81,76M, 73,6% long) explican el 60,8% del total. El resto se reparte entre XAU, SOL y los semis tokenizados (SOXL, SNDK, NVDA).

Por venue (24h): Binance 37,3% ($150,76M) y Hyperliquid 27,1% ($109,50M) concentran casi dos tercios. Hyperliquid pesa mucho mas en liquidaciones que en OI de BTC (5,96%), lo que indica apalancamiento mas agresivo ahi.

HTX es el unico venue con sesgo short dominante en 24h (90,6% short) y lo mismo en 4h (98,7% short).

La orden individual mas grande observada en 24h fue $5,39M en Hyperliquid BTC-USD, lado short, en $65.179,00: el nivel de los shorts barridos esta bien arriba del precio actual.

El heatmap de niveles abiertos muestra $1,34B de niveles de liquidacion vivos, 69% arriba del precio ($925,2M en shorts) contra 31% abajo ($417,7M en longs). El nivel individual mas grande es 44,3M en 63.796 (+2,35%).

Aritmetica verificada en las cuatro ventanas (long + short = total) y en la cuota BTC del heatmap (122,51/164,00 = 74,70% contra 74,7% declarado).

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations

Capturas: 2026-11-18T21:41:06Z (vista por defecto, tabla de exchanges en 4h) y 2026-11-18T21:41:45Z (tabla de exchanges en 24h)

### Totales por ventana

| Ventana | Total | Long | Short | Long % |
|---|---|---|---|---|
| 1h | $8.43M | $7.04M | $1.39M | 83.5 |
| 4h | $26.34M | $22.29M | $4.04M | 84.6 |
| 12h | $306.18M | $258.91M | $47.27M | 84.6 |
| 24h | $404.36M | $297.53M | $106.83M | 73.6 |

Verificacion: 1h 7,04+1,39=8,43 OK · 4h 22,29+4,04=26,33 contra 26,34 (redondeo) OK · 12h 258,91+47,27=306,18 OK · 24h 297,53+106,83=404,36 OK.

Texto del sitio: "in the past 24 hours, 90.646 traders liquidated. Total liquidations were $404.36M. The largest observed liquidation order was on Hyperliquid - BTC-USD, valued at $5.39M." Desglose 24h: Long 73,6% / Short 26,4% · Largest exchange share Binance 37,3% · Largest observed order 24h $5,39M (Hyperliquid · BTC-USD · Short · $65.179,00)

### Heatmap por activo (ventana 24h)

BTC $164,01M (Long 74,7%) · ETH $81,76M (Long 73,6%) · Other $27,43M · XAU $15,77M · SOL $12,04M · SOXL $9,53M · XAG $7,74M · SNDK $7,74M · ZEC $6,71M · MMT $6,54M · XRP $5,69M · BREV $5,15M · NVDA $5,12M · XYZ:SOXL $4,60M

Resto del heatmap sin cifra expuesta en el DOM (solo etiqueta): XYZ:SILVER, XYZ:NBIS, HYPE, PIPPIN, NEAR, XYZ:CL, PIEVERSE, XYZ:SNDK, SKHYNIX, XYZ:BRENTOIL, CL, SNXX, SOXS, PUMP, DOGE, BNB, MU, KORU, FIL, 1000PEPE, ENA, XYZ:NVDA, XYZ:COPPER, XYZ:GOLD, IO:NVDA, XYZ:SP500, XAUT, EVAA, MSTR, PAXG, COPPER, BLESS, ICNT, PEPE, XYZ:MSTR, UNI.

### Exchange Liquidations · ventana 24h

| Exchange | Liquidaciones | Long | Short | Cuota | Sesgo |
|---|---|---|---|---|---|
| All | $404.43M | $297.59M | $106.84M | 100.0% | 73.6% Long |
| Binance | $150.76M | $111.96M | $38.80M | 37.3% | 74.3% Long |
| Hyperliquid | $109.50M | $85.01M | $24.49M | 27.1% | 77.6% Long |
| OKX | $48.11M | $30.53M | $17.58M | 11.9% | 63.5% Long |
| Bybit | $33.36M | $25.02M | $8.34M | 8.2% | 75.0% Long |
| Gate | $26.41M | $21.13M | $5.29M | 6.5% | 80.0% Long |
| Bitget | $17.43M | $13.02M | $4.40M | 4.3% | 74.7% Long |
| Aster | $12.62M | $9.48M | $3.14M | 3.1% | 75.1% Long |
| HTX | $5.11M | $478.89K | $4.63M | 1.3% | 90.6% Short |
| Lighter | $1.03M | $872.81K | $161.88K | 0.3% | 84.3% Long |
| Bitfinex | $98.88K | $98.58K | $298.71 | 0.0% | 99.7% Long |

Verificacion: suma por venue = $404,43M contra $404,43M declarado OK · suma de cuotas = 100,0% OK.

### Exchange Liquidations · ventana 4h

| Exchange | Liquidaciones | Long | Short | Cuota | Sesgo |
|---|---|---|---|---|---|
| All | $26.34M | $22.29M | $4.04M | 100.0% | 84.7% Long |
| Binance | $9.80M | $8.02M | $1.78M | 37.2% | 81.9% Long |
| Hyperliquid | $7.12M | $6.94M | $173.25K | 27.0% | 97.6% Long |
| OKX | $3.98M | $3.50M | $483.40K | 15.1% | 87.9% Long |
| Bybit | $1.71M | $1.34M | $365.60K | 6.5% | 78.6% Long |
| Aster | $1.21M | $406.50K | $807.11K | 4.6% | 66.5% Short |
| Gate | $1.17M | $1.09M | $82.45K | 4.5% | 93.0% Long |
| Bitget | $1.07M | $965.98K | $99.93K | 4.0% | 90.6% Long |
| HTX | $256.70K | $3.38K | $253.32K | 1.0% | 98.7% Short |
| Lighter | $20.55K | $18.56K | $1.99K | 0.1% | 90.3% Long |
| Bitfinex | $1.82K | $1.82K | $0 | 0.0% | 100.0% Long |

### Tabla por activo y ventana

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $62332.4 | -3.28% | $6.31M | $9.94K | $11.12M | $840.28K | $117.27M | $18.43M | $122.51M | $41.49M |
| 2 | ETH | $1764.03 | -2.62% | $145.93K | $987.46K | $3.15M | $1.17M | $55.79M | $13.12M | $60.15M | $21.60M |
| 3 | SOL | $73.02 | -0.86% | $51.00 | $857.17 | $502.64K | $49.26K | $4.94M | $1.44M | $5.34M | $6.70M |
| 4 | HYPE | $66.593 | -3.47% | $0 | $6.00 | $17.91K | $19.69K | $1.86M | $193.83K | $1.97M | $366.29K |
| 5 | XAU | $3732.61 | -3.27% | $26.44K | $0 | $3.30M | $63.84K | $10.24M | $219.65K | $15.48M | $291.72K |
| 6 | XRP | $0.9695 | -0.35% | $0 | $16.10K | $320.06K | $16.23K | $2.30M | $425.85K | $2.48M | $3.21M |
| 7 | ZEC | $914.18 | -2.55% | $1.59K | $9.20 | $745.15K | $26.63K | $2.65M | $511.62K | $3.10M | $3.61M |
| 8 | NVDA | $150.57 | -5.53% | $32.37K | $0 | $187.02K | $0 | $3.33M | $57.55K | $4.55M | $578.11K |
| 9 | SPCX | $143.28 | +0.57% | $52.95 | $0 | $6.34K | $1.45K | $193.71K | $190.58K | $200.19K | $331.53K |
| 10 | BNB | $577.53 | -2.55% | $288.09 | $0 | $29.74K | $5.83 | $721.58K | $65.73K | $734.92K | $381.59K |
| 11 | SOXL | $48.97 | -4.91% | $2.27K | $7.68K | $123.45K | $86.51K | $4.67M | $1.25M | $6.55M | $2.98M |
| 12 | XAUT | $3720.49 | -3.09% | $1.86K | $0 | $116.48K | $11.23K | $624.85K | $20.07K | $846.06K | $21.67K |
| 13 | DOGE | $0.05862 | -1.61% | $224.28 | $0 | $67.40K | $1.55K | $855.84K | $42.55K | $983.49K | $141.99K |
| 14 | NEAR | $3.276 | -0.36% | $95.03 | $1.62K | $4.65K | $9.28K | $764.75K | $255.84K | $818.26K | $1.05M |
| 15 | SNDK | $775.41 | -6.15% | $0 | $362.65 | $346.38K | $143.22K | $4.29M | $1.19M | $5.10M | $2.64M |
| 16 | XAG | $45.18 | -4.90% | $496.56 | $0 | $146.68K | $25.33K | $5.41M | $208.37K | $7.49M | $245.84K |
| 17 | MU | $703.52 | -3.18% | $0 | $5.53K | $10.34K | $22.89K | $723.24K | $147.21K | $780.64K | $325.22K |
| 18 | SKHYNIX | $836.1 | -1.92% | $66.54 | $0 | $32.20K | $0 | $623.36K | $16.42K | $1.26M | $95.02K |
| 19 | GOOGL | $283.25 | +0.76% | $8.41K | $0 | $8.41K | $0 | $151.30K | $443.42 | $205.32K | $2.27K |
| 20 | CL | $82.21 | -2.64% | $19.78K | $0 | $55.63K | $16.42K | $790.30K | $57.31K | $1.21M | $72.82K |

Verificacion cruzada BTC: 122,51 + 41,49 = 164,00M contra $164,01M del heatmap; long% = 74,70% contra 74,7% declarado. OK.

### Live Liquidations (parcial por diseno)

Panel de 30m: $5,78M en 198 ordenes · "29 minutes of data - May be below the market total" · ventanas 18:11 / 18:26 / 18:41 (hora local del sitio) · actualizado 18:40:53. Ultimas ordenes listadas: SOXL_USDT Long $48,94 por $2,06K (18:40:52) · BTC_USDT Long $62.325,60 por $1,99K (18:40:50) · NVDAUSDT Long $150,56 por $9,59K (18:40:32) · NVDAUSDT Long $150,56 por $5,86K (18:40:31) · NVDA_USDT Long $150,72 por $1,58K (18:40:31) · MMTUSDT Short $0,2408717 por $2,94K (18:40:27) · MMTUSDT Short $0,2404524 por $1,69K (18:40:24)

## C2 · Liquidation Heatmap por precio

URL de entrada: https://www.coinglass.com/pro/futures/LiquidationHeatMap (redirige a https://www.coinglass.com/LiquidationHeatMap/BTC)

Captura: 2026-11-18T21:42:03Z

Diagnostico DOM: 0 tablas, 3 canvas, pero el panel lateral de texto SI expone niveles. Extraible.

Configuracion: Binance BTCUSDT · Model 1 · Range 24 hour · Single chart · Updated 18:41 (hora local del sitio) · Intensity escala 0 a 40,3M · Price step / column period 54,53 / 5m

### Niveles clave de liquidacion

Arriba del precio (liquidaciones de shorts):

| Precio | Monto | Distancia |
|---|---|---|
| 65,323 | 28.3M | +4.79% |
| 64,287 | 30.1M | +3.13% |
| 63,796 | 44.3M | +2.35% |
| 63,360 | 29.6M | +1.65% |

Abajo del precio (liquidaciones de longs):

| Precio | Monto | Distancia |
|---|---|---|
| 62,051 | 34.6M | -0.45% |
| 61,833 | 31.4M | -0.80% |
| 61,560 | 14.9M | -1.24% |
| 61,342 | 18.4M | -1.59% |

### Market overview del heatmap

Open liquidation levels (total): 1,34B

Longs (abajo del precio): 417,7M (31%)

Shorts (arriba del precio): 925,2M (69%)

Liquidated in 24h: requiere sesion ("Sign in") — longs/shorts de ese campo: null

Largest single level: 44,3M

## C3 · Top eventos historicos de liquidacion

URL: https://www.coinglass.com/pro/futures/liquidation-events

Captura: 2026-11-18T21:42:22Z

| # | Fecha | Liquidaciones | Long | Short | Traders | Amplitud BTC (%) | Evento |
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

Contexto: el total de 24h de hoy ($404,36M) es el 2,1% del evento del 2025-10-10 y queda muy por debajo del puesto 50 de la serie historica (~$1,12B).
