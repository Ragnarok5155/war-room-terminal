---
schema: 3
doc: mercado
fecha: 2026-11-27
captura_utc_inicio: 2026-11-27T21:36
captura_utc_fin: 2026-11-27T21:48
btc_precio: 59795.2
viewport: 1600x1200
btc_24h_pct: -1.90
btc_funding_pct: 0.0064
btc_dominance_pct: 58.46
fear_greed: 11
avg_rsi: 54.64
altcoin_season_index: 62
vol_futuros_24h: 197798035128
vol_spot_24h: 17300000000
vol_btc_futuros_24h: 66850000000
vol_btc_spot_24h: 5820000000
oi_total: 104366692948
oi_total_24h_pct: -0.17
oi_btc_total: 40570000000
oi_btc_24h_pct: -0.70
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 32040000000
options_oi_24h_pct: null
long_short_global: "49.74/50.26"
coinbase_premium_pct: -0.12
coinbase_premium_30d_pct: -0.15
coinbase_premium_zscore: -1.19
coinbase_premium_percentil_1y: 13.15
coinbase_racha_negativa_dias: 65
etf_ultimo_dia: 2026-11-25
etf_flujo_ultimo_dia_btc: -7580
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -5510
etf_dias_negativos_ultimos_10: 8
etf_fila_hoy_publicada: false
anomalias:
---


"A1 Options Open Interest: cambio 24h +476.45% supera el umbral de ±100%; options_oi_24h_pct va null y el porcentaje no se cita. Nivel transcripto ($32.04B)."

"A1 tabla ETF: la fila 2026-11-27 trae todos los fondos en 0 o guion (fila sin publicar). Ultimo dia publicado: 2026-11-25. Las 10 filas visibles no incluyen 2026-11-26 ni 2026-11-21 (dias sin publicacion)."

"A5 etiquetas Smart Money Sentiment / Whale bias contradictorias entre paneles (Binance: Smart Money Extremely Bearish con Retail 2.97 y Whale Account 3.52 Extremely Bullish): no citables como direccion."

"A6 el valor actual del indice Fear & Greed no esta en el DOM de /pro/i/FearGreedIndex; se toma de A1 (11, Extreme Fear)."

# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_, libro_agregado_, muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance1pct y se agregan las vistas libro_futagg, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass — Mercado · 2026-11-27

Fecha (America/New_York al inicio de la captura): 2026-11-27

Hora local del navegador: 18:36–18:48 (UTC-3)

Ventana UTC: 2026-11-27T21:36 – 2026-11-27T21:48

Método: extracción por JavaScript sobre el DOM (sin captura de pantalla ni OCR, sin llamadas a la API interna). Viewport 1600×1200.

Anomalías: 4 (ver frontmatter). Options OI 24h y las etiquetas de sentimiento del sitio no son citables.

## Para el War Room

BTC cotiza 59.795 USD, −1,90% en 24 h; el mercado total de futuros mueve 197,8 mil millones en 24 h (+55%) y las liquidaciones 24 h suben a 485,5 millones (+136%).

ETF spot de BTC: el último día publicado es el 2026-11-25 con −7.580 BTC netos; la fila de hoy todavía no se publicó. 8 de los 9 días publicados entre el 13 y el 25 de noviembre fueron de salida neta, y el que más drena es IBIT (−5.510 BTC el 25-nov, −8.320 el 23-nov, −8.790 el 20-nov).

Coinbase Premium en −0,12%, percentil 13,15% del último año y z-score −1,19 (“relativamente bajo”), con 65 días consecutivos en negativo desde el 2026-09-22: la demanda institucional estadounidense sigue pagando por debajo del offshore.

Dominancia de BTC 58,46% (−0,44%) y Altcoin Season Index 62 (“neutral”): sin rotación clara hacia altcoins.

Fear & Greed en 11 (Extreme Fear). Históricamente el régimen de Extreme Fear ocupa solo 427 días (13,35% de la serie), de modo que es una lectura estadísticamente infrecuente, no el estado normal del mercado.

