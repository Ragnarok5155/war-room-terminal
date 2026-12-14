---
schema: 3
doc: mercado
fecha: 2026-11-25
captura_utc_inicio: 2026-11-25T21:36:47
captura_utc_fin: 2026-11-25T21:39:12
btc_precio: 60331.1
viewport: 1600x1200
btc_24h_pct: 0.69
btc_funding_pct: 0.0107
btc_dominance_pct: 58.60
fear_greed: 14
avg_rsi: 51.92
altcoin_season_index: 50
vol_futuros_24h: 249870000000
vol_spot_24h: 19760000000
vol_btc_futuros_24h: 82540000000
vol_btc_spot_24h: 7180000000
oi_total: 104054929000
oi_total_24h_pct: 2.06
oi_btc_total: 39850000000
oi_btc_24h_pct: 1.50
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 40830000000
options_oi_24h_pct: null
long_short_global: 49.36
coinbase_premium_pct: -0.11
coinbase_premium_30d_pct: -0.15
coinbase_premium_zscore: -1.13
coinbase_premium_percentil_1y: 15.34
coinbase_racha_negativa_dias: 63
etf_ultimo_dia: 2026-11-24
etf_flujo_ultimo_dia_btc: -3780
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -2860
etf_dias_negativos_ultimos_10: 8
etf_fila_hoy_publicada: false
anomalias:
---


"Options Open Interest marcó +650.76% en 24h (nivel $40.83B): artefacto de panel por superar ±100%. options_oi_24h_pct = null, no citable."

"long_short_global se guarda como la cuota LONG en % (49.36); la cuota short complementaria es 50.64."

"etf_dias_negativos_ultimos_10 = 8 sobre 9 filas PUBLICADAS dentro de las 10 filas visibles (la fila 2026-11-25 está sin publicar)."

# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);

# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_*,

# libro_agregado_, muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h,

# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra

# oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance_1pct y se agregan las

# vistas libro_futagg_, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h,

# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter

# están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass · Bloque A — Mercado · 2026-11-25

Fecha (America/New_York al inicio): 2026-11-25

Hora local del navegador (UTC-3): 18:36 – 18:39

Ventana UTC de captura: 2026-11-25T21:36:47 / 2026-11-25T21:39:12

Método: extracción por JavaScript sobre el DOM, viewport 1600×1200. Sin OCR, sin API interna.

Anomalías: 3 (ver frontmatter). Options OI 24h no citable.

## Para el War Room

BTC cotiza $60.331 (+0,69% 24h). El mercado sigue en zona de pánico: Fear & Greed 14 (Extreme Fear), un régimen que históricamente ocupó solo 13,29% de los días (425 de ~3.197).

ETF spot de BTC: último día publicado 2026-11-24, salida neta de 3.780 BTC. De las 9 filas publicadas dentro de las últimas 10, 8 fueron negativas. El fondo que más drena es IBIT (-2.860 BTC el 24-nov, -8.320 el 23-nov); su columna acumulada sigue positiva (+766,64K BTC) pero el flujo diario es consistentemente de salida. La fila de hoy todavía no se publicó.

Coinbase Premium -0,11%, percentil 1 año 15,34%, Z-score -1,13 ("Relatively Low"), con 63 días consecutivos en negativo desde 2026-09-22. Proxy de demanda institucional estadounidense: débil y persistente, no un episodio puntual.

Dominancia BTC 58,60% (-0,12%) y Altcoin Season Index 50 (NEUTRAL): sin rotación clara hacia altcoins; el riesgo no se está dispersando.

AVG RSI 51,92 (NEUTRAL): el pánico del índice de sentimiento no está acompañado por sobreventa técnica agregada.

Acciones y semis en la tabla de OI (variación 24h): NVDA -3,04%, MU -4,35%, SNDK -4,47%, SKHYNIX -2,63%, SOXL -2,05% (ETF apalancado de semis), GOOGL -2,16%, SPCX +1,05%. El bloque de semiconductores cae en conjunto; cripto sube levemente. No aparecen MSTR, COIN, CRCL, BMNR, IREN ni CRWV entre los 20 mayores por OI hoy.

