---
schema: 3
doc: mercado
fecha: 2026-11-24
captura_utc_inicio: 2026-11-24T21:36:51Z
captura_utc_fin: 2026-11-24T21:39:18Z
btc_precio: 59910.6
viewport: 1600x1200
btc_24h_pct: -2.45
btc_funding_pct: 0.0061
btc_dominance_pct: 58.66
fear_greed: 10
avg_rsi: 45.4
altcoin_season_index: 50
vol_futuros_24h: 216190000000
vol_spot_24h: 17710000000
vol_btc_futuros_24h: 72960000000
vol_btc_spot_24h: 6420000000
oi_total: 101918760528
oi_total_24h_pct: -1.87
oi_btc_total: 39260000000
oi_btc_24h_pct: -0.06
oi_venue_anomalo: Bitunix
oi_venue_anomalo_pct: 31.73
options_oi: 39810000000
options_oi_24h_pct: null
long_short_global: "48.95/51.05"
coinbase_premium_pct: -0.13
coinbase_premium_30d_pct: -0.15
coinbase_premium_zscore: -1.84
coinbase_premium_percentil_1y: 3.56
coinbase_racha_negativa_dias: 62
etf_ultimo_dia: 2026-11-23
etf_flujo_ultimo_dia_btc: -9300
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -8320
etf_dias_negativos_ultimos_10: 8
etf_fila_hoy_publicada: false
anomalias:
---


"A1: Options Open Interest marca +684.03% en 24h (artefacto de panel, supera +-100%). Nivel transcrito ($39.81B), porcentaje a null. No citable."

"A3: Bitunix reporta OI 24h +31.73% (supera +-30%) con OI absoluto de $518.78M. Clasificado como concentracion en un solo venue, no como error. No citable como evidencia."

"A1: la fila ETF de 2026-11-24 viene con todos los fondos en guiones (fila sin publicar). El ultimo dia con dato real es 2026-11-23."

"A1 vs A3: el 24h% del OI de BTC difiere entre la tabla de A1 (-0.06%) y el total 'All' de la tabla de exchanges de A3 (-0.04%). Diferencia despreciable, se registra el de A1."

# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);

# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_, libro_agregado_,

# muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi, viewport;

# oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance_1pct

# y se agregan las vistas libro_futagg_, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h,

# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC

# (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass · Mercado · 2026-11-24

Fecha: martes 24 de noviembre de 2026

Hora local de inicio (UTC-3): 18:36

Ventana UTC de este bloque: 2026-11-24T21:36:51Z / 2026-11-24T21:39:18Z

Método: extracción por JavaScript sobre el DOM del navegador integrado (sesión de CoinGlass iniciada). Sin captura de pantalla, sin OCR, sin llamadas a la API interna. Viewport 1600x1200.

Anomalías: 4 (ver frontmatter). Options OI 24h% y el OI 24h de Bitunix no se citan como evidencia.

## Para el War Room

BTC $59.911, −2.45% en 24h. El mercado cripto entero está en rojo: ETH −2.54%, SOL −4.36%. BTC acumula una caída estructural (el premium de Coinbase registra a BTC en $58.815 el 21-nov como extremo histórico).

ETF spot de BTC: el último día publicado es el 23-nov con −9.300 BTC de salida neta. La fila del 24-nov aún no se publicó. De los 9 días publicados entre los últimos 10 que muestra la tabla, 8 fueron negativos. El fondo que más drena es IBIT (−8.320 BTC el 23-nov, y −8.790 el 20-nov); en el acumulado del período visible IBIT es el único con aporte positivo histórico (+772.26K BTC total), pero el flujo diario reciente es consistentemente de salida.

Coinbase Premium −0,13%, percentil 3,56% a 1 año, Z-score −1,84 ("Relatively Low"), con 62 días consecutivos en negativo desde el 22-sep. Como proxy de demanda institucional estadounidense, es el dato más duro del día: la oferta en EE. UU. pesa más que la demanda desde hace dos meses.

Dominancia de BTC 58,66% (−0,22%) y Altcoin Season Index 50 (NEUTRAL). No hay rotación hacia altcoins; tampoco una huida total hacia BTC.

Fear & Greed Index 10 (Extreme Fear). Históricamente el régimen "Extreme Fear" ocupa solo 424 días (13,27%) de toda la serie: es el régimen más raro después de "Extreme Greed" (149 días, 4,66%).

