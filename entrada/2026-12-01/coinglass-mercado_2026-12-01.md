---
schema: 3
doc: mercado
fecha: 2026-12-01
captura_utc_inicio: 2026-12-01T21:36
captura_utc_fin: 2026-12-01T21:48
btc_precio: 60260.3
viewport: 1600x1200
btc_24h_pct: 2.43
btc_funding_pct: 0.0043
btc_dominance_pct: 58.57
fear_greed: 11
avg_rsi: 55.9
altcoin_season_index: 60
vol_futuros_24h: 200586330923
vol_spot_24h: 17080000000
vol_btc_futuros_24h: 67740000000
vol_btc_spot_24h: 5920000000
oi_total: 108510423098
oi_total_24h_pct: 1.09
oi_btc_total: 43370000000
oi_btc_24h_pct: 0.64
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 35880000000
options_oi_24h_pct: null
long_short_global: "50.76/49.24"
coinbase_premium_pct: -0.11
coinbase_premium_30d_pct: -0.14
coinbase_premium_zscore: -1.61
coinbase_premium_percentil_1y: 4.93
coinbase_racha_negativa_dias: 69
etf_ultimo_dia: 2026-11-30
etf_flujo_ultimo_dia_btc: -7060
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -6840
etf_dias_negativos_ultimos_10: 9
etf_fila_hoy_publicada: false
anomalias:
---


"A1 Options Open Interest: cambio 24h +1047.37% es artefacto de panel (>|100%|). options_oi_24h_pct = null, no citable. El nivel 35.88B se transcribe."

"A1 tabla ETF: fila 2026-12-01 con todos los fondos en 0/guion = fila sin publicar, NO flujo cero. Ultimo dia publicado = 2026-11-30."

"A1 tabla ETF: la fila 11 del panel aparece con dos fechas fusionadas ('2026-11-16 2024-01-11') y magnitudes de 100K-800K BTC: es la fila acumulada historica del sitio, no un dia. No se usa para etf_flujo_ultimo_dia_btc."

"etf_dias_negativos_ultimos_10 se calcula sobre 9 dias publicados (la fila de hoy no esta publicada): 9 de 9 negativos."

"Sesion de CoinGlass cerrada durante toda la corrida (el nav muestra 'Login'). Afecta a C2 'Liquidated in 24h'. No se intento iniciar sesion."

# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D media ~150 dias);

# cvd_15m_* ahora tiene ventana explicita; se agregan cvd_1h_, cvd_4h_, footprint_4h_, libro_agregado_,

# muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi, viewport;

# oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance_1pct

# y se agregan las vistas libro_futagg_, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h,

# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter estan en UTC

# (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass — Mercado · 2026-12-01

Fecha: 2026-12-01 (America/New_York) · Hora local de inicio: 18:36 (UTC-3) · Ventana UTC: 2026-12-01T21:36 – 2026-12-01T21:48 Método: extracción por JavaScript sobre el DOM, viewport 1600×1200. Sin captura de pantalla ni OCR. Sin llamadas a la API interna. Anomalías: 5 (ver frontmatter). Las horas que muestra CoinGlass están en UTC-3; toda hora del frontmatter fue convertida a UTC sumando 3 h.

## Para el War Room

BTC $60.260, +2.43% en 24 h. Rebote dentro de un mercado que sigue muy por debajo de sus niveles de octubre (el extremo de premium del 30-oct se registró con BTC en $77.783).

ETF spot de BTC: el último día publicado es el 30-nov, con −7.060 BTC de salida neta. La fila del 1-dic todavía no está publicada. 9 de los 9 días publicados de los últimos 10 son negativos. El fondo que más drena es IBIT (−6.840 BTC el 30-nov), y es el que domina la salida en cada uno de los días negativos de la serie.

Coinbase Premium −0,11%, percentil 1Y del 4,93% y Z-score −1,61 ("Relatively Low"), con 69 días consecutivos en negativo desde el 22-sep. Proxy de demanda institucional estadounidense: lleva más de dos meses sin aparecer.

Dominancia de BTC 58,57% (+0,33%) y Altcoin Season Index 60 (NEUTRAL). El capital no está rotando a altcoins, pero tampoco hay huida total hacia BTC.

