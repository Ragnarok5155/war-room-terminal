---
schema: 3
doc: mercado
fecha: 2026-12-11
captura_utc_inicio: 2026-12-11T21:36:23Z
captura_utc_fin: 2026-12-11T21:38:56Z
btc_precio: 46748.7
viewport: 1600x1200
btc_24h_pct: -1.62
btc_funding_pct: 0.0020
btc_dominance_pct: 55.22
fear_greed: 6
avg_rsi: 48.28
altcoin_season_index: 72
vol_futuros_24h: 170600000000
vol_spot_24h: 14770000000
vol_btc_futuros_24h: 60550000000
vol_btc_spot_24h: 4950000000
oi_total: 91663650238
oi_total_24h_pct: 0.17
oi_btc_total: 35010000000
oi_btc_24h_pct: -0.82
oi_venue_anomalo: "dYdX On-chain"
oi_venue_anomalo_pct: -44.22
options_oi: null
options_oi_24h_pct: null
long_short_global: 49.16
coinbase_premium_pct: -0.09
coinbase_premium_30d_pct: -0.12
coinbase_premium_zscore: 0.53
coinbase_premium_percentil_1y: 65.75
coinbase_racha_negativa_dias: 79
etf_ultimo_dia: 2026-12-10
etf_flujo_ultimo_dia_btc: -809.47
etf_fondo_mayor_salida: FBTC
etf_fondo_mayor_salida_btc: -817.40
etf_dias_negativos_ultimos_10: 5
etf_fila_hoy_publicada: false
anomalias:
  - "Options Open Interest no aparece en la barra superior de A1 en esta corrida: options_oi y options_oi_24h_pct van null. No citable."
  - "La tabla ETF Net Inflow muestra solo 9 filas diarias publicadas (2026-11-30 a 2026-12-10, sin 12-05 ni 12-06, fin de semana) mas una fila acumulada '2026-11-27 2024-01-11'. etf_dias_negativos_ultimos_10 = 5 sobre 9 filas publicadas, no sobre 10."
  - "oi_venue_anomalo dYdX On-chain -44.22% en 24h: concentracion en un solo venue sobre un OI de 6.33M USD (0.01% del total). No citable como evidencia."
  - "HTX marca +36.89% de OI en la ventana de 5m (no 24h); se registra como concentracion en un solo venue, no citable."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass — Mercado (Bloque A)

**Fecha:** 2026-12-11 · **Hora local de inicio:** 18:36 (UTC-3) · **Ventana UTC:** 21:36:23 – 21:38:56
**Método:** extracción por JavaScript sobre el DOM, viewport 1600x1200. Sin OCR ni capturas.
**Anomalías:** 4 (ver frontmatter). Options OI ausente del panel; tabla ETF con 9 filas diarias; dYdX y HTX con concentración en un solo venue.

## Para el War Room

- BTC en **46.748,7 USD, −1,62% en 24 h**; se mantiene por debajo de 47.000 tras llegar a estar sobre 52.000 a comienzos de diciembre.
- **ETF spot de BTC:** el último día publicado es el **2026-12-10 con −809 BTC netos**. La fila de hoy todavía no se publicó. De las 9 jornadas publicadas visibles, **5 fueron negativas**, y el fondo que más drena es **FBTC (Fidelity), −817 BTC** ese día; IBIT aportó +809 BTC, pero acumula −10.000 y −7.140 BTC los días 4 y 3 de diciembre.
- **Coinbase Premium −0,09%**, con **percentil 65,75% a un año** y Z-score 0,53 (normal): la racha negativa va por **79 días consecutivos desde el 2026-09-22**. La demanda institucional estadounidense sigue descontada frente al offshore, aunque el premium actual es menos negativo que el promedio de 30 días (−0,12%).
- **Dominancia de BTC 55,22%** (−0,16%) y **Altcoin Season Index 72** (etiqueta "NEUTRAL" del sitio): el capital no está rotando hacia BTC en términos relativos.
- **Fear & Greed en 6, "Extreme Fear"**: el régimen de miedo extremo ocupa solo el **13,73% de la historia (441 días)** del índice, frente a 31,50% de "Fear" y 25,55% de "Neutral".
- **Acciones y semis en la tabla de OI:** **SOXL +11,50%**, **MU +7,43%**, **NVDA +1,89%**, **SNDK +0,99%**, **SKHYNIX +0,15%**, **GOOGL −0,74%**. No aparecen MSTR, COIN, CRCL, BMNR, IREN ni CRWV en el top 20 por open interest de hoy (CRCL sí figura en la tabla de liquidaciones, −2,37%).
- Macro de referencia en la barra: **oro futuros +1,18% a 3.726,45**, **DXY −0,17% a 105,160**, **SP500 +0,59% a 7.078,9**, **Nasdaq (XYZ100) +1,57%**.