Acciones y semis en la tabla de OI (variación 24h): SOXL −24,64%, SNDK −12,41%, MU −11,62%, SKHYNIX −8,21%, NVDA −6,81%, ANT −6,80%, SPCX −5,44%, GOOGL −1,25%. El OI de estos nombres también se desarma: SPCX −13,00%, SOXL −12,82%, NVDA −12,34% en 24h.

MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen hoy en el top 20 de OI de CoinGlass.

## Síntesis de mercado

La estructura del día es venta amplia y ordenada, no una purga: el volumen de futuros cae −19,4% en 24h y el spot −43,3%, con liquidaciones de 24h en $388M, un −50,7% menos que ayer. Caída con menos combustible que la de ayer.

El funding sigue positivo en casi toda la matriz (BTC 0,0061%–0,0089%, ETH ~0,009% en once venues): los largos siguen pagando a pesar de la caída. No hay capitulación de posicionamiento en perpetuos.

Contradicción a registrar: el OI total baja solo −1,87% mientras el precio cae −2,45% y los ETF drenan. El apalancamiento no se está desarmando al ritmo del precio.

Coinbase Premium (−0,13%, percentil 3,56%) y el flujo ETF apuntan en la misma dirección: la demanda estadounidense está ausente. Es la lectura con mejor sustento del día.

El Fear & Greed en 10 con régimen históricamente raro es dato de contexto, no señal de entrada: la distribución dice que el régimen existe 13,27% del tiempo, no cuánto dura.

Advertencia de dato: las etiquetas de sentimiento del sitio (Smart Money Sentiment, Whale bias, Extremely Bullish/Bearish) se contradicen entre paneles en la misma página (ver A5). Solo los ratios numéricos son citables.

Advertencia de dato: el +684% de Options OI es artefacto de panel. El nivel ($39,81B) se puede usar; el cambio, no.

Advertencia de dato: Bitunix con +31,73% de OI en 24h es concentración en un solo venue sobre una base chica ($518M). No contamina el agregado, pero no es evidencia de nada.

## A1 · Panorama global

URL: https://www.coinglass.com/

Captura: 2026-11-24T21:37:14Z

Barra superior: 24h Volume $216.168.976.826 (−19,40%) · Open Interest $101.918.760.528 (−1,87%) · 24h Liquidation $388.170.041 (−50,68%) · 24h Long/Short 48,95%/51,05%

Índices: Open Interest 101,94B (−1,85%) · Liquidation 388,17M (−50,68%) · AVG RSI 45,4 (NEUTRAL) · Altcoin Season Index 50 (NEUTRAL) · Gold Futures $3.552,73 (−2,28%) · U.S. Dollar Index $103,755 (−0,48%) · Bitcoin Dominance 58,66% (−0,22%) · Bitcoin Exchange Balance 2,59M BTC (−497,00) · Fear & Greed Index 10 (Extreme Fear)

Derivados (panel): Open Interest $101,92B (−1,87%) · Futures Volume 24h $216,17B (−19,40%) · 24h Liquidation $388,17M (−50,68%) · Options Open Interest $39,81B (+684,03% — artefacto, no citable) · CME BTC Open Interest $5,39B (−5,00%)

Funding de referencia: Binance BTC/USDT (USDⓈ-M) 0,0074% · Binance BTC/USD (Token-M) 0,0064% · Bybit BTC/USDT (Token-M) 0,0042% · OKX BTC/USDT (USDⓈ-M) 0,0088%

Long/Short (paneles): Binance BTC/USDT Top Trader Long/Short (Positions) 1,83 (+15,52%) · Binance BTC/USDT Top Trader (Accounts) 2,97 (−3,10%) · OKX BTC Longs/Shorts (Accounts) 2,59 (−3,00%) · Binance BTC/USDT Longs/Shorts (Accounts) 2,54 (−5,01%)

Top Gainers (4h): GUA $0,04274 +32,85% · OPG $0,1619 +14,42% · STABLE $0,02497 +10,58% · NEARKAT $0,000708 +5,99% · USUAL $0,011662 +4,97%