Metales tokenizados al alza: XAU +0,62% ($3.581,59), XAG +0,73%.

## Síntesis de mercado

Divergencia central del día: precio de BTC levemente al alza con flujo institucional estadounidense negativo (ETF -3.780 BTC, premium en percentil 15). El rebote no está financiado por el canal regulado de EE. UU.

OI total +2,06% ($104,05B) con volumen de futuros +15,58%: hay actividad nueva, no solo cierre de posiciones. En BTC, OI +1,50% ($39,85B).

CME baja -3,93% de OI mientras el OI agregado sube: el dinero institucional listado reduce, el offshore amplía. Coherente con el premium negativo.

Funding BTC positivo pero mínimo (0,0100-0,0107% por 8h en los principales): no hay apalancamiento long caro ni presión short extrema.

Contradicción de etiquetas: los paneles de Binance muestran Retail 2,89 y Whale Account 3,33 "Extremely Bullish" y a la vez "Smart Money Sentiment: Extremely Bearish". Son etiquetas del sitio, contradictorias entre paneles: no citables como dirección. Lo citable son los ratios.

Ningún exchange supera ±30% de cambio de OI 24h: no hay concentración en un solo venue hoy (máximos: Bitunix +18,57%, BingX +15,19%).

Advertencia de dato: Options OI con +650,76% es artefacto de panel. El nivel ($40,83B) se transcribe, el cambio no se usa.

Verificaciones aritméticas: suma de OI por exchange $39,856B vs $39,85B declarado (0,015%); suma de cuotas 99,89% (tolerancia 1 punto). ✔

Verificación cruzada: volumen futuros 24h A1 $249,83B vs A2 $249,87B (0,02%); OI total A1 $104,055B vs A3 $104,078B (0,02%). ✔

## A1 · Panorama global

URL: https://www.coinglass.com/ — captura 2026-11-25T21:36:57Z

Barra superior: 24h Volume $249.834.058.301 (+15,56%) · Open Interest $104.054.929.000 (+2,06%) · 24h Liquidation $638.144.522 (+61,47%) · 24h Long/Short 49,36%/50,64%

Índices: AVG RSI 51,92 NEUTRAL · Altcoin Season Index 50 NEUTRAL · Gold Futures +0,62% $3.578,13 · U.S. Dollar Index -0,10% $103,650 · Bitcoin Dominance -0,12% 58,60% · Bitcoin Exchange Balance +4,77K → 2,59M BTC · Fear & Greed Index 14 Extreme Fear

Derivados (panel): Open Interest +2,06% $104,05B · Futures Volume 24h +15,56% $249,83B · 24h Liquidation +61,47% $638,14M · Options Open Interest +650,76% $40,83B (cambio = artefacto, no citable) · CME BTC Open Interest -3,95% $5,18B

Funding (panel): Binance BTC/USDT (USDⓈ-M) 0,0100% · Binance BTC/USD (Token-M) 0,0100% · Bybit BTC/USDT (Token-M) 0,0092% · OKX BTC/USDT (USDⓈ-M) 0,0100%

Top Gainers (4h): BULLA $0,03518 +30,59% · NESA $0,2385 +27,34% · NES $0,2391 +27,23% · MANTRA $0,003153 +24,83% · KNOTS $0,00096 +18,52% OI Change top (4h): SI $502,50K +82,29%

### Top 20 por Open Interest