Fear & Greed Index en 11 — "Extreme Fear". El régimen de Extreme Fear ocupa solo 431 días de la historia del índice (13,46%): es el régimen más raro después de Extreme Greed.

Acciones cripto y semis en la tabla de OI (variación 24 h): SOXL +14,80%, NVDA +3,46%, MU +5,69%, SNDK +4,88%, GOOGL +1,65%. SKHYNIX aparece en el ranking de volumen de A2 ($5,05B) sin fila propia de OI. MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen hoy en el top 20 por OI.

Nota de contexto: el oro (XAU) cae −0,58% y el DXY sube +0,35%, en una jornada en que semis y cripto rebotan.

## Síntesis de mercado

El rebote de hoy es de precio, no de flujo. ETF spot en salida 9 días de 9 publicados y Coinbase Premium con 69 días negativos describen un mercado donde la demanda estadounidense está ausente mientras el precio sube.

Lo que sube es el apalancamiento offshore: OI total +1,09% y OI de BTC +0,64%, con funding positivo en casi toda la matriz de A4 (BTC 0,0028%–0,0100% en los venues principales). El rebote lo están pagando longs apalancados, no compradores spot.

Divergencia nítida dentro del OI por venue: CME −9,02% en 24 h mientras MEXC +18,64% y KuCoin +5,09%. El dinero regulado reduce exposición y el offshore la aumenta. Ningún venue supera ±30%, así que no hay concentración de un solo venue para marcar.

Fear & Greed en 11 con BTC rebotando 2,4% es una desconexión entre sentimiento y precio: el sentimiento sigue en el régimen más extremo mientras el precio ya giró.

Advertencia de dato: el +1047% de Options Open Interest es artefacto de panel y no se cita. El nivel ($35,88B) sí es utilizable; la variación no.

Advertencia de dato: la fila ETF del 1-dic no está publicada (todos los fondos en 0). Leerla como flujo cero sería un error de interpretación, y CoinGlass revisa filas hacia atrás: la del 30-nov puede cambiar mañana.

El cambio 24 h del Spot Volume de A2 (+5,40%) está dentro de rango esta vez y sí es citable, a diferencia del 23-nov.

Las etiquetas de sentimiento del sitio en A5 (Smart Money Sentiment, Whale bias, Extremely Bullish/Bearish) se contradicen entre paneles: en BTC, Binance marca "Bearish", OKX "Extremely Bullish" y Bybit "Extremely Bearish" a la vez. No citables como dirección. Lo citable son los ratios numéricos.

Dato citable de A5: el ratio Long/Short (5m) de BTC es 0,8198 (45,05% long / 54,95% short), es decir más short que long en flujo reciente, mientras los ratios de cuentas retail de Binance (2,27) y OKX (2,19) están claramente largos. Retail largo, flujo reciente corto.

SOXL +14,80% y MU +5,69% con el XAU en negativo sugiere que el rebote de hoy es de riesgo/semis, y que cripto está siguiendo a esa beta más que liderándola.

Verificaciones cruzadas: liquidaciones 24 h A1 $331,91M vs C1 $331,96M (0,02%); volumen de futuros A1 $200,586B vs A2 $200,60B (0,01%); OI total A1 $108,51B vs A3 $108,50B (0,01%). Las tres por debajo del 5%.

Aritmética de A3: la suma de OI por exchange da $43,357B contra un total declarado de $43,37B (0,03%) y las cuotas suman 99,91%. Panel íntegro.

## A1 · Panorama global

https://www.coinglass.com/ · captura 2026-12-01T21:36 UTC

Barra superior: 24h Volume $200.586.330.923 (+2,88%) · Open Interest $108.510.423.098 (+1,09%) · 24h Liquidation $331.910.992 (−2,63%) · 24h Long/Short 50,76%/49,24%

Índices: Open Interest 108.51B (+1,09%) · Liquidation 331.91M (−2,63%) · AVG RSI 55.9 (NEUTRAL) · Altcoin Season Index 60 (NEUTRAL) · Gold Futures −0,58% $3605,69 · U.S. Dollar Index +0,35% $104,720 · Bitcoin Dominance +0,33% 58,57% · Bitcoin Exchange Balance +7,00K → 2,60M · Fear & Greed Index 11 (Extreme Fear)