OI Change % (4h): GUA $11,05M +77,58% · OPG $20,64M +24,77% · SPYX $911,83K +19,37% · STABLE $11,98M +17,53% · BLESS $55,15M +13,59%

Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $59910.6 | -2.45% | 0.0061% | $72.96B | -19.82% | $1.20T | $39.26B | +0.33% | -0.06% | $130.40M |
| 2 | ETH | $1680.33 | -2.54% | 0.0083% | $35.29B | -20.76% | $205.25B | $21.70B | +0.57% | -1.79% | $65.99M |
| 3 | SOL | $69.5 | -4.36% | 0.0021% | $5.80B | -23.48% | $41.12B | $3.90B | +0.83% | +0.89% | $17.46M |
| 4 | HYPE | $59.855 | -7.36% | 0.0075% | $2.05B | -17.65% | $15.08B | $2.37B | +1.85% | -6.67% | $4.06M |
| 5 | XRP | $0.9223 | -2.17% | 0.0053% | $2.27B | -29.16% | $58.55B | $1.73B | +0.44% | -2.73% | $4.50M |
| 6 | XAU | $3559.68 | -2.21% | 0.0064% | $5.19B | -8.49% | - | $1.62B | +0.50% | -1.22% | $5.50M |
| 7 | ZEC | $731.62 | -7.91% | 0.0072% | $5.13B | -11.56% | $12.43B | $1.46B | +1.76% | -0.93% | $13.77M |
| 8 | NVDA | $154.15 | -6.81% | 0.0022% | $5.55B | -53.14% | $3.75T | $1.07B | +0.79% | -12.34% | $8.29M |
| 9 | BNB | $550.27 | -1.66% | 0.0040% | $647.86M | -21.13% | $72.25B | $863.89M | +0.31% | -0.75% | $991.56K |
| 10 | SOXL | $32.58 | -24.64% | 0.0093% | $17.51B | +7.83% | $7.03B | $852.63M | +0.17% | -12.82% | $18.95M |
| 11 | DOGE | $0.05532 | -2.62% | 0.0012% | $1.04B | -12.50% | $8.67B | $741.89M | +0.18% | -1.99% | $1.46M |
| 12 | SPCX | $126.61 | -5.44% | 0.0002% | $2.35B | -18.04% | $1.71T | $700.10M | +0.42% | -13.00% | $2.59M |
| 13 | NEAR | $2.862 | -4.60% | 0.0094% | $877.08M | -15.32% | $3.76B | $668.43M | +1.05% | -2.69% | $3.74M |
| 14 | SKHYNIX | $811.69 | -8.21% | -0.0075% | $3.84B | +7.01% | - | $607.85M | +8.56% | +4.79% | $1.68M |
| 15 | ANT | $81.76 | -6.80% | -0.0009% | $1.94B | -10.92% | $388.36B | $568.34M | +0.29% | -7.29% | $3.41M |
| 16 | XAUT | $3544.38 | -2.17% | -0.0002% | $218.15M | -32.17% | $2.66B | $562.68M | +0.69% | -3.79% | $371.74K |
| 17 | MU | $628.39 | -11.62% | 0.0072% | $2.55B | -30.20% | $712.56B | $505.79M | -1.01% | -5.47% | $2.30M |
| 18 | GOOGL | $279.85 | -1.25% | 0.0008% | $467.02M | -40.27% | $3.40T | $491.92M | +0.65% | -5.94% | $162.72K |
| 19 | CL | $81.7 | +1.59% | 0.0005% | $990.83M | -19.63% | - | $489.73M | +0.12% | +1.54% | $1.14M |
| 20 | SNDK | $77.54 | -12.41% | 0.0036% | $3.80B | -22.35% | $88.73B | $485.34M | +3.65% | +3.85% | $10.27M |