Acciones cripto y semis en la tabla de OI: SNDK +12,25%, MU +5,20%, SKHYNIX +4,46%, SOXL +4,39%, NVDA −1,38%, GOOGL −0,17%. MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen en el top 20 por OI de hoy.

Oro y dólar: Gold Futures +2,39% (3.652 USD) y U.S. Dollar Index +0,37% (103,99).

## Síntesis de mercado

La foto es coherente en una sola dirección: precio abajo, sentimiento en pánico extremo, premium estadounidense negativo desde hace 65 días y ETF en salida persistente. No hay contradicción entre esos cuatro.

Lo que sí se contradice es el posicionamiento: el OI total apenas cae (−0,17% en 24 h) mientras el precio pierde 1,9%; no hubo desapalancamiento masivo hoy, solo rotación.

Volumen de futuros +55% en 24 h con volumen spot +22,8%: el movimiento es más derivado que spot, lo que suele amplificar el rango sin cambiar la tenencia real.

Funding de BTC levemente positivo en casi todos los venues (Binance 0,0074%, BingX 0,0076%, WhiteBIT 0,0100%); solo OKX queda en 0,0014%. Los largos siguen pagando, aunque poco.

Las etiquetas de sentimiento del sitio son inservibles hoy: en Binance el panel marca “Smart Money Extremely Bearish” junto a Retail 2,97 y Whale Account 3,52 “Extremely Bullish”. Lo citable son los ratios: retail 2,97–2,98 largo en Binance y OKX, y el taker 4H en 51,62% compra / 48,38% venta.

Advertencia de dato: el +476% de Options OI es artefacto de panel conocido y queda fuera de la síntesis. El +55% del volumen de futuros y el +22,8% del spot sí están dentro de rango y se citan.

El OI por exchange no muestra ningún venue con cambio 24 h superior a ±30%: no hay concentración en un solo venue hoy (máximos: BingX +13,22%, Bitunix −17,72%).

## A1 · Panorama global

URL: https://www.coinglass.com/ — captura 2026-11-27T21:36 UTC

Barra superior: 24h Volume $197.798.035.128 (+55,22%) · Open Interest $104.366.692.948 (−0,17%) · 24h Liquidation $485.605.773 (+135,87%) · 24h Long/Short 49,74%/50,26%.

Índices: Open Interest 104,37B (−0,17%) · Liquidation 485,61M (+135,87%) · AVG RSI 54,64 (NEUTRAL) · Altcoin Season Index 62 (NEUTRAL) · Gold Futures +2,39% $3.652,11 · U.S. Dollar Index +0,37% $103,990 · Bitcoin Dominance −0,44% 58,46% · Bitcoin Exchange Balance +2,37K (2,59M) · Fear & Greed Index 11 (Extreme Fear).

Derivados (panel): Open Interest −0,17% $104,37B · Futures Volume 24h +55,22% $197,80B · 24h Liquidation +135,87% $485,61M · Options Open Interest +476,45% $32,04B (porcentaje artefacto, no citable) · CME BTC Open Interest −1,94% $5,13B.

Funding (panel): Binance BTC/USDT (USDⓈ-M) 0,0075% · Binance BTC/USD (Token-M) 0,0079% · Bybit BTC/USDT (Token-M) 0,0051% · OKX BTC/USDT (USDⓈ-M) 0,0014%.

Long/Short (panel): Binance BTC/USDT Top Trader Long/Short (Positions) 2,05 (+5,61%) · Binance Top Trader (Accounts) 3,52 (+20,90%) · OKX BTC Longs/Shorts (Accounts) 2,98 (+22,13%) · Binance Longs/Shorts (Accounts) 2,97 (+20,90%).