## Síntesis de mercado

- Coincide: precio en caída (−1,62%), sentimiento en miedo extremo (F&G 6) y addresses in profit en el percentil 2 de 4 años (bloque D). Es un mercado descontado, no un mercado eufórico corrigiendo.
- Coincide: el funding de BTC es casi plano (0,0020% en Binance predicho, mezcla de positivos y negativos entre venues). No hay apalancamiento largo pagando prima, lo que suele acompañar a los pisos de liquidación por sobre-apalancamiento y no a los techos.
- Se contradice: el ratio taker 4h de BTC está 48,9%/51,1% (vendedores levemente al mando) mientras el retail de Binance, OKX y Bybit está largo 2,0–2,3 a 1. Retail largo contra flujo vendedor es la configuración que precede a purgas de largos, y los datos de liquidación (bloque C, 70,7% largos en 24 h) confirman que eso ya está ocurriendo.
- Se contradice: el OI total sube +0,17% en 24 h mientras el precio cae −1,62%. Se están abriendo posiciones contra la caída, no cerrándose. En BTC el OI en monedas cae −0,82%, es decir el apalancamiento se reduce en BTC pero crece en el resto del mercado (ANT +17,95%, MU +18,80%, XYZ100 +33,86%).
- Advertencia de dato: el volumen de futuros (−9,00%) y el spot (−9,30%) caen a la par, ambos dentro de rango citable. El volumen de futuros de BTC cae más (−11,76%) que el agregado: menos actividad relativa en BTC que en acciones tokenizadas y oro.
- Advertencia de dato: Options Open Interest no vino en el panel esta corrida; no hay lectura de opciones hoy.
- Advertencia de dato: el premium de Coinbase en el percentil 65,75% con valor negativo no es contradictorio: el 38,20% de la historia (382 días) tuvo premium negativo, así que −0,09% es "menos negativo que la mayoría de los días negativos".
- Las etiquetas Smart Money Sentiment y Whale bias del sitio son contradictorias entre paneles (Binance marca Whale Account "Extremely Bullish" 2,58 y Smart Money "Extremely Bearish" a la vez): **etiqueta del sitio, contradictoria entre paneles: no citable como dirección**. Lo citable son los ratios numéricos.

## A1 · Panorama global
`https://www.coinglass.com/` · captura 21:36:23–21:37:05 UTC

**Barra superior:** 24h Volume $170.615.199.231 (−8,99%) · Open Interest $91.663.650.238 (+0,17%) · 24h Liquidation $374.525.953 (−5,30%) · 24h Long/Short 49,16%/50,84%

**Índices:** AVG RSI 48,28 (NEUTRAL) · Altcoin Season Index 72 (NEUTRAL) · Gold Futures +1,18% $3.726,45 · U.S. Dollar Index −0,17% $105,160 · Bitcoin Dominance −0,16% 55,22% · Bitcoin Exchange Balance +10,00 → 2,61M · Fear & Greed Index 6 (Extreme Fear)

*Options Open Interest: ausente del panel en esta corrida → null.*