ETF Net Inflow (BTC) — 10 filas completas

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-24 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-11-23 | 0 | -8.32K | +217.19 | 0 | -205.76 | 0 | 0 | 0 | 0 | 0 | -997.76 | 0 | -9.30K |
| 2026-11-20 | -529.38 | -8.79K | -1.17K | 0 | -112.98 | 0 | 0 | 0 | -27.44 | 0 | -208.20 | +37.12 | -10.80K |
| 2026-11-19 | -220.51 | -8.58K | -728.14 | -496.53 | 0 | 0 | 0 | 0 | 0 | +4.76 | 0 | +786.84 | -9.24K |
| 2026-11-18 | -312.69 | -2.29K | -1.07K | -297.28 | -563.76 | 0 | -27.73 | 0 | 0 | 0 | -161.74 | 0 | -4.72K |
| 2026-11-17 | -272.91 | -3.23K | 0 | -201.99 | 0 | 0 | 0 | -55.51 | 0 | 0 | +16.96 | +44.71 | -3.70K |
| 2026-11-16 | -529.78 | +1.17K | -173.02 | -65.84 | 0 | -99.53 | 0 | 0 | -58.18 | 0 | -101.06 | -22.97 | +120.96 |
| 2026-11-13 | 0 | -2.01K | -586.64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -2.60K |
| 2026-11-12 | 0 | - | - | -250.07 | -356.85 | 0 | -82.45 | 0 | 0 | 0 | 0 | +44.61 | -644.76 |
| 2026-11-11 | -530.08 | -3.66K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +122.01 | -4.06K |
| 2026-11-10 / 2024-01-11 (acum.) | -454.57K | +807.97K | +185.11K | +34.31K | +40.79K | +5.10K | +13.30K | +9.60K | +5.57K | +2.16K | +36.13K | +11.52K | +696.98K |
| Total | -456.97K | +772.26K | +181.60K | +32.99K | +39.55K | +5.00K | +13.19K | +9.54K | +5.49K | +2.16K | +34.68K | +12.53K | +652.03K |

La fila del 2026-11-24 tiene todos los fondos en guiones: fila sin publicar, no flujo cero (etf_fila_hoy_publicada: false). De las 10 filas mostradas, 9 están publicadas; de esas 9, 8 son negativas (solo el 16-nov fue positivo, +120,96 BTC). El 21 y 22 de noviembre (sábado y domingo) no tienen fila.

## A2 · Volumen

URL: https://www.coinglass.com/volume

Captura: 2026-11-24T21:37:40Z

Overview 24h: Futures Volume $216,19B (−19,39%) · Spot Volume $17,71B (−43,26%) · BTC Futures Volume $72,96B (−19,82%, 33,75% del volumen de futuros) · BTC Spot Volume $6,42B (−20,92%, 36,24% del volumen spot)

El cambio 24h del Spot Volume (−43,26%) está dentro de ±100%, por lo que es citable en esta corrida.

Ranking de futuros 24h

| Símbolo | Volumen | Cuota |
|---|---|---|
| BTC | 72.96B | 33.75% |
| ETH | 35.29B | 16.32% |
| SOXL | 17.51B | 8.10% |
| SOL | 5.80B | 2.68% |
| NVDA | 5.55B | 2.57% |
| XAU | 5.19B | 2.40% |
| ZEC | 5.13B | 2.37% |
| SKHYNIX | 3.84B | 1.78% |
| SNDK | 3.80B | 1.76% |
| SOXS | 2.81B | 1.30% |

Crypto Volume Gainers (30d), top 10: XLF $56,272 (+1,10% 24h, vol $7,30M, +24.020,43% 30d) · HLT $362,35 (+0,00%, $492,38K, +5.452,13%) · STM $39,88 (−8,47%, $347,14K, +4.453,01%) · IDOL $0,017439 (+5,81%, $33,08M, +3.915,35%) · EVAA $2,133 (−27,96%, $715,90M, +2.602,63%) · HOT $0,0003193 (−3,24%, $7,19M, +2.235,73%) · ABBV $300,06 (+3,89%, $385,62K, +1.967,60%) · PG $172,37 (+1,26%, $260,70K, +1.900,77%) · NVDL $14,47 (−13,41%, $100,89M, +1.786,62%) · PFE $28,49 (+3,71%, $2,35M, +1.656,49%)

## A3 · Open Interest BTC

URL: https://www.coinglass.com/open-interest/BTC

Captura: 2026-11-24T21:37:58Z