Top Gainers (4h): THE $0,03395 +29,57% · SKY $0,05116 +11,78% · VEIL $0,0002 +11,11% · AVA $0,231 +5,77% · GUA $0,03218 +4,92%. OI Change 4h: THE $7,24M +196,14% · KIMCHI $247,09K +28,19% · BOBA $205,89K +27,20% · WDAY $32,16K +24,17% · SKY $33,09M +18,65%. RSI (4 hour): CHF 100 · PORTAL 97,12 · APD 85,99 · XP 85,86 · AXON 83,9. Liquidación 1h (top): ZEC $112,54K · TAO $52,81K · SKY $49,49K · INJ $45,00K · TA $22,29K.

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $59795.2 | -1.90% | 0.0064% | $66.85B | +42.16% | $1.20T | $40.55B | +0.06% | -0.75% | $188.33M |
| 2 | ETH | $1665.6 | -2.54% | 0.0034% | $35.33B | +67.32% | $203.59B | $19.89B | +0.08% | -0.74% | $125.31M |
| 3 | SOL | $71.93 | +0.24% | 0.0026% | $5.16B | +45.93% | $42.56B | $4.00B | -0.46% | +1.22% | $13.30M |
| 4 | HYPE | $64.079 | +1.05% | 0.0054% | $2.33B | +38.79% | $16.15B | $2.66B | -0.22% | +1.88% | $2.67M |
| 5 | XRP | $0.949 | -0.58% | 0.0059% | $2.12B | +39.71% | $60.23B | $1.75B | +0.24% | -1.41% | $5.49M |
| 6 | ZEC | $738.2 | +2.25% | 0.0074% | $6.88B | +25.89% | $12.49B | $1.62B | -0.28% | +0.19% | $12.28M |
| 7 | SOXL | $35.88 | +4.39% | 0.0073% | $12.56B | +196.44% | $7.03B | $1.40B | -1.07% | +12.78% | $18.70M |
| 8 | XAU | $3660.02 | +2.18% | 0.0011% | $5.43B | +45.81% | - | $1.34B | +0.83% | -1.56% | $5.08M |
| 9 | NVDA | $150.06 | -1.38% | 0.0058% | $3.70B | +107.86% | $3.63T | $1.22B | -0.38% | +9.61% | $7.46M |
| 10 | SPCX | $132.61 | +2.24% | -0.0148% | $1.47B | +251.48% | $1.81T | $935.55M | -0.01% | +1.71% | $1.16M |
| 11 | BNB | $554.13 | -0.65% | 0.0075% | $507.24M | +35.28% | $72.76B | $875.61M | +0.10% | +1.83% | $1.78M |
| 12 | DOGE | $0.05767 | +1.09% | 0.0018% | $950.95M | +47.76% | $9.05B | $758.40M | +0.12% | -0.37% | $1.33M |
| 13 | NEAR | $3.042 | -1.81% | 0.0079% | $856.65M | +5.14% | $3.99B | $702.06M | -0.57% | -5.07% | $2.40M |
| 14 | ANT | $91.45 | +8.37% | -0.0144% | $1.41B | +421.32% | $414.84B | $640.52M | -0.20% | +19.37% | $937.73K |
| 15 | MU | $646.05 | +5.20% | 0.0053% | $1.90B | +127.32% | $734.25B | $576.29M | -0.04% | -13.06% | $2.00M |
| 16 | GOOGL | $276.17 | -0.17% | 0.0030% | $451.65M | +182.62% | $3.35T | $562.98M | -0.14% | +11.47% | $438.00K |
| 17 | XAUT | $3647.2 | +2.19% | 0.0029% | $234.36M | +20.08% | $2.73B | $560.97M | +0.00% | +1.84% | $75.69K |
| 18 | SNDK | $85.21 | +12.25% | 0.0007% | $4.45B | +317.69% | $97.17B | $552.63M | +0.59% | +12.47% | $10.66M |
| 19 | SKHYNIX | $833.16 | +4.46% | 0.0005% | $3.00B | +33.42% | - | $542.10M | -0.40% | -14.65% | $1.10M |
| 20 | CL | $83.33 | -1.91% | 0.0004% | $882.91M | +27.79% | - | $493.50M | +0.12% | +4.22% | $1.74M |