Derivados: Open Interest +1,09% $108,51B · Futures Volume (24h) +2,88% $200,59B · 24h Liquidation −2,63% $331,91M · Options Open Interest +1047,37% $35,88B (porcentaje = artefacto, no citable) · CME BTC Open Interest −8,95% $5,12B

Funding (panel): Binance BTC/USDT (USDⓈ-M) 0,0028% · Binance BTC/USD (Token-M) 0,0039% · Bybit BTC/USDT (Token-M) 0,0055%

Long/Short (panel): Binance BTC/USDT Top Trader Long/Short (Positions) +9,65% → 2,3 · Binance BTC/USDT Top Trader (Accounts) −37,54% → 2,69 · OKX BTC Longs/Shorts (Accounts) −39,49% → 2,19 · Binance BTC/USDT Longs/Shorts (Accounts) −38,59% → 2,27

Top Gainers (4h): 1 CLAUDIA $0,013855 +94,18% · 2 FIGHT $0,023123 +33,83% · 3 GTLB $58,92 +28,21% · 4 BULLA $0,0545 +16,91% · 5 VRAX $0,002176 +13,87%

OI Change (4h): 1 CATE $237,17K +50,89% · 2 FIGHT $93,58M +36,65% · 3 ASTEROID $12,65K +28,18% · 4 BULLA $35,81M +20,80% · 5 AT $6,33M +17,43%

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $60260.3 | +2.43% | 0.0043% | $67.74B | +0.69% | $1.21T | $43.36B | -0.39% | +0.63% | $109.99M |
| 2 | ETH | $1677.8 | +2.30% | 0.0052% | $31.96B | +7.07% | $205.34B | $20.14B | -0.55% | +0.93% | $60.60M |
| 3 | SOL | $73.19 | +2.97% | 0.0063% | $4.50B | +1.35% | $43.39B | $4.00B | -0.31% | +1.26% | $4.94M |
| 4 | HYPE | $68.201 | +5.00% | 0.0070% | $2.69B | +4.47% | $17.14B | $2.80B | -1.14% | +5.20% | $4.79M |
| 5 | ZEC | $845.96 | +9.07% | 0.0025% | $6.83B | +9.39% | $14.41B | $1.85B | -0.82% | +5.63% | $18.11M |
| 6 | XRP | $0.9565 | +2.72% | 0.0081% | $1.60B | +0.40% | $60.77B | $1.72B | -0.16% | -1.74% | $2.55M |
| 7 | XAU | $3612.52 | -0.57% | 0.0079% | $4.38B | -1.74% | - | $1.40B | -0.32% | -1.07% | $4.51M |
| 8 | SOXL | $45.32 | +14.80% | 0.0006% | $11.27B | +9.71% | $7.03B | $1.32B | -4.01% | +7.06% | $11.28M |
| 9 | NVDA | $157.03 | +3.46% | 0.0039% | $3.68B | +9.40% | $3.78T | $1.19B | -1.80% | +10.37% | $2.96M |
| 10 | ANT | $110.37 | +4.69% | -0.0312% | $2.41B | -6.20% | $435.03B | $1.03B | -1.87% | +19.07% | $1.42M |
| 11 | SPCX | $137.37 | +0.34% | 0.0009% | $960.39M | -37.64% | $1.87T | $948.49M | -1.05% | -4.96% | $625.22K |
| 12 | BNB | $569.01 | +3.47% | -0.0001% | $533.73M | +23.06% | $74.74B | $932.89M | +0.14% | +5.49% | $426.73K |
| 13 | DOGE | $0.05895 | +1.62% | -0.0004% | $994.05M | +7.52% | $9.27B | $798.03M | +0.27% | +3.87% | $963.61K |
| 14 | NEAR | $3.247 | +9.29% | 0.0066% | $956.94M | +57.72% | $4.28B | $759.96M | -0.95% | +11.32% | $1.95M |
| 15 | GOOGL | $299.1 | +1.65% | 0.0031% | $584.97M | -16.18% | $3.65T | $700.03M | -0.57% | +6.84% | $30.12K |
| 16 | MU | $729.67 | +5.69% | 0.0010% | $1.95B | +11.40% | $830.30B | $594.65M | -4.57% | -0.15% | $1.14M |
| 17 | XAUT | $3600.91 | -0.47% | 0.0001% | $224.68M | -3.87% | $2.70B | $554.30M | -0.44% | -4.61% | $39.19K |
| 18 | EVAA | $14.9212 | -14.24% | 0.0803% | $2.54B | -47.91% | $264.26M | $512.84M | -4.14% | -17.83% | $4.05M |
| 19 | SNDK | $93.33 | +4.88% | 0.0009% | $4.79B | +6.04% | $106.85B | $494.98M | -3.15% | -4.29% | $9.80M |
| 20 | CL | $86.37 | +4.45% | 0.0001% | $753.30M | +9.09% | - | $482.46M | +0.09% | +1.40% | $830.22K |