| # | Exchange | OI (BTC) | OI | Cuota | 1h | 4h | 24h | OI/24h Vol |
|---|---|---|---|---|---|---|---|---|
| - | All | 655.00K BTC | $39.26B | 100% | +0.39% | -0.05% | -0.04% | 0.5381 |
| 1 | CME | 89.93K BTC | $5.39B | 13.72% | +0.70% | -0.10% | -5.02% | 0.603 |
| 2 | Binance | 139.38K BTC | $8.35B | 21.26% | +0.30% | -1.05% | +0.42% | 0.441 |
| 3 | OKX | 43.30K BTC | $2.59B | 6.6% | +0.15% | -0.12% | +1.36% | 0.2915 |
| 4 | Bybit | 79.59K BTC | $4.77B | 12.14% | +0.64% | +0.40% | -0.90% | 0.8054 |
| 5 | KuCoin | 13.09K BTC | $783.94M | 1.99% | +0.54% | +1.65% | +1.73% | 1.3012 |
| 6 | Gate | 57.73K BTC | $3.46B | 8.81% | +0.62% | +0.29% | +6.97% | 0.6564 |
| 7 | Bitget | 22.64K BTC | $1.36B | 3.45% | +0.76% | -2.35% | -2.24% | 0.4196 |
| 8 | BingX | 11.00K BTC | $658.77M | 1.67% | +0.03% | -2.06% | +0.32% | 0.3802 |
| 9 | MEXC | 56.10K BTC | $3.36B | 8.56% | +1.57% | +2.82% | +2.84% | 0.9082 |
| 10 | Bitunix | 8.66K BTC | $518.78M | 1.32% | -0.97% | -1.37% | +31.73% | 0.1834 |
| 11 | Hyperliquid | 35.48K BTC | $2.13B | 5.41% | -2.11% | -2.20% | -6.91% | 0.6555 |
| 12 | LBank | 2.41K BTC | $144.47M | 0.36% | +0.88% | -0.57% | +2.70% | 0.4904 |
| 13 | Hotcoin | 9.49K BTC | $568.88M | 1.44% | -0.79% | +4.65% | +6.37% | 0.194 |
| 14 | Crypto.com | 11.23K BTC | $682.97M | 1.73% | +0.59% | +0.14% | -2.47% | 0.9569 |
| 15 | WhiteBIT | 19.54K BTC | $1.17B | 2.98% | +0.18% | +1.26% | +0.98% | 0.9183 |
| 16 | HTX | 8.49K BTC | $508.92M | 1.29% | +0.73% | -0.54% | -6.77% | 2.0101 |
| 17 | dYdX | 212.61 BTC | $12.72M | 0.03% | +0.78% | +0.04% | -6.35% | 1.0298 |
| 18 | Deribit | 24.95K BTC | $1.50B | 3.82% | +0.37% | -0.56% | -0.44% | 0.7193 |
| 19 | Bitfinex | 9.22K BTC | $553.03M | 1.4% | +0.35% | -0.47% | -3.55% | 6.8874 |
| 20 | Kraken | 2.12K BTC | $127.10M | 0.32% | +2.14% | +1.55% | -6.64% | 0.2205 |
| 21 | Aster | 6.02K BTC | $360.62M | 0.91% | +0.93% | +0.02% | -3.45% | 0.643 |
| 22 | Lighter | 4.39K BTC | $262.97M | 0.66% | -0.82% | +6.65% | +10.19% | 0.3026 |

Verificaciones: suma de OI por exchange = $39,263B vs total declarado $39,26B (desvío 0,01%, dentro de 0,5%) ✓. Suma de cuotas = 99,87% (dentro de 1 punto) ✓. Bitunix con +31,73% en 24h sobre $518,78M: concentración en un solo venue, no dato contaminado; no se cita como evidencia.

## A4 · Funding Rate

URL: https://www.coinglass.com/FundingRate

Captura: 2026-11-24T21:38:22Z

Matriz de funding por activo y exchange. Las últimas cuatro columnas corresponden al bloque Token-M (Binance, OKX, Bybit, Hotcoin). * = marca del sitio. - = sin dato.