### ETF spot BTC — Net Inflow (BTC), 10 filas completas

| Time(UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-27 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-11-25 | -232.44 | -5.51K | -108.69 | -249.16 | -304.34 | 0 | -162.20 | 0 | 0 | 0 | -1.00K | 0 | -7.58K |
| 2026-11-24 | 0 | -2.86K | -718.48 | -258.00 | -168.19 | 0 | 0 | 0 | +112.67 | 0 | +65.32 | +50.62 | -3.78K |
| 2026-11-23 | 0 | -8.32K | +217.19 | 0 | -205.76 | 0 | 0 | 0 | 0 | 0 | -997.76 | 0 | -9.30K |
| 2026-11-20 | -529.38 | -8.79K | -1.17K | 0 | -112.98 | 0 | 0 | 0 | -27.44 | 0 | -208.20 | +37.12 | -10.80K |
| 2026-11-19 | -220.51 | -8.58K | -728.14 | -496.53 | 0 | 0 | 0 | 0 | 0 | +4.76 | 0 | +786.84 | -9.24K |
| 2026-11-18 | -312.69 | -2.29K | -1.07K | -297.28 | -563.76 | 0 | -27.73 | 0 | 0 | 0 | -161.74 | 0 | -4.72K |
| 2026-11-17 | -272.91 | -3.23K | 0 | -201.99 | 0 | 0 | 0 | -55.51 | 0 | 0 | +16.96 | +44.71 | -3.70K |
| 2026-11-16 | -529.78 | +1.17K | -173.02 | -65.84 | 0 | -99.53 | 0 | 0 | -58.18 | 0 | -101.06 | -22.97 | +120.96 |
| 2026-11-13 | 0 | -2.01K | -586.64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -2.60K |
| Acumulado (desde 2024-01-11) | -457.20K | +761.13K | +180.33K | +32.49K | +39.07K | +5.00K | +13.03K | +9.54K | +5.60K | +2.16K | +33.74K | +12.58K | +637.48K |

La fila 2026-11-27 está sin publicar (todos los fondos en 0 o guion), no es flujo cero.

## A2 · Volumen

URL: https://www.coinglass.com/volume — captura 2026-11-27T21:37 UTC

Overview 24h: Futures Volume $197,81B (+55,23%) · Spot Volume $17,30B (+22,76%) · BTC Futures Volume $66,86B (+42,17%, 33,80% del volumen de futuros) · BTC Spot Volume $5,82B (+36,10%, 33,65% del volumen spot). Los cuatro cambios 24 h están dentro de ±100%, por lo que se citan.

Ranking de futuros 24h: BTC 66,85B (33,79%) · ETH 35,34B (17,86%) · SOXL 12,56B (6,35%) · ZEC 6,88B (3,48%) · XAU 5,43B (2,75%) · SOL 5,15B (2,61%) · SNDK 4,45B (2,25%) · NVDA 3,70B (1,87%) · SKHYNIX 3,00B (1,52%) · SOXS 2,46B (1,25%).

Volume Gainers 30d (top 5): ANT +70.580,15% · IDOL +3.338,70% · HOT +2.559,49% · NVDL +2.157,52% · PIEVERSE +1.896,06%.

Verificación cruzada A1 vs A2 (volumen de futuros 24h): $197,80B vs $197,81B → divergencia 0,005%, dentro de tolerancia.

## A3 · Open Interest BTC

URL: https://www.coinglass.com/open-interest/BTC — captura 2026-11-27T21:38 UTC

| # | Exchange | OI (BTC) | OI | Cuota | 1h | 4h | 24h | OI/Vol24h |
|---|---|---|---|---|---|---|---|---|
| — | All | 677.99K BTC | $40.57B | 100% | +0.15% | +0.28% | -0.70% | 0.6068 |
| 1 | CME | 85.84K | $5.13B | 12.65% | +0.01% | +0.16% | -1.89% | 0.8025 |
| 2 | Binance | 142.60K | $8.53B | 21.02% | +0.02% | -0.20% | -1.25% | 0.4714 |
| 3 | OKX | 45.18K | $2.70B | 6.65% | +0.19% | +1.00% | -0.92% | 0.3259 |
| 4 | Bybit | 79.65K | $4.76B | 11.74% | -0.06% | +0.05% | -5.60% | 0.7948 |
| 5 | KuCoin | 12.68K | $758.48M | 1.86% | +3.32% | +3.70% | +1.57% | 1.3746 |
| 6 | Gate | 63.65K | $3.81B | 9.38% | +0.45% | +1.31% | +2.00% | 0.7854 |
| 7 | Bitget | 23.80K | $1.42B | 3.5% | +0.42% | +0.57% | +0.13% | 0.4554 |
| 8 | BingX | 14.18K | $848.21M | 2.09% | -1.72% | -7.20% | +13.22% | 0.7811 |
| 9 | MEXC | 71.32K | $4.27B | 10.51% | +0.08% | +2.19% | +5.66% | 1.2817 |
| 10 | Bitunix | 7.91K | $472.77M | 1.16% | -0.64% | -2.07% | -17.72% | 0.1973 |
| 11 | Hyperliquid | 35.55K | $2.13B | 5.24% | +0.70% | -2.06% | +2.59% | 0.5955 |
| 12 | LBank | 2.54K | $151.91M | 0.37% | -0.12% | -4.62% | -1.60% | 0.4722 |
| 13 | Hotcoin | 9.26K | $553.60M | 1.36% | +0.94% | +4.15% | +1.74% | 0.2039 |
| 14 | Crypto.com | 11.23K | $687.94M | 1.69% | -0.02% | +0.31% | +0.38% | 1.6387 |
| 15 | WhiteBIT | 19.93K | $1.19B | 2.93% | +0.08% | +0.47% | +0.04% | 2.9616 |
| 16 | HTX | 7.44K | $444.99M | 1.09% | +0.00% | +0.10% | -5.92% | 2.2096 |
| 17 | dYdX | 204.75 | $12.24M | 0.03% | +0.25% | +0.33% | -1.87% | 6.2335 |
| 18 | Deribit | 23.79K | $1.43B | 3.52% | -0.02% | +0.75% | -8.30% | 0.469 |
| 19 | Bitfinex | 8.89K | $532.34M | 1.31% | +0.09% | +0.16% | -1.87% | 8.2741 |
| 20 | Kraken | 2.10K | $125.83M | 0.31% | -0.03% | -0.17% | -2.38% | 0.2288 |
| 21 | Aster | 6.21K | $371.56M | 0.91% | +0.09% | +0.44% | -0.35% | 0.6794 |
| 22 | Lighter | 4.04K | $241.49M | 0.59% | +1.24% | +0.81% | +9.45% | 0.2663 |

Verificaciones: suma de OI por exchange = $40,571B vs $40,57B declarado (0,00%, OK). Suma de cuotas = 99,91% (dentro de 1 punto, OK). Ningún venue supera ±30% en 24 h: no hay concentración en un solo venue.

## A4 · Funding Rate

URL: https://www.coinglass.com/FundingRate — captura 2026-11-27T21:39 UTC

Matriz de funding (columnas: Binance, OKX, Bybit, KuCoin, MEXC, BingX, Gate, Bitunix, Bitget, WhiteBIT, LBank, tradeXYZ; luego el bloque Token-M de Binance, OKX, Bybit, Hotcoin). - = sin mercado; * = marca del sitio.

| Activo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC (predicted) | 0.0074% | 0.0014% | 0.0051% | 0.0043% | 0.0074% | 0.0076% | 0.0048% | 0.0077% | 0.0054% | 0.0100% | 0.0074% | - |
| ETH | 0.0063% | -0.0011% | -0.0009% | 0.0033% | 0.0062% | 0.0070% | 0.0006% | 0.0056% | 0.0072% | -0.0020% | 0.0063% | - |
| SOL | 0.0016% | 0.0095% | 0.0089% | 0.0009% | 0.0014% | 0.0093% | -0.0008% | 0.0002% | 0.0007% | 0.0100% | 0.0016% | - |
| HYPE | 0.0017%* | 0.0058% | 0.0054% | -0.0019%* | 0.0016%* | 0.0037%* | -0.0037%* | 0.0020% | 0.0037%* | 0.0050%* | 0.0017%* | - |
| XRP | 0.0041% | 0.0065% | 0.0077% | 0.0092% | 0.0040% | 0.0075% | 0.0082% | 0.0079% | 0.0041% | 0.0043% | 0.0040% | - |
| ZEC | 0.0067% | 0.0095% | 0.0100% | -0.0023% | 0.0066% | 0.0100% | 0.0034% | 0.0060% | 0.0081% | 0.0100% | 0.0067% | - |
| SOXL | 0.0147% | 0.0046% | 0.0176% | 0.0258% | 0.0149% | - | 0.0000% | 0.0166% | -0.0414% | - | 0.0149% | 0.0006%* |
| XAU | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | - | 0.0000% | 0.0025% | 0.0000% | - | - | - |
| NVDA | 0.0040% | 0.0043% | 0.0000% | 0.0402% | - | - | 0.0046% | 0.0048% | 0.0000% | - | 0.0040% | 0.0006%* |
| SPCX | -0.0281% | 0.0000% | 0.0000% | 0.0000% | -0.0279% | - | 0.0000% | -0.0271% | 0.0000% | - | - | -0.0013%* |
| BNB | 0.0106% | 0.0054% | 0.0094% | 0.0100% | 0.0104% | 0.0104% | 0.0100% | -0.0100% | 0.0038% | -0.0062% | 0.0106% | - |
| DOGE | -0.0029% | 0.0047% | 0.0076% | -0.0022% | -0.0028% | 0.0079% | 0.0012% | 0.0025% | 0.0030% | 0.0100% | -0.0029% | - |
| NEAR | 0.0100% | 0.0100% | 0.0100% | 0.0039% | 0.0100% | 0.0100% | -0.0018% | 0.0100% | 0.0080% | 0.0100% | - | - |
| ANT | -0.0208% | - | -0.0624% | 0.0000% | - | - | 0.0000% | - | 0.0000% | - | - | -0.0014%* |
| MU | 0.0092% | 0.0000% | 0.0000% | 0.0029% | 0.0097% | - | 0.0000% | 0.0059% | 0.0000% | - | - | 0.0006%* |
| GOOGL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0105% | 0.0006% | 0.0034% | - | 0.0000% | 0.0019%* |
| XAUT | 0.0034%* | - | 0.0039%* | 0.0050%* | 0.0039%* | - | 0.0000% | 0.0014% | 0.0006%* | 0.0050%* | - | - |
| SNDK | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0001% | 0.0000% | - | - | 0.0006%* |
| SKHYNIX | 0.0000% | 0.0076% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0001% | 0.0000% | - | 0.0000% | - |
| CL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0200% | - | 0.0000% | 0.0000% | 0.0000% | - | - | 0.0006%* |

Bloque Token-M (Binance / OKX / Bybit / Hotcoin): BTC 0.0079% / 0.0049% / 0.0077% / 0.0043% · ETH -0.0018% / -0.0027% / -0.0005% / 0.0000% · SOL 0.0029% / -0.0036% / 0.0024% / 0.0030% · XRP 0.0075% / 0.0005% / -0.0048% / 0.0110% · DOGE -0.0008% / 0.0100% / 0.0101% / 0.0010% · NEAR 0.0100% / - / 0.0100% / - · HYPE - / 0.0100% / -0.0290%* / - · BNB 0.0039% / - / - / -.

Top funding por par (panel de A1): TSEM/USDT 0,4003% · 哈基米/USDT 0,3692% · SIMO/USDT (valor no visible en el corte).

## A5 · Long/Short Ratio

URL: https://www.coinglass.com/LongShortRatio — captura 2026-11-27T21:40 UTC

Taker Buy/Sell (ventana 4 hour, la que trae la página por defecto): 4H Long Volume $2,26B (51,62%) · 4H Short Volume $2,11B (48,38%).

Encuesta del sitio “What Is Your Current BTC Sentiment?”: Very Bullish 32% · Bullish 20% · Neutral 19% · Bearish 17% · Very Bearish 12%.

Paneles por exchange (BTC). Las etiquetas son del sitio y se contradicen entre paneles: no citables como dirección; lo citable son los ratios.

| Exchange | Retail | Whale Account | Whale Position | Smart Money Sentiment (etiqueta) |
|---|---|---|---|---|
| Binance | 2.97 (Extremely Bullish) | 3.52 (Extremely Bullish) | 2.05 (Bullish) | Extremely Bearish |
| OKX | 2.98 (Extremely Bullish) | 0.75 (Bearish) | 2.92 (Extremely Bullish) | Extremely Bullish |
| Bybit | 2.62 (Extremely Bullish) | 2.62 (Extremely Bullish) | 0.98 (Neutral) | Extremely Bearish |

### Ranking por activo (no es <table>; leído con __txt) — 20 primeras filas

| # | Activo | Precio | 24h% | Long/Short (5m) | Long% / Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $59845.5 | -1.76% | 1.2584 | 55.72% / 44.28% | Extremely Bearish | 2.97 | Extremely Bullish | 2.98 | Extremely Bearish |
| 2 | ETH | $1666.51 | -2.44% | 1.3288 | 57.06% / 42.94% | Extremely Bearish | 2.45 | Extremely Bullish | 3.56 | Extremely Bearish |
| 3 | SOL | $71.99 | +0.36% | 1.7174 | 63.20% / 36.80% | Extremely Bearish | 3.48 | Bearish | 2.55 | Extremely Bearish |
| 4 | HYPE | $64.077 | +0.96% | 1.002 | 50.05% / 49.95% | Extremely Bullish | 1.55 | Bullish | 1.65 | Extremely Bearish |
| 5 | XRP | $0.9498 | -0.57% | 1.7533 | 63.68% / 36.32% | Extremely Bearish | 3.03 | Extremely Bullish | 2.98 | Extremely Bearish |
| 6 | ZEC | $739.26 | +2.38% | 1.0383 | 50.94% / 49.06% | Extremely Bullish | 0.89 | Bullish | 0.76 | - |
| 7 | SOXL | $35.9 | +4.18% | 0.9342 | 48.30% / 51.70% | Extremely Bearish | 4.01 | Extremely Bearish | 3.45 | - |
| 8 | XAU | $3660.02 | +2.18% | 0.2569 | 20.44% / 79.56% | Extremely Bearish | 1.81 | Extremely Bearish | 3.10 | - |
| 9 | NVDA | $150 | -1.46% | 0.4482 | 30.95% / 69.05% | Extremely Bearish | 7.89 | Extremely Bearish | 5.14 | - |
| 10 | SPCX | $132.61 | +2.20% | 1.0986 | 52.35% / 47.65% | Extremely Bearish | 3.85 | Bullish | 3.77 | - |
| 11 | BNB | $554.36 | -0.55% | 1.2732 | 56.01% / 43.99% | Extremely Bearish | 2.52 | Neutral | 1.56 | - |
| 12 | DOGE | $0.05766 | +1.12% | 2.87 | 74.16% / 25.84% | Extremely Bearish | 2.69 | Extremely Bearish | 2.55 | Extremely Bearish |
| 13 | NEAR | $3.044 | -2.06% | 1.5075 | 60.12% / 39.88% | Bearish | 1.47 | Bullish | 2.08 | - |
| 14 | ANT | $91.28 | +8.18% | 0.5373 | 34.95% / 65.05% | Extremely Bearish | 1.43 | - | - | - |
| 15 | MU | $645.58 | +5.08% | 0.6271 | 38.54% / 61.46% | Bearish | 3.04 | Bullish | 2.77 | - |
| 16 | GOOGL | $276.14 | -0.17% | 1.0991 | 52.36% / 47.64% | Extremely Bearish | 5.89 | Bearish | 7.03 | - |
| 17 | XAUT | $3647.33 | +2.20% | 11.5786 | 92.05% / 7.95% | Extremely Bullish | 1.05 | - | - | - |
| 18 | SNDK | $85.16 | +12.19% | 1.1612 | 53.73% / 46.27% | Extremely Bearish | 2.90 | Extremely Bearish | 2.15 | - |
| 19 | SKHYNIX | $833.2 | +4.39% | 0.8657 | 46.40% / 53.60% | Extremely Bearish | 3.52 | Extremely Bearish | 2.89 | - |
| 20 | CL | $83.35 | -1.81% | 0.8096 | 44.74% / 55.26% | Extremely Bearish | 2.01 | Extremely Bearish | 1.76 | - |

## A6 · Fear & Greed

URL: https://www.coinglass.com/pro/i/FearGreedIndex — captura 2026-11-27T21:41 UTC

Distribución histórica de regímenes (serie completa, 3.199 días):

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 427 | 13.35% |
| Fear | 1012 | 31.63% |
| Neutral | 821 | 25.66% |
| Greed | 790 | 24.70% |
| Extreme Greed | 149 | 4.66% |

Valor actual (tomado de A1, porque no está en el DOM de esta página): 11 — Extreme Fear.

## A7 · Coinbase Premium

URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index — captura 2026-11-27T21:41 UTC

Current Premium −0,12% (cambio +0,01%) · 30D Average −0,15% (−0,06%) · 1-Year Average −0,06% (−0,07%) · 1-Year Percentile 13,15% · Z-Score (1Y) −1,19 (“Relatively Low”) · Negative Streak 65 días, desde 2026-09-22.

Distribución histórica del premium: Negativo 36,90% (369 días) · Cercano a cero 44,50% (445 días) · Positivo 18,60% (186 días).

Extremos históricos (top 20):

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0.27% | $77,782.75 | - |
| 2024-03-10 | +0.24% | $68,480.01 | +4.58% |
| 2025-01-01 | -0.24% | $93,347.60 | +12.20% |
| 2026-10-31 | -0.24% | $77,180.42 | - |
| 2024-03-09 | +0.24% | $68,289.16 | +1.55% |
| 2026-11-21 | -0.23% | $58,815.33 | - |
| 2026-02-05 | -0.23% | $72,998.00 | -6.70% |
| 2025-01-02 | -0.22% | $94,383.59 | +8.51% |
| 2026-11-22 | -0.22% | $60,086.00 | - |
| 2026-11-01 | -0.20% | $77,423.98 | - |
| 2024-10-26 | -0.20% | $66,564.51 | +47.30% |
| 2026-02-06 | -0.19% | $62,788.28 | +7.12% |
| 2026-06-04 | -0.19% | $64,018.86 | -2.34% |
| 2024-06-29 | -0.19% | $60,312.36 | +13.15% |
| 2024-12-30 | -0.19% | $93,563.35 | +8.26% |
| 2024-12-31 | -0.18% | $92,620.70 | +12.02% |
| 2026-11-03 | -0.18% | $76,674.12 | - |
| 2024-12-29 | -0.18% | $95,125.59 | +7.29% |
| 2025-10-11 | +0.18% | $112,976.01 | -7.34% |
| 2026-05-28 | -0.18% | $74,316.71 | -19.26% |

Tres de los diez extremos negativos más profundos de la serie son de noviembre de 2026 (11-21, 11-22, 11-03) y dos de fines de octubre de 2026.