| Asset | Price | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|
| BTC | $60331.1 | +0.69% | 0.0107% | $82.53B | +13.14% | $1.21T | $39.84B | +0.64% | +1.47% | $230.74M |
| ETH | $1690.11 | +0.59% | 0.0076% | $40.18B | +13.82% | $206.48B | $22.01B | +0.41% | +1.42% | $106.83M |
| SOL | $70.82 | +1.94% | 0.0052% | $6.64B | +14.50% | $41.83B | $3.86B | +0.49% | -0.88% | $22.45M |
| HYPE | $61.894 | +3.28% | 0.0050% | $2.28B | +11.30% | $15.59B | $2.53B | +0.85% | +6.52% | $6.14M |
| XRP | $0.9438 | +2.48% | 0.0090% | $2.39B | +5.17% | $60.02B | $1.72B | +0.61% | -0.31% | $6.48M |
| ZEC | $765.26 | +4.60% | 0.0097% | $5.59B | +9.12% | $12.96B | $1.54B | +1.30% | +5.47% | $15.70M |
| XAU | $3581.59 | +0.62% | 0.0104% | $10.78B | +107.83% | - | $1.40B | +0.00% | -13.79% | $33.02M |
| SOXL | $31.99 | -2.05% | 0.0068% | $21.14B | +20.74% | $7.03B | $1.12B | +3.08% | +31.09% | $27.84M |
| NVDA | $149.71 | -3.04% | 0.0081% | $4.91B | -11.46% | $3.61T | $1.11B | -1.64% | +3.58% | $9.64M |
| SPCX | $128.01 | +1.05% | -0.0179% | $4.09B | +73.56% | $1.73T | $916.86M | +0.85% | +30.93% | $4.85M |
| BNB | $555.02 | +0.86% | 0.0028% | $652.88M | +0.75% | $72.90B | $847.90M | +0.30% | -1.85% | $1.92M |
| DOGE | $0.05605 | +1.32% | 0.0069% | $1.02B | -1.74% | $8.78B | $732.03M | +0.84% | -1.19% | $4.71M |
| NEAR | $3.021 | +5.41% | 0.0083% | $935.70M | +6.65% | $3.95B | $724.72M | +2.49% | +8.37% | $2.29M |
| MU | $601.74 | -4.35% | 0.0014% | $2.86B | +12.16% | $680.27B | $627.55M | -3.35% | +23.96% | $4.84M |
| SKHYNIX | $791.07 | -2.63% | 0.1037% | $3.44B | -10.62% | - | $624.91M | +1.79% | +2.50% | $3.51M |
| XAUT | $3570.82 | +0.73% | -0.0015% | $399.08M | +82.94% | $2.68B | $533.68M | +1.35% | -5.15% | $1.09M |
| ANT | $82.99 | +1.52% | -0.0002% | $2.08B | +7.12% | $394.17B | $533.43M | -0.52% | -6.17% | $2.30M |
| XAG | $41.21 | +0.73% | 0.0184% | $5.12B | +165.41% | - | $511.65M | +0.70% | +8.85% | $11.91M |
| GOOGL | $273.82 | -2.16% | 0.0059% | $589.86M | +26.59% | $3.33T | $494.09M | +0.80% | +0.40% | $787.23K |
| SNDK | $74.18 | -4.47% | 0.0017% | $4.55B | +19.66% | $83.79B | $479.61M | +0.94% | -1.39% | $12.81M |

### ETF Net Inflow (BTC) — 10 filas completas