| Activo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance(T) | OKX(T) | Bybit(T) | Hotcoin(T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0.0074% | 0.0088% | 0.0042% | 0.0029% | 0.0073% | 0.0089% | 0.0060% | 0.0076% | 0.0033% | 0.0006% | 0.0074% | - | 0.0064% | 0.0100% | 0.0093% | 0.0044% |
| ETH | 0.0093% | 0.0087% | 0.0075% | 0.0093% | 0.0092% | 0.0091% | 0.0098% | 0.0091% | 0.0042% | 0.0034% | 0.0093% | - | 0.0100% | 0.0100% | 0.0100% | 0.0073% |
| SOL | 0.0032% | -0.0001% | 0.0070% | -0.0070% | 0.0032% | 0.0074% | 0.0071% | -0.0032% | 0.0075% | -0.0241% | 0.0032% | - | 0.0018% | 0.0056% | 0.0074% | 0.0005% |
| HYPE | 0.0050%* | 0.0099% | 0.0100% | 0.0050%* | 0.0050%* | 0.0050%* | 0.0041%* | 0.0050% | 0.0022%* | 0.0050%* | 0.0100%* | - | - | 0.0100% | -0.0401%* | - |
| XRP | 0.0077% | 0.0047% | 0.0060% | 0.0038% | 0.0075% | 0.0074% | 0.0072% | 0.0124% | 0.0045% | -0.0188% | 0.0076% | - | 0.0024% | 0.0045% | 0.0082% | 0.0004% |
| XAU | 0.0065%* | 0.0079% | 0.0000% | - | 0.0064%* | - | 0.0048%* | 0.0064% | 0.0046%* | - | - | - | - | - | - | - |
| ZEC | 0.0060% | 0.0100% | 0.0100% | 0.0084% | 0.0060% | 0.0100% | 0.0079% | 0.0068% | -0.0027% | 0.0100% | 0.0061% | - | - | - | - | - |
| NVDA | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | - | 0.0057% | 0.0138% | 0.0000% | - | 0.0100% | 0.0007%* | - | - | - | - |
| BNB | 0.0000% | 0.0100% | 0.0100% | 0.0100% | 0.0000% | 0.0100% | 0.0100% | 0.0006% | 0.0055% | -0.0026% | 0.0000% | - | 0.0000% | - | - | - |
| SOXL | 0.0079% | 0.0312% | 0.0132% | 0.0347% | 0.0089% | - | 0.0000% | 0.0101% | 0.0177% | - | 0.0081% | 0.0032%* | - | - | - | - |
| DOGE | 0.0002% | 0.0020% | 0.0019% | 0.0021% | 0.0002% | 0.0019% | 0.0011% | 0.0003% | -0.0001% | -0.0009% | 0.0100% | - | -0.0096% | 0.0044% | 0.0100% | 0.0103% |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0067% | 0.0000% | - | - | 0.0015%* | - | - | - | - |
| NEAR | 0.0100% | 0.0081% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0069% | 0.0100% | - | - | 0.0100% | - | 0.0100% | - |
| SKHYNIX | 0.0000% | -0.0723% | 0.0000% | -0.1105%* | 0.0000% | - | 0.0000% | -0.0060% | 0.0000% | - | 0.0000% | - | - | - | - | - |
| ANT | 0.0000% | - | 0.0000% | 0.0000% | - | - | 0.0000% | - | 0.0000% | - | - | -0.0021%* | - | - | - | - |
| XAUT | -0.0019%* | - | -0.0008%* | 0.0050%* | -0.0008%* | - | 0.0000% | 0.0007% | -0.0017%* | 0.0050%* | - | - | - | - | - | - |
| MU | 0.0098% | 0.0072% | 0.0017% | 0.0276% | 0.0097% | - | 0.0120% | 0.0087% | 0.0118% | - | - | 0.0017%* | - | - | - | - |
| GOOGL | 0.0000% | 0.0000% | 0.0000% | 0.0066% | 0.0000% | - | 0.0000% | 0.0017% | 0.0000% | - | 0.0000% | 0.0006%* | - | - | - | - |
| CL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | -0.0200% | - | 0.0000% | 0.0000% | 0.0002%* | - | - | 0.0006%* | - | - | - | - |
| SNDK | 0.0000% | 0.0000% | 0.0155% | 0.0000% | 0.0000% | - | 0.0025% | 0.0017% | 0.0134% | - | - | 0.0030%* | - | - | - | - |

Top funding del día (panel de A1): BNC/USDT 0,2066% · BULLA/USDT 0,2024% · BOBA/USDT 0,1307% · GUA/USDT 0,1241% · CONL/USDT 0,1172%

## A5 · Long/Short Ratio

URL: https://www.coinglass.com/LongShortRatio

Captura: 2026-11-24T21:38:41Z

Paneles de cabecera (tres bloques: Binance, OKX, Bybit)

| Panel | Tipo | Long/Short | Etiqueta del sitio |
|---|---|---|---|
| 1 (Binance) | Retail | 2.54 | Extremely Bullish |
| 1 | Whale Account | 2.97 | Extremely Bullish |
| 1 | Whale Position | 1.83 | Bullish |
| 1 | Smart Money Sentiment | - | Extremely Bearish |
| 2 (OKX) | Retail | 2.60 | Extremely Bullish |
| 2 | Whale Account | 0.72 | Extremely Bearish |
| 2 | Whale Position | 1.85 | Bullish |
| 2 | Smart Money Sentiment | - | Extremely Bullish |
| 3 (Bybit) | Retail | 2.26 | Bullish |
| 3 | Whale Account | 2.26 | Bullish |
| 3 | Whale Position | 0.98 | Neutral |
| 3 | Smart Money Sentiment | - | Extremely Bearish |

Nota obligatoria: las etiquetas Smart Money Sentiment, Whale bias y Extremely Bullish/Bearish son etiquetas del sitio, contradictorias entre paneles: no citables como dirección. En esta captura el Smart Money Sentiment aparece "Extremely Bearish" en los paneles 1 y 3 y "Extremely Bullish" en el 2, con el mismo activo. Lo citable son los ratios numéricos.

Ranking por activo (no es <table>; transcrito con __txt) — 20 primeras filas

| # | Activo | Precio | 24h% | L/S (5m) | Long% | Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $59850 | -2.38% | 1.0125 | 50.31% | 49.69% | Extremely Bearish | 2.54 | Extremely Bullish | 2.60 | Extremely Bearish |
| 2 | ETH | $1678.92 | -2.43% | 0.5901 | 37.11% | 62.89% | Extremely Bearish | 2.15 | Extremely Bullish | 2.96 | Extremely Bearish |
| 3 | SOL | $69.44 | -4.18% | 0.5785 | 36.65% | 63.35% | Extremely Bearish | 3.84 | Extremely Bearish | 2.67 | Extremely Bearish |
| 4 | HYPE | $59.769 | -7.25% | 0.7253 | 42.04% | 57.96% | Extremely Bullish | 1.53 | Neutral | 1.31 | Extremely Bearish |
| 5 | XRP | $0.9214 | -2.07% | 0.9161 | 47.81% | 52.19% | Extremely Bearish | 2.94 | Extremely Bullish | 2.03 | Extremely Bearish |
| 6 | XAU | $3559.31 | -2.23% | 1.1473 | 53.43% | 46.57% | Extremely Bearish | 2.04 | Extremely Bearish | 4.24 | - |
| 7 | ZEC | $730.57 | -7.63% | 0.9956 | 49.89% | 50.11% | Extremely Bullish | 1.07 | Bullish | 1.65 | - |
| 8 | NVDA | $153.98 | -6.88% | 0.7159 | 41.72% | 58.28% | Extremely Bearish | 2.94 | Neutral | 2.83 | - |
| 9 | BNB | $549.81 | -1.61% | 0.9249 | 48.05% | 51.95% | Extremely Bearish | 2.43 | Neutral | 1.26 | - |
| 10 | SOXL | $32.52 | -24.48% | 0.9849 | 49.62% | 50.38% | Extremely Bearish | 5.93 | Extremely Bearish | 5.94 | - |
| 11 | DOGE | $0.05525 | -2.51% | 0.8258 | 45.23% | 54.77% | Extremely Bearish | 2.38 | Extremely Bearish | 3.86 | Extremely Bearish |
| 12 | SPCX | $126.7 | -5.27% | 1.0408 | 51.00% | 49.00% | Extremely Bearish | 4.24 | Bullish | 4.59 | - |
| 13 | NEAR | $2.858 | -4.41% | 0.5669 | 36.18% | 63.82% | Bullish | 1.29 | Bullish | 1.58 | - |
| 14 | SKHYNIX | $811.13 | -8.05% | 0.9175 | 47.85% | 52.15% | Extremely Bearish | 2.51 | Extremely Bearish | 2.93 | - |
| 15 | ANT | $81.71 | -6.76% | 1.1805 | 54.14% | 45.86% | Extremely Bearish | 2.44 | - | - | - |
| 16 | XAUT | $3544.37 | -2.18% | 0.3365 | 25.18% | 74.82% | Extremely Bullish | 1.07 | - | - | - |
| 17 | MU | $628.14 | -11.37% | 0.7749 | 43.66% | 56.34% | Bearish | 3.08 | Bearish | 3.11 | - |
| 18 | GOOGL | $279.8 | -1.25% | 0.3602 | 26.48% | 73.52% | Extremely Bearish | 4.90 | Bearish | 6.40 | - |
| 19 | CL | $81.71 | +1.60% | 3.3764 | 77.15% | 22.85% | Extremely Bearish | 2.33 | Extremely Bearish | 2.18 | - |
| 20 | SNDK | $77.52 | -12.15% | 0.5581 | 35.82% | 64.18% | Extremely Bearish | 5.78 | Extremely Bearish | 5.65 | - |

El ranking tiene 14 páginas; se transcribieron las 20 primeras filas según el método.

## A6 · Fear & Greed

URL: https://www.coinglass.com/pro/i/FearGreedIndex

Captura: 2026-11-24T21:38:57Z

Valor actual tomado de A1 (el DOM de esta página no lo expone): 10 · Extreme Fear.

Distribución histórica de regímenes (toda la serie)

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 424 | 13.27% |
| Fear | 1012 | 31.66% |
| Neutral | 821 | 25.69% |
| Greed | 790 | 24.72% |
| Extreme Greed | 149 | 4.66% |

Total: 3.196 días. El régimen actual (Extreme Fear) es el segundo más raro de la serie.

## A7 · Coinbase Premium

URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index

Captura: 2026-11-24T21:39:18Z

Current Premium: −0,13% (variación +0,04%) · 30D Average −0,15% (−0,07%) · 1-Year Average −0,06% (−0,07%) · 1-Year Percentile 3,56% · Z-Score (1Y) −1,84 ("Relatively Low") · Negative Streak 62 días, desde 2026-09-22

Distribución histórica de la tasa de premium: Negative 36,60% (366 días) · Near-Zero 44,50% (445 días) · Positive 18,90% (189 días)

Historical Premium Extremes

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0.27% | $77,782.75 | - |
| 2024-03-10 | +0.24% | $68,480.01 | +4.58% |
| 2025-01-01 | -0.24% | $93,347.6 | +12.20% |
| 2026-10-31 | -0.24% | $77,180.42 | - |
| 2024-03-09 | +0.24% | $68,289.16 | +1.55% |
| 2026-11-21 | -0.23% | $58,815.33 | - |
| 2026-02-05 | -0.23% | $72,998 | -6.70% |
| 2025-01-02 | -0.22% | $94,383.59 | +8.51% |
| 2026-11-22 | -0.22% | $60,086 | - |
| 2026-11-01 | -0.20% | $77,423.98 | - |
| 2024-10-26 | -0.20% | $66,564.51 | +47.30% |
| 2026-02-06 | -0.19% | $62,788.28 | +7.12% |
| 2026-06-04 | -0.19% | $64,018.86 | -2.34% |
| 2024-06-29 | -0.19% | $60,312.36 | +13.15% |
| 2024-12-30 | -0.19% | $93,563.35 | +8.26% |
| 2024-12-31 | -0.18% | $92,620.7 | +12.02% |
| 2026-11-03 | -0.18% | $76,674.12 | - |
| 2024-12-29 | -0.18% | $95,125.59 | +7.29% |
| 2025-10-11 | +0.18% | $112,976.01 | -7.34% |
| 2026-05-28 | -0.18% | $74,316.71 | -19.26% |

Cuatro de los veinte extremos históricos de la tabla son de noviembre de 2026 (01, 03, 21, 22), y tres más de octubre de 2026 (30, 31). El premium negativo extremo es un fenómeno concentrado en el trimestre en curso.

## Verificaciones cruzadas del bloque

| Métrica | Fuente 1 | Fuente 2 | Divergencia |
|---|---|---|---|
| Liquidaciones 24h | A1 barra $388.170.041 (21:37Z) | C1 $388.28M (21:44Z) | 0,03% ✓ |
| Volumen de futuros 24h | A1 barra $216.168.976.826 (21:37Z) | A2 $216,19B (21:38Z) | 0,01% ✓ |
| OI total | A1 barra $101.918.760.528 (21:37Z) | A3 barra $101.964.852.150 (21:38Z) | 0,05% ✓ |
| OI de BTC | A1 tabla $39,26B | A3 total "All" $39,26B | 0,00% ✓ |

Ninguna divergencia supera el 5%. Las diferencias de precio de BTC entre secciones ($59.910,6 en A1 a las 21:37Z, $59.850 en A5 a las 21:38Z, $59.828,4 en C4 a las 21:45Z) son normales para una corrida de ~12 minutos.