**Top Gainers (5m):** 1 SKYAI1 $0,06254 +12,55% · 2 SKYAI $0,06257 +12,48% · 3 龙虾 $0,0098 +8,30% · 4 LONGXIA $0,00979 +8,06% · 5 ANTO $26,298 +6,56%
**OI Change (5m):** 1 GT $1,51M +17,06% · 2 BABYDOGE $5,88K +14,91%

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $46748.7 | -1.62% | 0.0020% | $60.55B | -11.76% | $938.80B | $35.02B | +0.30% | -2.13% | $156.35M |
| 2 | ETH | $1443.71 | -1.35% | 0.0005% | $25.23B | -4.98% | $176.66B | $18.43B | +0.00% | +0.31% | $53.43M |
| 3 | SOL | $56.71 | -3.80% | 0.0097% | $4.75B | +7.43% | $33.59B | $3.25B | +0.28% | -2.71% | $17.24M |
| 4 | HYPE | $59.479 | -2.22% | 0.0055% | $1.29B | -21.18% | $14.85B | $2.36B | +0.98% | +1.44% | $5.39M |
| 5 | XAU | $3734.69 | +1.17% | 0.0014% | $5.44B | -22.68% | - | $1.50B | -0.25% | +10.19% | $6.29M |
| 6 | ZEC | $709.45 | -6.76% | 0.0091% | $4.37B | -19.40% | $12.08B | $1.40B | +1.63% | -3.12% | $10.02M |
| 7 | ANT | $121.67 | +5.17% | -0.0191% | $1.61B | +4.18% | $433.30B | $1.33B | +2.69% | +17.95% | $584.29K |
| 8 | NVDA | $128.37 | +1.89% | 0.0013% | $3.00B | -35.19% | $3.06T | $1.32B | -0.57% | -3.80% | $2.99M |
| 9 | XRP | $0.7724 | -2.22% | 0.0033% | $1.53B | -10.07% | $49.18B | $1.31B | +0.18% | +0.26% | $4.32M |
| 10 | BNB | $444.21 | +0.03% | 0.0017% | $480.69M | -9.27% | $58.45B | $811.47M | +0.38% | -1.04% | $1.50M |
| 11 | SOXL | $34.21 | +11.50% | 0.0001% | $11.15B | -13.60% | $7.03B | $773.97M | -0.37% | +11.33% | $11.52M |
| 12 | NEAR | $2.551 | -3.55% | 0.0021% | $698.71M | -16.08% | $3.35B | $584.65M | +1.42% | -1.91% | $2.04M |
| 13 | SPCX | $144.01 | +4.13% | 0.0007% | $1.03B | +4.87% | $1.97T | $583.41M | +2.25% | +3.74% | $1.02M |
| 14 | GOOGL | $270.06 | -0.74% | 0.0021% | $566.97M | +27.36% | $3.26T | $573.73M | -0.05% | -4.22% | $702.09K |
| 15 | DOGE | $0.04712 | -1.03% | 0.0027% | $750.46M | -8.99% | $7.39B | $555.27M | +0.54% | -1.26% | $1.78M |
| 16 | XAUT | $3708.68 | +0.95% | 0.0008% | $243.89M | -38.37% | $2.78B | $529.73M | +0.12% | +4.08% | $346.46K |
| 17 | MU | $760.98 | +7.43% | 0.0003% | $2.27B | -20.84% | $858.86B | $511.98M | +2.85% | +18.80% | $1.77M |
| 18 | SP500 | $7078.9 | +0.59% | 0.0004% | $501.59M | -19.89% | - | $485.63M | -2.90% | +4.58% | $445.59 |
| 19 | XYZ100 | $26321 | +1.57% | -0.0011% | $576.48M | -0.89% | - | $442.37M | -2.23% | +33.86% | $0 |
| 20 | CL | $76.36 | -5.65% | -0.0248% | $1.03B | +98.49% | - | $441.76M | -0.24% | -3.77% | $2.81M |

### ETF Net Inflow (BTC) — 10 filas completas