| Time(UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-25 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-11-24 | 0 | -2.86K | -718.48 | -258.00 | -168.19 | 0 | 0 | 0 | +112.67 | 0 | +65.32 | +50.62 | -3.78K |
| 2026-11-23 | 0 | -8.32K | +217.19 | 0 | -205.76 | 0 | 0 | 0 | 0 | 0 | -997.76 | 0 | -9.30K |
| 2026-11-20 | -529.38 | -8.79K | -1.17K | 0 | -112.98 | 0 | 0 | 0 | -27.44 | 0 | -208.20 | +37.12 | -10.80K |
| 2026-11-19 | -220.51 | -8.58K | -728.14 | -496.53 | 0 | 0 | 0 | 0 | 0 | +4.76 | 0 | +786.84 | -9.24K |
| 2026-11-18 | -312.69 | -2.29K | -1.07K | -297.28 | -563.76 | 0 | -27.73 | 0 | 0 | 0 | -161.74 | 0 | -4.72K |
| 2026-11-17 | -272.91 | -3.23K | 0 | -201.99 | 0 | 0 | 0 | -55.51 | 0 | 0 | +16.96 | +44.71 | -3.70K |
| 2026-11-16 | -529.78 | +1.17K | -173.02 | -65.84 | 0 | -99.53 | 0 | 0 | -58.18 | 0 | -101.06 | -22.97 | +120.96 |
| 2026-11-13 | 0 | -2.01K | -586.64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -2.60K |
| 2026-11-12 | 0 | -2.75K | -440.66 | -250.07 | -356.85 | 0 | -82.45 | 0 | 0 | 0 | 0 | +44.61 | -3.84K |
| 2026-11-11 / 2024-01-11 (acum.) | -455.11K | +804.31K | +185.11K | +34.31K | +40.79K | +5.10K | +13.30K | +9.60K | +5.57K | +2.16K | +36.13K | +11.64K | +692.91K |
| Total | -456.97K | +766.64K | +180.44K | +32.74K | +39.38K | +5.00K | +13.19K | +9.54K | +5.60K | +2.16K | +34.75K | +12.58K | +645.06K |

Regla ETF aplicada: la fila 2026-11-25 tiene todos los fondos en -/0 → fila sin publicar (etf_fila_hoy_publicada: false), no flujo cero. Último día con al menos un fondo distinto de 0: 2026-11-24.

## A2 · Volumen

URL: https://www.coinglass.com/volume — captura 2026-11-25T21:37:25Z

Overview 24h: Futures Volume $249,87B (+15,58%) · Spot Volume $19,76B (+9,35%) · BTC Futures Volume $82,54B (+13,15%), 33,03% del volumen de futuros · BTC Spot Volume $7,18B (+11,74%), 36,32% del volumen spot

(El cambio 24h del Spot Volume está dentro de ±100%: citable esta vez.)

Ranking de futuros 24h: BTC 82,54B (33,03%) · ETH 40,18B (16,08%) · SOXL 21,15B (8,46%) · XAU 10,78B (4,32%) · SOL 6,65B (2,66%) · ZEC 5,59B (2,24%) · XAG 5,12B (2,05%) · NVDA 4,91B (1,97%) · SOXS 4,80B (1,92%) · SNDK 4,55B (1,82%)

Volume Gainers 30d (top 5): ANT +161.109,99% · XLF +22.627,14% · EIDO +6.627,04% · IDOL +3.937,15% · EVAA +2.748,31%

## A3 · Open Interest BTC

URL: https://www.coinglass.com/open-interest/BTC — captura 2026-11-25T21:37:45Z

| Rank | Exchange | OI(BTC) | OI | Cuota | 1h | 4h | 24h | OI/24h Vol |
|---|---|---|---|---|---|---|---|---|
| - | All | 660.44K BTC | $39.85B | 100% | +0.70% | +1.34% | +1.50% | 0.4828 |
| 1 | CME | 85.82K | $5.18B | 12.99% | +0.59% | +1.29% | -3.93% | 0.6642 |
| 2 | Binance | 140.50K | $8.47B | 21.26% | +0.28% | -0.21% | +1.44% | 0.3922 |
| 3 | OKX | 44.31K | $2.67B | 6.7% | +0.46% | +0.84% | +3.00% | 0.2595 |
| 4 | Bybit | 80.65K | $4.87B | 12.2% | +0.91% | +1.55% | +2.03% | 0.6546 |
| 5 | KuCoin | 12.74K | $768.49M | 1.92% | +3.17% | +4.81% | -1.92% | 0.8107 |
| 6 | Gate | 61.64K | $3.72B | 9.33% | +0.69% | +1.17% | +7.54% | 0.6356 |
| 7 | Bitget | 22.86K | $1.38B | 3.46% | +0.39% | +0.72% | +1.66% | 0.3595 |
| 8 | BingX | 12.58K | $758.93M | 1.9% | +2.05% | +4.08% | +15.19% | 0.4455 |
| 9 | MEXC | 55.05K | $3.32B | 8.33% | +0.81% | +5.96% | -1.13% | 0.7721 |
| 10 | Bitunix | 10.22K | $616.06M | 1.54% | -0.67% | -0.06% | +18.57% | 0.157 |
| 11 | Hyperliquid | 36.66K | $2.21B | 5.55% | +1.43% | +3.40% | +4.08% | 0.5262 |
| 12 | LBank | 2.51K | $151.38M | 0.37% | -0.08% | +6.63% | +4.85% | 0.3734 |
| 13 | Hotcoin | 8.71K | $525.16M | 1.31% | +2.85% | -7.59% | -7.67% | 0.1628 |
| 14 | Crypto.com | 11.21K | $677.78M | 1.7% | +0.30% | +0.57% | -0.76% | 1.4089 |
| 15 | WhiteBIT | 19.33K | $1.17B | 2.92% | +0.38% | -1.98% | -0.49% | 0.7054 |
| 16 | HTX | 8.04K | $484.94M | 1.21% | +0.55% | +0.39% | -4.70% | 1.8613 |
| 17 | dYdX | 208.23 | $12.55M | 0.03% | +0.61% | -24.25% | -1.40% | 0.6434 |
| 18 | Deribit | 26.21K | $1.59B | 3.98% | +0.80% | +2.73% | +5.78% | 0.7144 |
| 19 | Bitfinex | 9.20K | $556.24M | 1.39% | +0.57% | +1.39% | +0.55% | 6.15 |
| 20 | Kraken | 2.08K | $125.57M | 0.31% | -0.14% | +2.59% | -1.17% | 0.2028 |
| 21 | Aster | 6.11K | $368.32M | 0.92% | +0.39% | +0.78% | +2.14% | 0.582 |
| 22 | Lighter | 3.81K | $230.18M | 0.57% | +0.53% | +2.14% | -12.44% | 0.2227 |

Verificación: suma USD = $39,856B vs $39,85B (0,015% ✔). Suma de cuotas = 99,89% (✔, tolerancia 1 punto). Ningún venue supera ±30% en 24h.

## A4 · Funding Rate

URL: https://www.coinglass.com/FundingRate — captura 2026-11-25T21:38:10Z

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC (Predicted) | 0.0100% | 0.0100% | 0.0092% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0099% | 0.0100% | 0.0100% | - |
| ETH | 0.0063% | 0.0084% | 0.0100% | 0.0100% | 0.0063% | 0.0100% | 0.0063% | 0.0062% | 0.0078% | 0.0100% | 0.0063% | - |
| SOL | 0.0017% | 0.0005% | 0.0100% | 0.0046% | 0.0016% | 0.0100% | 0.0049% | 0.0008% | 0.0082% | 0.0100% | 0.0017% | - |
| HYPE | 0.0050%* | -0.0004% | -0.0058% | 0.0050%* | 0.0050%* | 0.0050%* | -0.0050%* | 0.0050% | 0.0050%* | 0.0050%* | 0.0050%* | - |
| XRP | 0.0100% | 0.0071% | 0.0100% | 0.0085% | 0.0100% | 0.0100% | 0.0100% | 0.0150% | 0.0100% | 0.0099% | 0.0100% | - |
| ZEC | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0052% | 0.0100% | 0.0100% | 0.0100% | - |
| XAU | 0.0113%* | 0.0106% | 0.0098%* | - | 0.0113%* | - | 0.0017%* | 0.0118% | 0.0094%* | - | - | - |
| SOXL | 0.0082% | 0.0094% | 0.0105% | 0.0437% | 0.0084% | - | 0.0000% | 0.0108% | 0.0117% | - | 0.0082% | 0.0014%* |
| NVDA | 0.0166% | 0.0198% | 0.0036% | 0.0335% | - | - | 0.0006% | 0.0174% | 0.0256% | - | 0.0166% | 0.0006%* |
| SPCX | -0.0338% | 0.0000% | 0.0000% | 0.0000% | -0.0336% | - | 0.0000% | -0.0324% | 0.0000% | - | - | 0.0006%* |
| BNB | 0.0000% | 0.0097% | 0.0013% | 0.0075% | 0.0000% | 0.0099% | 0.0099% | -0.0005% | 0.0030% | -0.0032% | 0.0000% | - |
| DOGE | 0.0066% | 0.0033% | 0.0073% | 0.0100% | 0.0065% | 0.0079% | 0.0098% | 0.0022% | 0.0067% | 0.0029% | 0.0066% | - |
| NEAR | 0.0100% | 0.0032% | 0.0037% | 0.0100% | 0.0100% | 0.0100% | 0.0090% | 0.0041% | 0.0100% | 0.0100% | - | - |
| MU | 0.0000% | 0.0000% | 0.0000% | 0.0149% | 0.0000% | - | 0.0000% | 0.0036% | 0.0000% | - | - | 0.0007%* |
| SKHYNIX | 0.1149%* | 0.1097% | 0.0488% | -0.0580%* | 0.1170%* | - | 0.1251%* | 0.0366% | 0.0860%* | - | 0.1149%* | - |
| ANT | 0.0000% | - | 0.0000% | 0.0000% | - | - | 0.0000% | - | 0.0000% | - | - | -0.0004%* |
| XAUT | 0.0048%* | - | -0.0040%* | 0.0050%* | -0.0044%* | - | 0.0000% | 0.0050% | -0.0024%* | 0.0050%* | - | - |
| XAG | 0.0222%* | 0.0279% | 0.0260%* | 0.0121%* | - | - | 0.0137%* | 0.0220% | 0.0178%* | - | - | - |
| GOOGL | 0.0075% | 0.0055% | 0.0000% | 0.0393% | 0.0075% | - | 0.0116% | 0.0072% | 0.0067% | - | 0.0075% | 0.0015%* |
| SNDK | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0004% | 0.0065% | - | - | 0.0006%* |

Columnas Token-M adicionales (Binance / OKX / Bybit / Hotcoin) para BTC: 0,0100% / 0,0100% / 0,0100% / 0,0094%.

## A5 · Long/Short Ratio

URL: https://www.coinglass.com/LongShortRatio — captura 2026-11-25T21:38:29Z

Cabecera (4H): Long Volume $5,77B (49,76%) · Short Volume $5,83B (50,24%) Encuesta del sitio (BTC sentiment): Very Bullish 35% · Bullish 18% · Neutral 14% · Bearish 18% · Very Bearish 14%

| Venue | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| Binance BTC | 2.89 (Extremely Bullish) | 3.33 (Extremely Bullish) | 1.84 (Bullish) | Extremely Bearish |
| OKX BTC | 2.81 (Extremely Bullish) | 0.83 (Bearish) | 1.18 (Neutral) | Bullish |
| Bybit BTC | 2.67 (Extremely Bullish) | 2.65 (Extremely Bullish) | 0.98 (Neutral) | Extremely Bearish |

Las etiquetas Smart Money Sentiment, Whale bias, Extremely Bullish/Bearish son etiquetas del sitio, contradictorias entre paneles: no citables como dirección. Lo citable son los ratios numéricos.

### Ranking por activo (20 primeras filas)

| # | Asset | Price | 24h% | L/S (5m) | Long% | Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $60326.1 | +0.76% | 1.4184 | 58.65% | 41.35% | Extremely Bearish | 2.89 | Bullish | 2.81 | Extremely Bearish |
| 2 | ETH | $1690.91 | +0.67% | 1.1772 | 54.07% | 45.93% | Extremely Bearish | 2.25 | Extremely Bearish | 3.14 | Extremely Bearish |
| 3 | SOL | $70.87 | +2.07% | 1.8193 | 64.53% | 35.47% | Extremely Bearish | 3.76 | Extremely Bearish | 2.90 | Extremely Bearish |
| 4 | HYPE | $61.975 | +3.60% | 0.7467 | 42.75% | 57.25% | Bullish | 1.39 | Neutral | 1.40 | Extremely Bearish |
| 5 | XRP | $0.9441 | +2.35% | 0.9857 | 49.64% | 50.36% | Extremely Bearish | 2.95 | Extremely Bullish | 2.38 | Extremely Bearish |
| 6 | ZEC | $765.63 | +4.73% | 1.5 | 60.00% | 40.00% | Extremely Bullish | 1.06 | Bullish | 1.18 | - |
| 7 | XAU | $3583.52 | +0.67% | 1.0064 | 50.16% | 49.84% | Extremely Bearish | 2.03 | Extremely Bearish | 4.58 | - |
| 8 | SOXL | $32 | -1.60% | 1.3935 | 58.22% | 41.78% | Extremely Bullish | 4.85 | Extremely Bearish | 4.84 | - |
| 9 | NVDA | $149.74 | -2.81% | 1.0251 | 50.62% | 49.38% | Extremely Bearish | 5.59 | Extremely Bearish | 3.83 | - |
| 10 | SPCX | $127.93 | +0.95% | 0.8713 | 46.56% | 53.44% | Extremely Bearish | 4.07 | Bullish | 4.55 | - |
| 11 | BNB | $555.23 | +0.97% | 2.0303 | 67.00% | 33.00% | Extremely Bearish | 2.53 | Neutral | 1.54 | - |
| 12 | DOGE | $0.05608 | +1.43% | 0.9051 | 47.51% | 52.49% | Extremely Bearish | 2.40 | Extremely Bearish | 3.66 | Extremely Bearish |
| 13 | NEAR | $3.028 | +5.87% | 1.5208 | 60.33% | 39.67% | Bearish | 1.31 | Bullish | 1.50 | - |
| 14 | MU | $601.49 | -4.25% | 2.864 | 74.12% | 25.88% | Extremely Bearish | 3.85 | Bearish | 3.31 | - |
| 15 | SKHYNIX | $791.77 | -2.41% | 1.0938 | 52.24% | 47.76% | Extremely Bearish | 3.22 | Extremely Bearish | 4.24 | - |
| 16 | ANT | $82.99 | +1.60% | 0.6396 | 39.01% | 60.99% | Extremely Bearish | 1.85 | - | - | - |
| 17 | XAUT | $3572.79 | +0.80% | 0.5161 | 34.04% | 65.96% | Extremely Bullish | 0.97 | - | - | - |
| 18 | XAG | $41.25 | +0.83% | 1.2351 | 55.26% | 44.74% | Extremely Bearish | 6.50 | Extremely Bearish | 5.13 | - |
| 19 | GOOGL | $273.75 | -2.15% | 0.9183 | 47.87% | 52.13% | Extremely Bearish | 5.39 | Extremely Bearish | 6.69 | - |
| 20 | SNDK | $74.22 | -4.13% | 1.6434 | 62.17% | 37.83% | Extremely Bearish | 5.65 | Extremely Bearish | 5.02 | - |

## A6 · Fear & Greed — distribución histórica de regímenes

URL: https://www.coinglass.com/pro/i/FearGreedIndex — captura 2026-11-25T21:38:54Z

| Régimen | Días | % histórico |
|---|---|---|
| Extreme Fear | 425 | 13.29% |
| Fear | 1012 | 31.65% |
| Neutral | 821 | 25.68% |
| Greed | 790 | 24.71% |
| Extreme Greed | 149 | 4.66% |

Total ≈ 3.197 días. Valor actual del índice: 14 (Extreme Fear), tomado de A1 — el DOM de esta página no expone el valor corriente.

## A7 · Coinbase Premium

URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index — captura 2026-11-25T21:39:12Z

Current Premium: -0,11% (+0,04% vs lectura previa) · 30D Average: -0,15% · 1-Year Average: -0,06% · 1-Year Percentile: 15,34% · Z-Score (1Y): -1,13 ("Relatively Low") · Negative Streak: 63 días, desde 2026-09-22

Distribución histórica del premium: Negativo 36,70% (367 días) · Casi-cero 44,50% (445 días) · Positivo 18,80% (188 días)

Historical Premium Extremes (top 20):

| Fecha | Premium | BTC Price | 30D Return |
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

Nota: cuatro de los extremos negativos del registro histórico son de noviembre de 2026 (21, 22, 01, 03) y dos de octubre de 2026 (30, 31). El canal estadounidense está en su fase más débil del registro disponible.