### ETF Net Inflow (BTC) — 10 filas completas

| Time(UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-01 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-11-30 | 0 | -6.84K | 0 | -225.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7.06K |
| 2026-11-27 | -379.89 | -5.40K | -343.55 | -94.15 | -203.16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6.43K |
| 2026-11-25 | -232.44 | -5.51K | -108.69 | -249.16 | -304.34 | 0 | -162.20 | 0 | 0 | 0 | -1.00K | 0 | -7.58K |
| 2026-11-24 | 0 | -2.86K | -718.48 | -258.00 | -168.19 | 0 | 0 | 0 | +112.67 | 0 | +65.32 | +50.62 | -3.78K |
| 2026-11-23 | 0 | -8.32K | +217.19 | 0 | -205.76 | 0 | 0 | 0 | 0 | 0 | -997.76 | 0 | -9.30K |
| 2026-11-20 | -529.38 | -8.79K | -1.17K | 0 | -112.98 | 0 | 0 | 0 | -27.44 | 0 | -208.20 | +37.12 | -10.80K |
| 2026-11-19 | -220.51 | -8.58K | -728.14 | -496.53 | 0 | 0 | 0 | 0 | 0 | +4.76 | 0 | +786.84 | -9.24K |
| 2026-11-18 | -312.69 | -2.29K | -1.07K | -297.28 | -563.76 | 0 | -27.73 | 0 | 0 | 0 | -161.74 | 0 | -4.72K |
| 2026-11-17 | -272.91 | -3.23K | 0 | -201.99 | 0 | 0 | 0 | -55.51 | 0 | 0 | +16.96 | +44.71 | -3.70K |
| (fila acumulada del sitio) | -455.63K | +800.72K | +183.91K | +33.99K | +40.43K | +5.00K | +13.22K | +9.60K | +5.51K | +2.16K | +36.03K | +11.66K | +686.60K |
| Total | -457.58K | +748.89K | +179.99K | +32.17K | +38.87K | +5.00K | +13.03K | +9.54K | +5.60K | +2.16K | +33.74K | +12.58K | +624.00K |

La fila del 2026-12-01 tiene todos los fondos en guion y total 0: fila sin publicar, no flujo cero. La penúltima fila del panel llega con dos fechas fusionadas y magnitudes de cientos de miles de BTC: es la fila acumulada histórica del sitio, no un día.

## A2 · Volumen

https://www.coinglass.com/volume · captura 2026-12-01T21:37 UTC

Overview 24h: Futures Volume $200,60B (+2,89%) · Spot Volume $17,08B (+5,40%) · BTC Futures Volume $67,74B (+0,68%, 33,77% del volumen de futuros) · BTC Spot Volume $5,92B (+2,32%, 34,67% del volumen spot)

El cambio 24 h del Spot Volume (+5,40%) está dentro de ±100% y es citable en esta corrida.

Ranking de futuros 24h: BTC 67.74B (33,77%) · ETH 31.96B (15,93%) · SOXL 11.27B (5,62%) · ZEC 6.82B (3,40%) · SKHYNIX 5.05B (2,52%) · SNDK 4.79B (2,39%) · SOL 4.50B (2,24%) · XAU 4.38B (2,18%) · NVDA 3.68B (1,84%) · HYPE 2.69B (1,34%)

Volume Gainers (30d): 1 ANT +35506,40% · 2 LNG +12697,88% · 3 USD1 +3776,10% · 4 FIGHT +3241,19% · 5 IGV +2546,13% · 6 NVDL +2465,75% · 7 PIEVERSE +2352,08% · 8 MMT +1717,92% · 9 LISTA +1334,31% · 10 MSCI +1295,10%

## A3 · Open Interest BTC

https://www.coinglass.com/open-interest/BTC · captura 2026-12-01T21:37 UTC

| # | Exchange | OI(BTC) | OI | Cuota | 1h | 4h | 24h | OI/24h_Vol |
|---|---|---|---|---|---|---|---|---|
| — | All | 719.09K BTC | $43.37B | 100% | -0.33% | -0.75% | +0.64% | 0.6403 |
| 1 | CME | 84.84K | $5.11B | 11.79% | -0.44% | -0.52% | -9.02% | 1.169 |
| 2 | Binance | 147.22K | $8.88B | 20.46% | -0.10% | -0.43% | -1.41% | 0.4785 |
| 3 | OKX | 46.13K | $2.78B | 6.41% | -1.06% | -1.72% | +0.49% | 0.3582 |
| 4 | Bybit | 82.79K | $4.99B | 11.51% | -0.87% | -1.51% | +1.99% | 0.7917 |
| 5 | Bitget | 23.50K | $1.42B | 3.26% | -0.27% | -2.16% | -7.51% | 0.4116 |
| 6 | Gate | 60.05K | $3.62B | 8.35% | +1.00% | +0.90% | -1.47% | 0.7846 |
| 7 | KuCoin | 12.65K | $762.68M | 1.75% | -0.49% | -0.13% | +5.09% | 1.6667 |
| 8 | BingX | 12.91K | $778.44M | 1.79% | -2.40% | -3.99% | -12.61% | 0.5486 |
| 9 | MEXC | 106.97K | $6.45B | 14.87% | -0.19% | +0.45% | +18.64% | 1.4236 |
| 10 | Bitunix | 8.13K | $490.12M | 1.13% | +0.45% | -4.77% | -9.54% | 0.1876 |
| 11 | Hyperliquid | 35.31K | $2.13B | 4.9% | -0.81% | -5.43% | -3.96% | 0.4381 |
| 12 | LBank | 2.66K | $160.64M | 0.37% | +0.04% | -0.69% | +2.88% | 0.6093 |
| 13 | Hotcoin | 9.21K | $555.12M | 1.28% | -0.32% | -0.49% | +2.62% | 0.1958 |
| 14 | Crypto.com | 11.13K | $673.60M | 1.55% | -0.14% | -0.23% | +0.10% | 2.5157 |
| 15 | WhiteBIT | 21.15K | $1.27B | 2.93% | -0.03% | +2.61% | +2.10% | 2.3108 |
| 16 | dYdX | 197.21 | $11.88M | 0.02% | -0.38% | -0.53% | +2.17% | 4.1046 |
| 17 | Aster | 6.19K | $373.47M | 0.86% | -0.31% | -0.41% | +1.75% | 0.7591 |
| 18 | HTX | 6.28K | $378.53M | 0.87% | -0.49% | -0.95% | -4.55% | 1.6414 |
| 19 | Deribit | 26.47K | $1.60B | 3.7% | -0.43% | -0.74% | +7.77% | 0.6655 |
| 20 | Bitfinex | 8.91K | $537.48M | 1.23% | -0.41% | -0.63% | +2.60% | 7.2792 |
| 21 | Lighter | 4.15K | $250.43M | 0.57% | -1.76% | +2.06% | +7.35% | 0.2272 |
| 22 | Kraken | 2.23K | $134.71M | 0.31% | +0.26% | +0.57% | -6.67% | 0.2354 |

Verificación: suma de OI por exchange $43,357B vs total declarado $43,37B → 0,03% (tolerancia 0,5%) ✔. Suma de cuotas 99,91% (tolerancia 1 punto) ✔. Ningún venue supera ±30% de cambio de OI 24 h, así que no hay concentración de un solo venue para registrar.

## A4 · Funding Rate

https://www.coinglass.com/FundingRate · captura 2026-12-01T21:38 UTC

Matriz por activo y exchange. Columnas: Binance · OKX · Bybit · KuCoin · MEXC · BingX · Gate · Bitunix · Bitget · WhiteBIT · LBank · tradeXYZ, y luego el bloque Token-M: Binance · OKX · Bybit · Hotcoin.

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | ‖ | Binance TM | OKX TM | Bybit TM | Hotcoin TM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0.0028% | 0.0060% | 0.0055% | -0.0008% | 0.0027% | 0.0057% | 0.0072% | 0.0026% | -0.0071% | 0.0100% | 0.0028% | - | ‖ | 0.0039% | 0.0035% | 0.0084% | 0.0010% |
| ETH | 0.0049% | 0.0084% | 0.0055% | 0.0013% | 0.0049% | 0.0084% | 0.0055% | 0.0049% | 0.0001% | 0.0100% | 0.0049% | - | ‖ | 0.0087% | 0.0034% | 0.0100% | -0.0107% |
| SOL | 0.0100% | 0.0062% | 0.0047% | 0.0074% | 0.0100% | 0.0100% | 0.0003% | -0.0100% | 0.0020% | 0.0082% | 0.0100% | - | ‖ | 0.0100% | 0.0066% | 0.0083% | 0.0003% |
| HYPE | 0.0050%* | 0.0100% | 0.0100% | 0.0050%* | 0.0050%* | 0.0050%* | 0.0050%* | 0.0050% | -0.0006%* | -0.0190%* | 0.0050%* | - | ‖ | - | 0.0100% | -0.0254%* | - |
| ZEC | 0.0007% | -0.0017% | -0.0042% | -0.0071% | 0.0006% | 0.0048% | -0.0014% | 0.0005% | 0.0048% | 0.0100% | 0.0007% | - | ‖ | - | - | - | - |
| XRP | 0.0100% | 0.0100% | 0.0080% | 0.0100% | 0.0100% | 0.0100% | 0.0084% | 0.0150% | 0.0073% | -0.0096% | 0.0100% | - | ‖ | 0.0100% | 0.0060% | 0.0076% | 0.0008% |
| XAU | 0.0060%* | 0.0194% | 0.0022%* | - | 0.0059%* | - | 0.0088%* | 0.0057% | 0.0093%* | - | - | - | ‖ | - | - | - | - |
| SOXL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0008% | 0.0000% | - | 0.0000% | 0.0006%* | ‖ | - | - | - | - |
| NVDA | 0.0023%* | 0.0000% | 0.0000% | 0.0000% | - | - | 0.0288% | 0.0021% | 0.0000% | - | 0.0022%* | -0.0020%* | ‖ | - | - | - | - |
| ANT | -0.0557% | - | -0.0488% | -0.0279% | - | - | -0.0003% | - | -0.0606% | - | - | -0.0023%* | ‖ | - | - | - | - |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0006% | 0.0000% | - | - | 0.0002%* | ‖ | - | - | - | - |
| BNB | 0.0000% | -0.0019% | 0.0030% | -0.0131% | 0.0000% | 0.0028% | -0.0023% | 0.0004% | -0.0003% | 0.0100% | 0.0000% | - | ‖ | 0.0000% | - | - | - |
| DOGE | -0.0019% | 0.0036% | -0.0020% | 0.0053% | -0.0018% | 0.0040% | -0.0029% | 0.0019% | 0.0040% | 0.0100% | -0.0019% | - | ‖ | -0.0043% | -0.0065% | -0.0119% | 0.0007% |
| NEAR | 0.0065% | 0.0059% | 0.0100% | 0.0100% | 0.0063% | 0.0100% | -0.0008% | 0.0061% | 0.0048% | 0.0100% | - | - | ‖ | -0.0072% | - | 0.0100% | - |
| GOOGL | 0.0072% | 0.0000% | 0.0000% | 0.0000% | 0.0072% | - | 0.0000% | 0.0081% | 0.0049% | - | 0.0072% | 0.0006%* | ‖ | - | - | - | - |
| MU | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0007% | 0.0000% | - | - | 0.0006%* | ‖ | - | - | - | - |
| XAUT | -0.0003%* | - | -0.0004%* | 0.0050%* | -0.0003%* | - | 0.0000% | 0.0005% | -0.0019%* | 0.0050%* | - | - | ‖ | - | - | - | - |
| EVAA | 0.1380%* | - | 0.2036%* | 0.1526%* | 0.1381%* | 0.0152%* | -0.0619% | 0.0350% | 0.0188%* | - | 0.1379%* | - | ‖ | - | - | - | - |
| SNDK | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0016% | 0.0000% | - | - | 0.0006%* | ‖ | - | - | - | - |
| CL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | -0.0145% | - | 0.0000% | 0.0000% | 0.0000% | - | - | 0.0003%* | ‖ | - | - | - | - |

BTC positivo en 10 de 11 venues con dato en la columna USDⓈ-M (Bitget −0,0071% y KuCoin −0,0008% son las excepciones). El funding de BingX, el venue del usuario, es 0,0057% para BTC.

## A5 · Long/Short Ratio

https://www.coinglass.com/LongShortRatio · captura 2026-12-01T21:38 UTC

Paneles de cabecera (son <table>):

| Panel | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| 1 (Binance) | 2.27 Bullish | 2.68 🔥 Extremely Bullish | 2.30 Bullish | Bearish |
| 2 (OKX) | 2.19 Bullish | 1.00 Neutral | 1.87 Bullish | 🔥 Extremely Bullish |
| 3 (Bybit) | 2.12 Bullish | 2.12 Bullish | 0.98 Neutral | 🔥 Extremely Bearish |

Las etiquetas Smart Money Sentiment, Whale bias y Extremely Bullish/Bearish son etiquetas del sitio, contradictorias entre paneles: no citables como dirección. Lo citable son los ratios numéricos.

Ranking por activo (no es <table>; leído con __txt). 20 primeras filas:

| # | Activo | Precio | 24h% | Long/Short (5m) | Long% / Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $60290.5 | +2.53% | 0.8198 | 45.05% / 54.95% | Bearish | 2.27 | 🔥 Extremely Bullish | 2.19 | 🔥 Extremely Bearish |
| 2 | ETH | $1678.44 | +2.40% | 0.4388 | 30.50% / 69.50% | 🔥 Extremely Bearish | 2.43 | 🔥 Extremely Bullish | 2.73 | 🔥 Extremely Bearish |
| 3 | SOL | $73.18 | +3.03% | 0.9124 | 47.71% / 52.29% | 🔥 Extremely Bearish | 3.20 | Bearish | 2.45 | 🔥 Extremely Bearish |
| 4 | HYPE | $68.238 | +5.14% | 0.6838 | 40.61% / 59.39% | 🔥 Extremely Bullish | 1.54 | Bullish | 1.48 | 🔥 Extremely Bearish |
| 5 | ZEC | $845.78 | +9.08% | 1.5284 | 60.45% / 39.55% | 🔥 Extremely Bullish | 0.86 | 🔥 Extremely Bullish | 0.60 | - |
| 6 | XRP | $0.9567 | +2.76% | 0.4676 | 31.86% / 68.14% | 🔥 Extremely Bearish | 2.81 | 🔥 Extremely Bullish | 3.14 | 🔥 Extremely Bearish |
| 7 | XAU | $3612.7 | -0.56% | 0.4152 | 29.34% / 70.66% | 🔥 Extremely Bearish | 1.95 | 🔥 Extremely Bearish | 3.48 | - |
| 8 | SOXL | $45.32 | +14.91% | 1.0117 | 50.29% / 49.71% | 🔥 Extremely Bullish | 1.80 | 🔥 Extremely Bearish | 1.72 | - |
| 9 | NVDA | $157.16 | +3.73% | 1.4919 | 59.87% / 40.13% | 🔥 Extremely Bearish | 4.60 | 🔥 Extremely Bearish | 4.61 | - |
| 10 | ANT | $110.4 | +4.21% | 1.4673 | 59.47% / 40.53% | Bullish | 0.33 | - | - | - |
| 11 | SPCX | $137.25 | +0.20% | 0.8748 | 46.66% / 53.34% | 🔥 Extremely Bearish | 3.30 | Bullish | 3.00 | - |
| 12 | BNB | $569.03 | +3.47% | 1.0725 | 51.75% / 48.25% | 🔥 Extremely Bearish | 2.50 | Neutral | 1.57 | - |
| 13 | DOGE | $0.05895 | +1.59% | 0.5492 | 35.45% / 64.55% | 🔥 Extremely Bearish | 2.76 | 🔥 Extremely Bearish | 2.69 | 🔥 Extremely Bearish |
| 14 | NEAR | $3.247 | +9.25% | 0.4535 | 31.20% / 68.80% | Bullish | 1.33 | Bullish | 1.92 | - |
| 15 | GOOGL | $299.17 | +1.60% | 1.0396 | 50.97% / 49.03% | 🔥 Extremely Bearish | 3.95 | Neutral | 5.59 | - |
| 16 | MU | $729.26 | +5.67% | 1.0894 | 52.14% / 47.86% | 🔥 Extremely Bullish | 2.11 | Bullish | 1.41 | - |
| 17 | XAUT | $3600.9 | -0.47% | 4.2938 | 81.11% / 18.89% | 🔥 Extremely Bullish | 1.10 | - | - | - |
| 18 | EVAA | $14.9934 | -14.22% | 1.5088 | 60.14% / 39.86% | 🔥 Extremely Bullish | 0.36 | - | - | - |
| 19 | SNDK | $93.26 | +4.63% | 0.8737 | 46.63% / 53.37% | 🔥 Extremely Bearish | 2.71 | Bearish | 1.73 | - |
| 20 | CL | $86.44 | +4.47% | 1.8523 | 64.94% / 35.06% | Bearish | 1.52 | Bearish | 1.43 | - |

El ranking tiene 14 páginas; se transcriben las 20 primeras filas según método.

## A6 · Fear & Greed

https://www.coinglass.com/pro/i/FearGreedIndex · captura 2026-12-01T21:39 UTC

Distribución histórica de regímenes (vista "All"):

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 431 | 13.46% |
| Fear | 1012 | 31.60% |
| Neutral | 821 | 25.63% |
| Greed | 790 | 24.66% |
| Extreme Greed | 149 | 4.65% |

El valor actual del índice no está en el DOM de esta página: 11 (Extreme Fear), tomado de A1. Con Extreme Fear ocupando el 13,46% de la historia, el régimen de hoy está en la cola.

## A7 · Coinbase Premium

https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index · captura 2026-12-01T21:39 UTC

Current Premium: −0,11% (cambio −0,07%) 30D Average: −0,14% (−0,03%) · 1-Year Average: −0,06% (−0,07%) 1-Year Percentile: 4,93% · Z-Score (1Y): −1,61 — "Relatively Low" Negative Streak: 69 días, desde 2026-09-22

Historical Premium Rate Distribution: Negative 37,30% (373 días) · Near-Zero 44,50% (445 días) · Positive 18,20% (182 días)

Historical Premium Extremes:

| Fecha | Premium | BTC Price | 30D Return |
|---|---|---|---|
| 2026-10-30 | -0.27% | $77,782.75 | -23.74% |
| 2024-03-10 | +0.24% | $68,480.01 | +4.58% |
| 2025-01-01 | -0.24% | $93,347.6 | +12.20% |
| 2026-10-31 | -0.24% | $77,180.42 | -23.19% |
| 2024-03-09 | +0.24% | $68,289.16 | +1.55% |
| 2026-11-21 | -0.23% | $58,815.33 | — |
| 2026-02-05 | -0.23% | $72,998 | -6.70% |
| 2025-01-02 | -0.22% | $94,383.59 | +8.51% |
| 2026-11-22 | -0.22% | $60,086 | — |
| 2026-11-01 | -0.20% | $77,423.98 | — |
| 2024-10-26 | -0.20% | $66,564.51 | +47.30% |
| 2026-02-06 | -0.19% | $62,788.28 | +7.12% |
| 2026-06-04 | -0.19% | $64,018.86 | -2.34% |
| 2024-06-29 | -0.19% | $60,312.36 | +13.15% |
| 2024-12-30 | -0.19% | $93,563.35 | +8.26% |
| 2024-12-31 | -0.18% | $92,620.7 | +12.02% |
| 2026-11-03 | -0.18% | $76,674.12 | — |
| 2024-12-29 | -0.18% | $95,125.59 | +7.29% |
| 2025-10-11 | +0.18% | $112,976.01 | -7.34% |
| 2026-05-28 | -0.18% | $74,316.71 | -19.26% |

Cinco de los veinte extremos históricos de premium son de las últimas seis semanas (10-30, 10-31, 11-01, 11-03, 11-21, 11-22): la ausencia de demanda estadounidense de este período es históricamente extrema, no solo baja.