| Time(UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-11 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-12-10 | -620.98 | +809.46 | -817.40 | 0 | -172.61 | 0 | -73.41 | +93.25 | +109.12 | +15.87 | 0 | -152.77 | -809.47 |
| 2026-12-09 | 0 | +1.29K | +2.75K | 0 | -131.06 | 0 | -73.99 | 0 | 0 | 0 | -88.78 | 0 | +3.74K |
| 2026-12-08 | -232.09 | +2.87K | +6.29K | 0 | -37.98 | 0 | 0 | 0 | 0 | 0 | -65.41 | 0 | +8.82K |
| 2026-12-07 | 0 | -2.58K | +7.34K | +646.50 | 0 | - | +73.27 | 0 | 0 | 0 | 0 | -866.31 | +4.61K |
| 2026-12-04 | -213.91 | -10.00K | 0 | +126.83 | -198.77 | 0 | 0 | 0 | 0 | 0 | +81.40 | +66.26 | -10.14K |
| 2026-12-03 | -1.01K | -7.14K | -3.46K | -81.49 | -302.21 | 0 | 0 | 0 | -50.93 | 0 | -188.45 | +76.40 | -12.15K |
| 2026-12-02 | 0 | +3.71K | -283.23 | 0 | -108.94 | 0 | 0 | 0 | 0 | 0 | -132.40 | 0 | +3.19K |
| 2026-12-01 | +703.18 | -6.69K | +352.43 | 0 | -302.08 | 0 | 0 | 0 | 0 | 0 | +568.92 | +87.27 | -5.28K |
| 2026-11-30 | 0 | -6.84K | 0 | -225.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7.06K |
| 2026-11-27 2024-01-11 (acum.) | -457.58K | +755.73K | +179.99K | +32.39K | +38.87K | +5.00K | +13.03K | +9.54K | +5.60K | +2.16K | +33.74K | +12.58K | +631.06K |
| Total | -458.95K | +731.16K | +192.16K | +32.86K | +37.62K | +5.00K | +12.96K | +9.64K | +5.66K | +2.18K | +33.92K | +11.79K | +615.99K |

La fila 2026-12-11 tiene todos los fondos en 0/`-`: **fila sin publicar**, no flujo cero.

## A2 · Volumen
`https://www.coinglass.com/volume` · captura 21:37:05 UTC

- **Futures Volume 24h:** $170,60B (−9,00%)
- **Spot Volume 24h:** $14,77B (−9,30%)
- **BTC Futures Volume:** $60,55B (−11,76%) — 35,49% del volumen de futuros
- **BTC Spot Volume:** $4,95B (−17,55%) — 33,53% del volumen spot

**Ranking de futuros 24h:** BTC 60,53B (35,48%) · ETH 25,22B (14,78%) · SOXL 11,15B (6,53%) · XAU 5,44B (3,19%) · SOL 4,74B (2,78%) · ZEC 4,37B (2,56%) · SNDK 3,10B (1,82%) · NVDA 3,00B (1,76%) · SOXS 2,32B (1,36%) · MU 2,27B (1,33%)

**Volume Gainers (30d):** ANT +10306,53% · FIGHT +6658,05% · IVV +5230,36% · IGV +3031,73% · USD1 +2503,95% · POWER +2473,57% · MMT +2308,12% · ZETA +2196,58% · EDEN +1852,06% · MEME +1724,54%

Verificación cruzada A1 vs A2 en volumen de futuros 24h: $170,615B (21:36 UTC) vs $170,60B (21:37 UTC) → 0,01% de divergencia, dentro de tolerancia.

## A3 · Open Interest BTC
`https://www.coinglass.com/open-interest/BTC` · captura 21:37:24 UTC

**Overview:** BTC $35,01B · ETH $18,42B · SOL $3,24B · HYPE $2,36B · ZEC $1,39B · XRP $1,31B

| Exchange | OI (BTC) | OI (USD) | Share | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|
| Total | 746.87K BTC | $35.01B | 100.00% | +0.01% | -0.10% | +0.08% | -0.82% | 1.73 | 3.73% |
| 1 Binance | 157.71K | $7.37B | 21.05% | -0.03% | -0.20% | -0.21% | -2.14% | -- | 0.79% |
| 2 CME Institutional | 97.48K | $4.62B | 13.19% | 0.00% | 0.00% | 0.00% | 0.00% | -- | 0.49% |
| 3 MEXC | 87.28K | $4.08B | 11.65% | -0.09% | -0.26% | +0.83% | -3.08% | -- | 0.43% |
| 4 Bybit | 79.99K | $3.74B | 10.68% | -0.00% | +0.20% | +0.75% | -4.34% | -- | 0.40% |
| 5 Gate | 69.72K | $3.26B | 9.30% | +0.11% | -0.51% | -1.17% | +4.27% | -- | 0.35% |
| 6 OKX | 44.80K | $2.09B | 5.98% | -0.05% | -0.54% | +0.81% | +1.53% | -- | 0.22% |
| 7 Hyperliquid On-chain | 43.49K | $2.03B | 5.80% | +0.07% | +1.19% | -0.24% | +1.18% | -- | 0.22% |
| 8 Deribit Coin-margined | 35.64K | $1.67B | 4.77% | -0.12% | -0.25% | +1.02% | -1.64% | -- | 0.18% |
| 9 Bitget | 23.58K | $1.10B | 3.14% | -0.29% | -0.65% | -1.20% | -0.94% | -- | 0.12% |
| 10 WhiteBIT | 21.80K | $1.02B | 2.91% | -0.01% | -0.32% | +0.17% | +1.56% | -- | 0.11% |
| 11 BingX | 17.00K | $795.02M | 2.27% | -0.61% | -0.27% | +0.28% | -4.92% | -- | 0.08% |
| 12 KuCoin | 13.21K | $617.24M | 1.76% | +0.03% | +0.23% | -0.52% | -1.92% | -- | 0.07% |
| 13 Crypto.com | 11.18K | $547.91M | 1.56% | -0.01% | -0.08% | -0.05% | -0.08% | -- | 0.06% |
| 14 Hotcoin | 10.30K | $481.80M | 1.37% | 0.00% | 0.00% | 0.00% | -4.47% | -- | 0.05% |
| 15 Bitfinex | 9.61K | $449.85M | 1.28% | -0.00% | +0.02% | +0.03% | +5.33% | -- | 0.05% |
| 16 Bitunix | 7.58K | $354.23M | 1.01% | -0.16% | +0.42% | +1.03% | +15.20% | -- | 0.04% |
| 17 Aster On-chain | 5.55K | $259.27M | 0.74% | -0.00% | -0.48% | -0.39% | +0.18% | -- | 0.03% |
| 18 Lighter On-chain | 3.95K | $184.70M | 0.52% | -0.40% | +0.87% | +0.80% | -1.35% | -- | 0.02% |
| 19 Kraken | 2.88K | $134.41M | 0.38% | +0.03% | -0.75% | -0.58% | +12.53% | -- | 0.01% |
| 20 LBank | 2.64K | $123.47M | 0.35% | -0.04% | +0.05% | -0.27% | +0.50% | -- | 0.01% |
| 21 HTX | 1.36K | $63.49M | 0.18% | +36.89% | +2.11% | +0.62% | +4.27% | -- | <0.01% |
| 22 dYdX On-chain | 135.47 BTC | $6.33M | 0.01% | +0.00% | +0.02% | +0.05% | -44.22% | -- | <0.01% |

**Verificaciones:** suma de OI por exchange = $34,997B vs total declarado $35,01B → 0,04% ✓ (tolerancia 0,5%). Suma de cuotas = 99,90% → ✓ (tolerancia 1 punto). Cruce con A1: $35,01B (A3) vs $35,02B (A1) → ✓.

**Concentración en un solo venue:** dYdX On-chain −44,22% en 24h (OI $6,33M) y HTX +36,89% en 5m. Registrados como concentración en un solo venue, no como error. No citables como evidencia.

## A4 · Funding Rate
`https://www.coinglass.com/FundingRate` · captura 21:37:51 UTC

Matriz por activo y exchange (perpetuos; las últimas cuatro columnas son el bloque de funding alternativo del sitio):

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC (predicted) | 0.0016% | -0.0044% | 0.0011% | -0.0036% | 0.0015% | 0.0025% | 0.0027% | 0.0015% | 0.0025% | 0.0008% | 0.0016% | - |
| ETH | 0.0004% | -0.0006% | -0.0008% | -0.0011% | 0.0003% | 0.0002% | -0.0023% | 0.0004% | -0.0008% | 0.0075% | 0.0004% | - |
| SOL | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | -0.0100% | 0.0100% | 0.0100% | 0.0100% | - |
| HYPE | 0.0050%* | -0.0006% | -0.0061% | 0.0050%* | 0.0050%* | 0.0050%* | 0.0007%* | 0.0050% | -0.0007%* | 0.0050%* | 0.0050%* | - |
| XAU | 0.0024%* | 0.0000% | 0.0000% | - | 0.0023%* | - | 0.0000% | 0.0012% | 0.0000% | - | - | - |
| ZEC | 0.0100% | 0.0100% | 0.0071% | 0.0100% | 0.0100% | 0.0100% | 0.0058% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | - |
| ANT | -0.0314% | - | -0.0177% | 0.0000% | - | - | 0.0000% | - | -0.0305% | - | - | -0.0049%* |
| NVDA | 0.0006% | 0.0000% | 0.0000% | 0.0136% | - | - | 0.0000% | 0.0004% | 0.0000% | - | 0.0006% | 0.0015%* |
| XRP | 0.0012% | 0.0091% | 0.0012% | -0.0003% | 0.0012% | 0.0092% | 0.0061% | 0.0063% | 0.0068% | 0.0100% | 0.0012% | - |
| BNB | 0.0000% | 0.0037% | 0.0049% | 0.0015% | 0.0000% | 0.0050% | 0.0028% | -0.0006% | 0.0033% | 0.0004% | 0.0000% | - |
| SOXL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0053% | 0.0000% | - | 0.0000% | 0.0004%* |
| NEAR | 0.0081% | -0.0009% | 0.0054% | -0.0006% | 0.0081% | 0.0082% | -0.0048% | 0.0082% | 0.0003% | 0.0100% | - | - |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0002% | 0.0000% | - | - | -0.0001%* |
| GOOGL | 0.0009% | 0.0030% | 0.0000% | 0.0129% | 0.0007% | - | 0.0019% | 0.0007% | 0.0000% | - | 0.0009% | 0.0006%* |
| DOGE | 0.0024% | 0.0029% | 0.0051% | -0.0064% | 0.0023% | 0.0046% | 0.0021% | 0.0009% | 0.0030% | 0.0100% | 0.0024% | - |
| XAUT | 0.0022%* | - | -0.0025%* | 0.0033%* | 0.0022%* | - | 0.0000% | 0.0024% | 0.0022%* | 0.0050%* | - | - |
| MU | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0005% | 0.0000% | - | - | 0.0006%* |
| SP500 | - | - | - | - | - | - | - | - | 0.0000% | - | - | 0.0004%* |
| XYZ100 | - | - | - | - | - | - | - | - | - | - | - | -0.0011%* |
| CL | -0.0358%* | -0.0382%* | -0.0530% | -0.0373%* | -0.0200% | - | -0.0181% | -0.0350% | -0.0309%* | - | - | -0.0085%* |

Bloque adicional (Binance / OKX / Bybit / Hotcoin, columnas finales del panel): BTC −0,0008% / −0,0025% / −0,0012% / −0,0020%; ETH −0,0020% / −0,0044% / −0,0022% / −0,0004%; SOL 0,0100% / 0,0100% / 0,0100% / 0,0057%.

## A5 · Long/Short Ratio
`https://www.coinglass.com/LongShortRatio` · captura 21:38:11 UTC

**Taker Buy/Sell Volume (4h):** Long 48,96% $2,61B · Short 51,04% $2,72B
**Encuesta del sitio "What Is Your Current BTC Sentiment?":** Very Bullish 37% · Bullish 21% · Neutral 20% · Bearish 14% · Very Bearish 8%

| Venue | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| Binance | 2.27 (Bullish) | 2.58 (Extremely Bullish) | 1.69 (Bullish) | Extremely Bearish |
| OKX | 2.15 (Bullish) | 0.32 (Extremely Bearish) | 0.52 (Extremely Bearish) | Bullish |
| Bybit | 2.05 (Bullish) | 2.05 (Bullish) | 0.98 (Neutral) | Extremely Bearish |

*Las etiquetas Smart Money Sentiment, Whale bias y Extremely Bullish/Bearish son **etiqueta del sitio, contradictoria entre paneles: no citable como dirección**. Lo citable son los ratios numéricos.*

### Exchanges BTC Long/Short Ratio (Taker Buy/Sell, 4h)

| # | Exchange | Long% | Short% | Long | Short |
|---|---|---|---|---|---|
| — | BTC (total) | 48.91% | 51.09% | $2.62B | $2.73B |
| 1 | Binance | 49.67% | 50.33% | $799.24M | $809.74M |
| 2 | OKX | 45.62% | 54.38% | $351.97M | $419.62M |
| 3 | Bybit | 47.07% | 52.93% | $210.60M | $236.81M |
| 4 | KuCoin | 46.16% | 53.84% | $11.50M | $13.42M |
| 5 | Gate | 46.44% | 53.56% | $137.92M | $159.09M |
| 6 | Bitget | 49.87% | 50.13% | $111.74M | $112.33M |
| 7 | BingX | 52.04% | 47.96% | $42.51M | $39.18M |
| 8 | MEXC | 50.88% | 49.12% | $206.59M | $199.41M |
| 9 | Bitunix | 48.64% | 51.36% | $108.14M | $114.19M |
| 10 | Hyperliquid | 48.16% | 51.84% | $222.28M | $239.23M |
| 11 | tradeXYZ | 0% | 0% | $0 | $0 |
| 12 | LBank | 65.81% | 34.19% | $20.15M | $10.47M |
| 13 | Hotcoin | 55.36% | 44.64% | $100.95M | $81.40M |
| 14 | Crypto.com | 50.24% | 49.76% | $14.08M | $13.94M |
| 15 | WhiteBIT | 49.96% | 50.04% | $26.09M | $26.13M |
| 16 | HTX | 46.97% | 53.03% | $13.70M | $15.47M |
| 17 | dYdX | 0% | 0% | $0 | $0 |
| 18 | Deribit | 50.44% | 49.56% | $143.76M | $141.26M |
| 19 | Bitfinex | 59.69% | 40.31% | $11.74M | $7.93M |
| 20 | Kraken | 46.88% | 53.12% | $15.95M | $18.08M |
| 21 | Aster | 43.13% | 56.87% | $19.97M | $26.33M |
| 22 | Lighter | 49.47% | 50.53% | $48.51M | $49.56M |

### Ranking por activo (no es `<table>`: leído con `__txt`) — 20 primeras filas

| # | Activo | Precio | 24h% | L/S (5m) | Long% | Short% | Binance Retail | OKX Retail |
|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $46724 | -1.65% | 1.2712 | 55.97% | 44.03% | 2.27 | 2.15 |
| 2 | ETH | $1443.27 | -1.38% | 0.965 | 49.11% | 50.89% | 1.97 | 2.90 |
| 3 | SOL | $56.71 | -3.82% | 1.2553 | 55.66% | 44.34% | 3.15 | 3.44 |
| 4 | HYPE | $59.455 | -2.18% | 0.7986 | 44.40% | 55.60% | 1.52 | 3.30 |
| 5 | XAU | $3733.5 | +1.15% | 1.2041 | 54.63% | 45.37% | 1.64 | 2.03 |
| 6 | ZEC | $710.16 | -6.70% | 0.8471 | 45.86% | 54.14% | 1.38 | 2.42 |
| 7 | ANT | $121.68 | +5.22% | 1.1993 | 54.53% | 45.47% | 0.21 | - |
| 8 | NVDA | $128.34 | +2.08% | 1.5119 | 60.19% | 39.81% | 5.75 | 6.89 |
| 9 | XRP | $0.7719 | -2.27% | 1.3403 | 57.27% | 42.73% | 2.14 | 2.40 |
| 10 | BNB | $444.1 | +0.03% | 1.0665 | 51.61% | 48.39% | 2.34 | 2.29 |
| 11 | SOXL | $34.15 | +11.38% | 1.4301 | 58.85% | 41.15% | 2.61 | 2.81 |
| 12 | NEAR | $2.55 | -3.63% | 0.3845 | 27.77% | 72.23% | 1.36 | 1.67 |
| 13 | SPCX | $143.95 | +4.18% | 1.6476 | 62.23% | 37.77% | 2.04 | 2.00 |
| 14 | GOOGL | $269.99 | -0.72% | 1.0488 | 51.19% | 48.81% | 5.43 | 7.53 |
| 15 | DOGE | $0.0471 | -1.07% | 0.9497 | 48.71% | 51.29% | 1.82 | 2.87 |
| 16 | XAUT | $3707.22 | +0.91% | 0.3858 | 27.84% | 72.16% | 0.98 | - |
| 17 | MU | $760.89 | +7.45% | 1.002 | 50.05% | 49.95% | 0.99 | 0.84 |
| 18 | CL | $76.32 | -5.72% | 0.8954 | 47.24% | 52.76% | 3.59 | 2.61 |
| 19 | XAG | $43.9 | +0.97% | 0.8822 | 46.87% | 53.13% | 5.13 | 3.66 |
| 20 | SNDK | $86.09 | +0.99% | 1.4384 | 58.99% | 41.01% | 3.21 | 3.01 |

Large Trades (tiempo real, primera fila): BTCUSDT $46.715,3 · $53,77K · 12-11 18:37:55 (hora del sitio, UTC-3) = 21:37:55 UTC. **Verificación de huso horario: confirma UTC-3 en el sitio.**

## A6 · Fear & Greed
`https://www.coinglass.com/pro/i/FearGreedIndex` · captura 21:38:34 UTC

Distribución histórica de regímenes (ALL):

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 441 | 13.73% |
| Fear | 1012 | 31.50% |
| Neutral | 821 | 25.55% |
| Greed | 790 | 24.59% |
| Extreme Greed | 149 | 4.64% |

Total 3.213 días. El valor actual (6, Extreme Fear) viene de A1: el DOM de esta página no lo expone.

## A7 · Coinbase Premium
`https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index` · captura 21:38:56 UTC

- **Current Premium:** −0,09% (+0,06% de cambio)
- **30D Average:** −0,12% (+0,02%)
- **1-Year Average:** −0,07% (−0,07%)
- **1-Year Percentile:** 65,75%
- **Z-Score (1Y):** 0,53 — "Normal"
- **Negative Streak:** 79 días, desde 2026-09-22

**Distribución histórica del premium:** Negative 38,20% (382 días) · Near-Zero 44,30% (443 días) · Positive 17,50% (175 días)

**Historical Premium Extremes (20 filas):**

| Fecha | Premium | BTC Price | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0.27% | $77,782.75 | -23.74% |
| 2025-01-01 | -0.24% | $93,347.6 | +12.20% |
| 2026-10-31 | -0.24% | $77,180.42 | -23.19% |
| 2026-11-21 | -0.23% | $58,815.33 | - |
| 2026-02-05 | -0.23% | $72,998 | -6.70% |
| 2025-01-02 | -0.22% | $94,383.59 | +8.51% |
| 2026-11-22 | -0.22% | $60,086 | - |
| 2026-11-01 | -0.20% | $77,423.98 | -23.10% |
| 2024-10-26 | -0.20% | $66,564.51 | +47.30% |
| 2026-02-06 | -0.19% | $62,788.28 | +7.12% |
| 2026-06-04 | -0.19% | $64,018.86 | -2.34% |
| 2024-06-29 | -0.19% | $60,312.36 | +13.15% |
| 2026-12-04 | -0.19% | $52,753.09 | - |
| 2024-12-30 | -0.19% | $93,563.35 | +8.26% |
| 2024-12-31 | -0.18% | $92,620.7 | +12.02% |
| 2026-11-03 | -0.18% | $76,674.12 | -23.24% |
| 2024-12-29 | -0.18% | $95,125.59 | +7.29% |
| 2025-10-11 | +0.18% | $112,976.01 | -7.34% |
| 2026-05-28 | -0.18% | $74,316.71 | -19.26% |
| 2026-01-31 | -0.18% | $84,110.99 | -21.80% |
