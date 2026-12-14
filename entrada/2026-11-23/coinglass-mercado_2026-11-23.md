---
schema: 3
doc: mercado
fecha: 2026-11-23
captura_utc_inicio: 2026-11-23T21:36:07
captura_utc_fin: 2026-11-23T21:38:33
btc_precio: 61419
viewport: 1600x1200
btc_24h_pct: 0.74
btc_funding_pct: 0.0077
btc_dominance_pct: 58.80
fear_greed: 10
avg_rsi: 51.82
altcoin_season_index: 50
vol_futuros_24h: 268283610622
vol_spot_24h: 23040000000
vol_btc_futuros_24h: 91010000000
vol_btc_spot_24h: 8110000000
oi_total: 103917931528
oi_total_24h_pct: -1.00
oi_btc_total: 39280000000
oi_btc_24h_pct: -0.97
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 39560000000
options_oi_24h_pct: null
long_short_global: 1.0125
coinbase_premium_pct: -0.12
coinbase_premium_30d_pct: -0.15
coinbase_premium_zscore: -2.49
coinbase_premium_percentil_1y: 1.37
coinbase_racha_negativa_dias: 61
etf_ultimo_dia: 2026-11-20
etf_flujo_ultimo_dia_btc: -10800
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -8790
etf_dias_negativos_ultimos_10: 8
etf_fila_hoy_publicada: false
anomalias:
---


"A1 Options Open Interest: cambio 24h +659.81% (>±100%) = artefacto de panel. options_oi_24h_pct en null; el nivel 39.56B se transcribe pero el porcentaje no se cita."

"A1 tabla ETF: fila 2026-11-23 con todos los fondos en 0/guion = fila sin publicar, no flujo cero. Ultimo dia publicado 2026-11-20 (11-21 y 11-22 fueron sabado y domingo)."

"A1/A5 etiquetas Smart Money Sentiment y Whale bias contradictorias entre paneles (mismo activo marcado Extremely Bearish en un panel y Extremely Bullish en otro): no citables como direccion."

"A1 top-20 por OI no incluye MSTR, COIN, CRCL, BMNR, IREN ni CRWV: no se leen hoy (la tabla solo expone los 20 primeros por OI)."

# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_, libro_agregado_, muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance1pct y se agregan las vistas libro_futagg, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass · Mercado · 2026-11-23

Fecha: lunes 23 de noviembre de 2026

Hora local de captura (UTC-3): 18:36 – 18:38

Ventana UTC: 2026-11-23T21:36 – 2026-11-23T21:38

Método: extracción por JavaScript sobre el DOM, viewport 1600×1200, sesión de CoinGlass iniciada. Sin OCR, sin captura de pantalla, sin llamadas a la API interna.

Anomalías: 4 (Options OI 24h artefacto de panel; fila ETF de hoy sin publicar; etiquetas Smart Money / Whale bias contradictorias; acciones cripto fuera del top-20 por OI).

## Para el War Room

BTC $61.419, +0,74% en 24 h. Precio comprimido en un rango estrecho: el libro agregado está prácticamente equilibrado y la volatilidad realizada del día es baja frente a la purga de la semana pasada.

ETF spot de Bitcoin: el último día publicado es el viernes 20-nov, con −10.800 BTC de salida neta. 8 de los últimos 10 días de datos fueron negativos (el único positivo fue el 16-nov, +121 BTC). IBIT es el que más drena: −8.790 BTC en ese solo día, cuatro quintos de la salida total. La fila de hoy todavía no se publicó.

Coinbase Premium −0,12%, percentil 1,37% de un año y Z-score −2,49: 61 días consecutivos en negativo desde el 22-sep. Como proxy de demanda institucional estadounidense, es el dato más crudo del archivo: el comprador de EE. UU. no está pagando sobreprecio desde hace dos meses.

Dominancia de BTC 58,80% (−0,05%) y Altcoin Season Index 50 (neutral): ni rotación hacia altcoins ni huida hacia BTC; el capital no está eligiendo lado dentro de cripto.

Fear & Greed 10 (Extreme Fear). Históricamente el régimen de miedo extremo ocupó 423 días (13,24% de la serie): es un estado poco frecuente, no la norma.

Acciones cripto y semis en la tabla de OI (variación 24 h): NVDA +23,58%, SOXL +28,09%, SKHYNIX +12,01%, MU +14,63%, GOOGL +2,77%. MSTR, COIN, CRCL, BMNR, IREN y CRWV no entran en el top-20 por OI y no se leen hoy.

Volumen de futuros cripto 24 h $268,29 B (+119,09%) y spot $23,04 B (+30,85%): la actividad se multiplicó respecto del fin de semana, con los perpetuos sobre acciones y semis aportando una parte visible del salto.

## Síntesis de mercado

El cuadro es coherente en lo esencial: salida sostenida de ETF + premium de Coinbase en percentil 1,37% + Fear & Greed 10 apuntan todos a demanda estadounidense ausente, no a pánico puntual. Son tres medidas independientes diciendo lo mismo.

Pero el precio no acompaña a la baja: BTC +0,74% con dominancia plana. La oferta que salió por el canal ETF está siendo absorbida en otro lado; esta foto no dice dónde.

OI total −1,00% en 24 h con funding de BTC apenas positivo (+0,0077%) y ETH negativo (−0,0065%): des-apalancamiento ordenado, sin estrés de carry. Ningún venue muestra cambio de OI 24 h superior a ±30%, así que no hay concentración en un solo exchange hoy.

La contradicción del día está en las etiquetas, no en los números: el mismo BTC aparece como "Extremely Bearish" en el panel de Binance Whale bias y "Extremely Bullish" en OKX. Los ratios numéricos (retail 2,67; whale account 3,06; whale position 1,59) son lo citable; las etiquetas, no.

Advertencia de dato: el +659,81% de Options Open Interest es artefacto de panel (igual que el +697% del 20-nov) y queda excluido como evidencia. El nivel de $39,56 B se archiva; el cambio, no.

Verificaciones cruzadas: liquidaciones 24 h A1 $769.890.697 vs C1 $769,85 M (0,01%); volumen de futuros A1 $268.283.610.622 vs A2 $268,29 B (0,00%); OI total A1 $103.917.931.528 vs A3 $103.897.943.237 (0,02%). Las tres por debajo del 5%: sin anomalía.

La suma de OI por exchange ($39,27 B) cierra contra el total declarado ($39,28 B) con 0,03% de diferencia, y las cuotas porcentuales suman 99,91%. Tabla completa, ningún venue faltante.

## A1 · Panorama global

URL: https://www.coinglass.com/

Captura: 2026-11-23T21:36:07 UTC

Barra superior: 24h Volume $268.283.610.622 (+119,08%) · Open Interest $103.917.931.528 (−1,00%) · 24h Liquidation $769.890.697 (+211,87%) · 24h Long/Short 50,31%/49,69%.

Índices: Open Interest 103,89 B (−1,03%) · Liquidation 769,90 M (+211,89%) · AVG RSI 51,82 (NEUTRAL) · Altcoin Season Index 50 (NEUTRAL) · Gold Futures +2,73% $3.634,76 · U.S. Dollar Index +0,50% $104,260 · Bitcoin Dominance −0,05% 58,80% · Bitcoin Exchange Balance +2,67 K → 2,59 M · Fear & Greed Index 10 (Extreme Fear).

Options Open Interest: $39,56 B, cambio 24 h +659,81% → artefacto de panel, no citable. CME BTC Open Interest $5,67 B (+0,62%).

Funding (panel de cabecera): Binance BTC/USDT (USDⓈ-M) 0,0071% · Binance BTC/USD (Token-M) 0,0092% · Bybit BTC/USDT (Token-M) 0,0038% · OKX BTC/USDT (USDⓈ-M) 0,0065%.

Top Gainers (4 h): 1 ARIA $0,30929 +19,16% · 2 APR $0,03344 +7,28% · 3 FLNC $4,161 +7,11% · 4 NVD $3,88 +6,89% · 5 ONE $0,0010692 +6,51%.

OI Change % (4 h): 1 KIMCHI $231,47 K +125,81% · 2 GT $1,79 M +78,40% · 3 BABY $6,46 M +23,39% · 4 ARIA $97,66 M +21,20% · 5 SPYX $905,40 K +15,94%.

RSI 4 h (top 5): NEM $100,73 → 99,48 · DGAI $1,084 → 87,3 · LISTA $0,09023 → 83,39 · INX $0,004169 → 81,51 · UNITREE $108,54 → 81,39.

Long/Short (panel): Binance BTC/USDT Top Trader Long/Short (Positions) −6,96% → 1,59 · Binance BTC/USDT Top Trader Long/Short (Accounts) +25,90% → 3,06 · OKX BTC Longs/Shorts (Accounts) +20,91% → 2,66 · Binance BTC/USDT Longs/Shorts (Accounts) +25,68% → 2,67.

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $61419 | +0.74% | 0.0077% | $91.01B | +57.35% | $1.23T | $39.28B | +0.46% | -0.95% | $322.76M |
| 2 | ETH | $1724.55 | +0.06% | -0.0065% | $44.55B | +74.25% | $210.63B | $22.12B | +0.07% | -1.66% | $166.82M |
| 3 | SOL | $72.68 | +3.33% | -0.0021% | $7.59B | +111.52% | $42.92B | $3.87B | -0.12% | -1.73% | $30.59M |
| 4 | HYPE | $64.611 | +3.10% | 0.0052% | $2.49B | +114.50% | $16.22B | $2.54B | +1.29% | +0.43% | $6.88M |
| 5 | XRP | $0.943 | +1.78% | -0.0060% | $3.21B | +91.41% | $59.65B | $1.78B | +0.41% | -0.71% | $12.64M |
| 6 | XAU | $3640.47 | +2.38% | 0.0061% | $5.67B | +447.47% | - | $1.64B | -0.11% | -7.11% | $7.74M |
| 7 | ZEC | $794.44 | +0.35% | 0.0064% | $5.80B | +69.73% | $13.47B | $1.47B | -0.63% | -4.63% | $16.03M |
| 8 | NVDA | $165.44 | +23.58% | 0.0003% | $11.84B | +1905.94% | $3.99T | $1.21B | -1.81% | -6.39% | $18.74M |
| 9 | SOXL | $43.25 | +28.09% | 0.0001% | $16.24B | +1073.88% | $7.03B | $983.92M | -3.10% | +0.03% | $16.21M |
| 10 | BNB | $559.62 | +0.33% | 0.0010% | $821.55M | +75.69% | $73.40B | $870.96M | +0.13% | +1.82% | $1.94M |
| 11 | SPCX | $133.9 | +2.03% | 0.0006% | $2.87B | +2436.71% | $1.81T | $805.28M | +0.07% | +8.21% | $1.65M |
| 12 | DOGE | $0.05682 | +2.73% | -0.0036% | $1.19B | +99.27% | $8.89B | $757.60M | +0.66% | +2.69% | $2.90M |
| 13 | NEAR | $3 | +0.10% | -0.0019% | $1.04B | +56.40% | $3.93B | $687.91M | -0.11% | -2.29% | $2.95M |
| 14 | ANT | $87.73 | -2.73% | -0.0018% | $2.18B | +1326.04% | $383.98B | $613.88M | +2.04% | +4.04% | $2.09M |
| 15 | XAUT | $3623.39 | +2.29% | 0.0013% | $321.66M | +405.38% | $2.72B | $584.95M | -0.85% | +1.79% | $222.70K |
| 16 | SKHYNIX | $884.75 | +12.01% | 0.0031% | $3.59B | +1119.24% | - | $580.01M | +3.94% | +10.78% | $1.32M |
| 17 | MU | $710.8 | +14.63% | 0.0013% | $3.65B | +1282.42% | $800.71B | $535.54M | -2.61% | -6.86% | $1.79M |
| 18 | GOOGL | $283.39 | +2.77% | 0.0010% | $781.96M | +786.54% | $3.44T | $522.77M | -0.76% | +4.84% | $195.94K |
| 19 | XAG | $43.17 | +3.80% | 0.0012% | $2.58B | +926.93% | - | $488.16M | -0.45% | -7.77% | $3.88M |
| 20 | CL | $80.42 | -4.27% | 0.0003% | $1.23B | +835.37% | - | $482.20M | +0.77% | -9.10% | $738.97K |

### ETF Net Inflow (BTC) — 10 filas completas

La fila de hoy (2026-11-23) aparece con todos los fondos en 0/guion: es fila sin publicar, no flujo cero. Se transcribe íntegra porque CoinGlass revisa filas hacia atrás y las herramientas comparan archivos entre días.

| Time(UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-23 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-11-20 | -529.38 | -8.79K | -1.17K | 0 | -112.98 | 0 | 0 | 0 | -27.44 | 0 | -208.20 | +37.12 | -10.80K |
| 2026-11-19 | -220.51 | -8.58K | -728.14 | -496.53 | 0 | 0 | 0 | 0 | 0 | +4.76 | 0 | +786.84 | -9.24K |
| 2026-11-18 | -312.69 | -2.29K | -1.07K | -297.28 | -563.76 | 0 | -27.73 | 0 | 0 | 0 | -161.74 | 0 | -4.72K |
| 2026-11-17 | -272.91 | -3.23K | 0 | -201.99 | 0 | 0 | 0 | -55.51 | 0 | 0 | +16.96 | +44.71 | -3.70K |
| 2026-11-16 | -529.78 | +1.17K | -173.02 | -65.84 | 0 | -99.53 | 0 | 0 | -58.18 | 0 | -101.06 | -22.97 | +120.96 |
| 2026-11-13 | 0 | -2.01K | -586.64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -2.60K |
| 2026-11-12 | 0 | - | - | -250.07 | -356.85 | 0 | -82.45 | 0 | 0 | 0 | 0 | +44.61 | -644.76 |
| 2026-11-11 | -530.08 | -3.66K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +122.01 | -4.06K |
| 2026-11-10 | 0 | -1.04K | -488.54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | +265.51 | -1.26K |
| 2026-11-09 / 2024-01-11 (acum.) | -454.57K | +809.01K | +185.60K | +34.31K | +40.79K | +5.10K | +13.30K | +9.60K | +5.57K | +2.16K | +36.13K | +11.25K | +698.24K |
| Total | -456.97K | +780.58K | +181.38K | +32.99K | +39.75K | +5.00K | +13.19K | +9.54K | +5.49K | +2.16K | +35.68K | +12.53K | +661.33K |

## A2 · Volumen

URL: https://www.coinglass.com/volume

Captura: 2026-11-23T21:36:45 UTC

Overview 24 h: Futures Volume $268,29 B (+119,09%) · Spot Volume $23,04 B (+30,85%) · BTC Futures Volume $91,01 B (+57,36%, 33,92% del volumen de futuros) · BTC Spot Volume $8,11 B (+55,17%, 35,21% del volumen spot).

El cambio 24 h del Spot Volume (+30,85%) está dentro de ±100%, así que hoy sí es citable (a diferencia del 23-nov anterior, que marcó −296% y −391%).

Ranking de futuros 24 h:

| Símbolo | Volumen | Cuota |
|---|---|---|
| BTC | 91.01B | 33.92% |
| ETH | 44.55B | 16.60% |
| SOXL | 16.24B | 6.05% |
| NVDA | 11.84B | 4.41% |
| SOL | 7.59B | 2.83% |
| ZEC | 5.80B | 2.16% |
| XAU | 5.67B | 2.11% |
| SOXS | 5.33B | 1.99% |
| SNDK | 4.90B | 1.83% |
| MU | 3.65B | 1.36% |

Crypto Volume Gainers (30d): 1 XLF $55,557 +0,19% vol24h $11,22 M (−19,28%) vol30d +20963,17% · 2 VRAX $0,002141 +25,57% $245,41 K (−0,91%) +14872,31% · 3 HLT $362,35 +1,40% $542,55 K (+306,23%) +11464,94% · 4 STM $43,57 +8,76% $475,60 K (+188,80%) +4324,76% · 5 IDOL $0,016517 +11,22% $99,82 M (−82,06%) +3899,58% · 6 EVAA $2,9623 +25,11% $610,05 M (−57,62%) +2424,56% · 7 ABBV $289,07 +1,06% $583,45 K (+225,39%) +2177,43% · 8 HOT $0,0003302 −0,21% $10,42 M (−8,40%) +2175,35% · 9 PG $170,41 −0,35% $2,17 M (+95,04%) +2159,07% · 10 PREDICT $1,1088 −1,41% $2,02 M (+34,46%) +1827,41%.

## A3 · Open Interest BTC

URL: https://www.coinglass.com/open-interest/BTC

Captura: 2026-11-23T21:37:06 UTC

| # | Exchange | OI (BTC) | OI | Cuota | 1h | 4h | 24h | OI/Vol24h |
|---|---|---|---|---|---|---|---|---|
| — | All | 639.53K BTC | $39.28B | 100% | +0.46% | -0.21% | -0.97% | 0.4315 |
| 1 | CME | 92.44K BTC | $5.68B | 14.45% | +0.39% | -0.47% | +0.67% | 0.8114 |
| 2 | Binance | 135.47K BTC | $8.31B | 21.17% | +0.39% | -0.37% | +0.77% | 0.3192 |
| 3 | OKX | 41.69K BTC | $2.56B | 6.51% | +0.14% | -1.71% | -4.61% | 0.2106 |
| 4 | Bybit | 78.39K BTC | $4.81B | 12.25% | +0.31% | +0.46% | -0.33% | 0.5894 |
| 5 | KuCoin | 12.55K BTC | $770.44M | 1.96% | +0.34% | +3.68% | +6.27% | 0.8955 |
| 6 | Gate | 52.68K BTC | $3.23B | 8.23% | +0.15% | -0.79% | -0.93% | 0.4666 |
| 7 | Bitget | 22.61K BTC | $1.39B | 3.53% | +0.44% | -0.27% | +2.23% | 0.2933 |
| 8 | BingX | 10.70K BTC | $656.64M | 1.67% | +0.03% | -2.42% | -10.89% | 0.3158 |
| 9 | MEXC | 53.12K BTC | $3.26B | 8.3% | +1.41% | +0.73% | -4.57% | 0.96 |
| 10 | Bitunix | 6.41K BTC | $393.87M | 1% | +4.12% | +5.84% | -1.05% | 0.1347 |
| 11 | Hyperliquid | 37.19K BTC | $2.28B | 5.81% | +0.64% | -1.94% | -2.00% | 0.4465 |
| 12 | LBank | 2.29K BTC | $140.69M | 0.35% | -1.01% | -2.30% | +1.23% | 0.345 |
| 13 | Hotcoin | 8.71K BTC | $534.84M | 1.36% | -4.56% | +4.55% | -4.51% | 0.1507 |
| 14 | Crypto.com | 11.28K BTC | $700.40M | 1.78% | +0.11% | -0.55% | -0.04% | 1.229 |
| 15 | WhiteBIT | 18.89K BTC | $1.16B | 2.95% | +0.34% | -0.83% | +1.72% | 1.4572 |
| 16 | HTX | 8.89K BTC | $545.85M | 1.38% | +0.27% | -0.95% | -5.42% | 1.5048 |
| 17 | dYdX | 221.48 BTC | $13.59M | 0.03% | +0.40% | -2.90% | +7.58% | 0.4316 |
| 18 | Deribit | 24.46K BTC | $1.51B | 3.83% | +2.09% | +1.93% | -1.22% | 0.5255 |
| 19 | Bitfinex | 9.33K BTC | $573.46M | 1.46% | +0.41% | -0.47% | -7.92% | 3.1694 |
| 20 | Kraken | 2.22K BTC | $136.19M | 0.34% | -0.68% | -8.68% | +13.08% | 0.173 |
| 21 | Aster | 6.08K BTC | $373.63M | 0.95% | +0.48% | -0.83% | +0.43% | 0.4668 |
| 22 | Lighter | 3.89K BTC | $238.72M | 0.6% | +1.18% | +1.61% | -7.59% | 0.1887 |

Verificación: suma de OI por exchange = $39,27 B vs $39,28 B declarado (0,03%, ✓). Suma de cuotas = 99,91% (✓, dentro de 1 punto). Ningún venue con cambio de OI 24 h superior a ±30% (máximo: Kraken +13,08%): sin concentración en un solo venue hoy.

## A4 · Funding Rate

URL: https://www.coinglass.com/FundingRate

Captura: 2026-11-23T21:37:32 UTC

Matriz de funding por activo y exchange (BTC es "Predicted"; las últimas cuatro columnas son los mercados Token-M de Binance, OKX, Bybit y Hotcoin):

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance(T) | OKX(T) | Bybit(T) | Hotcoin(T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0.0072% | 0.0065% | 0.0038% | 0.0100% | 0.0070% | 0.0066% | 0.0075% | 0.0064% | -0.0001% | 0.0100% | 0.0072% | - | 0.0092% | 0.0100% | 0.0090% | 0.0002% |
| ETH | -0.0065% | -0.0070% | -0.0055% | -0.0032% | -0.0064% | -0.0046% | -0.0038% | -0.0068% | -0.0070% | -0.0189% | -0.0065% | - | -0.0063% | -0.0058% | -0.0043% | 0.0004% |
| SOL | -0.0023% | -0.0039% | -0.0064% | -0.0010% | -0.0022% | 0.0013% | -0.0024% | 0.0013% | 0.0011% | -0.0079% | -0.0021% | - | -0.0042% | 0.0042% | 0.0089% | 0.0037% |
| HYPE | 0.0030%* | 0.0026% | -0.0068% | 0.0050%* | 0.0030%* | 0.0028%* | -0.0006%* | 0.0032% | 0.0021%* | 0.0050%* | 0.0030%* | - | - | 0.0100% | 0.0050%* | - |
| XRP | -0.0094% | -0.0079% | -0.0088% | -0.0054% | -0.0093% | -0.0052% | -0.0043% | 0.0132% | -0.0067% | -0.0018% | -0.0093% | - | -0.0007% | -0.0022% | 0.0041% | 0.0058% |
| XAU | 0.0070%* | 0.0032% | 0.0072%* | - | 0.0070%* | - | 0.0037%* | 0.0072% | 0.0000% | - | - | - | - | - | - | - |
| ZEC | 0.0048% | 0.0048% | 0.0070% | -0.0020% | 0.0048% | 0.0070% | 0.0055% | 0.0049% | 0.0041% | 0.0100% | 0.0048% | - | - | - | - | - |
| NVDA | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | - | 0.0000% | 0.0138% | 0.0000% | - | 0.0000% | 0.0006%* | - | - | - | - |
| SOXL | 0.0000% | 0.0000% | 0.0000% | 0.0088% | 0.0000% | - | 0.0000% | 0.0060% | 0.0000% | - | 0.0000% | 0.0003%* | - | - | - | - |
| BNB | 0.0000% | -0.0018% | -0.0005% | 0.0006% | 0.0000% | 0.0007% | 0.0012% | 0.0006% | 0.0005% | 0.0100% | 0.0000% | - | 0.0000% | - | - | - |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0044% | 0.0000% | - | - | 0.0004%* | - | - | - | - |
| DOGE | -0.0062% | -0.0024% | -0.0049% | -0.0022% | -0.0062% | 0.0002% | -0.0052% | 0.0055% | -0.0003% | -0.0031% | -0.0062% | - | -0.0192% | -0.0059% | 0.0100% | 0.0085% |
| NEAR | -0.0048% | -0.0031% | -0.0060% | 0.0100% | -0.0047% | -0.0028% | 0.0006% | -0.0046% | -0.0081% | 0.0100% | - | - | -0.0094% | - | 0.0100% | - |
| ANT | -0.0014% | - | 0.0000% | 0.0000% | - | - | 0.0000% | - | 0.0000% | - | - | -0.0030%* | - | - | - | - |
| XAUT | 0.0041%* | - | 0.0002%* | 0.0050%* | 0.0004%* | - | 0.0000% | 0.0012% | 0.0040%* | 0.0050%* | - | - | - | - | - | - |
| SKHYNIX | 0.0000% | 0.0000% | 0.0267% | 0.0000% | 0.0000% | - | 0.0139%* | -0.0025% | 0.0000% | - | 0.0000% | - | - | - | - | - |
| MU | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0058% | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| GOOGL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0032% | 0.0011% | 0.0000% | - | 0.0000% | 0.0006%* | - | - | - | - |
| XAG | 0.0000%* | 0.0000% | 0.0061%* | 0.0000% | - | - | 0.0009%* | 0.0015% | 0.0000% | - | - | - | - | - | - | - |
| CL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0126% | - | 0.0000% | 0.0000% | 0.0030%* | - | - | 0.0006%* | - | - | - | - |

## A5 · Long/Short Ratio

URL: https://www.coinglass.com/LongShortRatio

Captura: 2026-11-23T21:37:51 UTC

Paneles de cabecera (tres venues):

| Panel | Type | Long/Short | Sentiment (sitio) |
|---|---|---|---|
| 1 | Retail | 2.67 | Extremely Bullish |
| 1 | Whale Account | 3.06 | Extremely Bullish |
| 1 | Whale Position | 1.59 | Bullish |
| 1 | Smart Money Sentiment | - | Extremely Bearish |
| 2 | Retail | 2.67 | Extremely Bullish |
| 2 | Whale Account | 0.89 | Bearish |
| 2 | Whale Position | 1.51 | Bullish |
| 2 | Smart Money Sentiment | - | Extremely Bullish |
| 3 | Retail | 2.47 | Bullish |
| 3 | Whale Account | 2.47 | Bullish |
| 3 | Whale Position | 0.98 | Neutral |
| 3 | Smart Money Sentiment | - | Extremely Bearish |

Nota obligatoria: las etiquetas Smart Money Sentiment, Whale bias y Extremely Bullish/Bearish son etiquetas del sitio, contradictorias entre paneles (el panel 1 marca Smart Money "Extremely Bearish" y el panel 2 "Extremely Bullish" en la misma lectura): no citables como dirección. Lo citable son los ratios numéricos.

Ranking por activo (no es <table>; leído con __txt, 20 primeras filas):

| # | Activo | Precio | 24h% | Long/Short (5m) | Long% / Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $61335.1 | +0.68% | 0.9771 | 49.42 / 50.58 | Extremely Bearish | 2.67 | Extremely Bullish | 2.67 | Extremely Bearish |
| 2 | ETH | $1721.98 | +0.00% | 1.0488 | 51.19 / 48.81 | Extremely Bearish | 2.22 | Bullish | 2.93 | Extremely Bearish |
| 3 | SOL | $72.53 | +3.17% | 1.656 | 62.35 / 37.65 | Extremely Bearish | 3.89 | Extremely Bearish | 2.55 | Extremely Bearish |
| 4 | HYPE | $64.451 | +2.94% | 1.1496 | 53.48 / 46.52 | Bullish | 1.63 | Neutral | 1.29 | Extremely Bearish |
| 5 | XRP | $0.9407 | +1.61% | 0.9589 | 48.95 / 51.05 | Extremely Bearish | 3.13 | Extremely Bullish | 2.34 | Extremely Bearish |
| 6 | XAU | $3639.44 | +2.36% | 0.7899 | 44.13 / 55.87 | Extremely Bearish | 1.95 | Extremely Bearish | 4.19 | - |
| 7 | ZEC | $791.68 | +0.03% | 1.1101 | 52.61 / 47.39 | Extremely Bullish | 0.92 | Bullish | 1.05 | - |
| 8 | NVDA | $165.41 | +23.52% | 1.4975 | 59.96 / 40.04 | Extremely Bearish | 2.07 | Neutral | 1.93 | - |
| 9 | SOXL | $43.11 | +27.81% | 0.9459 | 48.61 / 51.39 | Extremely Bearish | 3.19 | Extremely Bearish | 3.04 | - |
| 10 | BNB | $559.05 | +0.28% | 1.2227 | 55.01 / 44.99 | Extremely Bearish | 2.58 | Neutral | 1.54 | - |
| 11 | SPCX | $133.85 | +2.00% | 3.995 | 79.98 / 20.02 | Extremely Bearish | 3.59 | Bullish | 4.07 | - |
| 12 | DOGE | $0.05671 | +2.61% | 0.6938 | 40.96 / 59.04 | Extremely Bearish | 2.38 | Extremely Bearish | 3.69 | Extremely Bearish |
| 13 | NEAR | $2.993 | -0.07% | 1.2376 | 55.31 / 44.69 | Bullish | 1.35 | Bullish | 1.57 | - |
| 14 | ANT | $87.71 | -2.69% | 1.0547 | 51.33 / 48.67 | Extremely Bearish | 2.85 | - | - | - |
| 15 | XAUT | $3622.1 | +2.26% | 0.5691 | 36.27 / 63.73 | Extremely Bullish | 1.01 | - | - | - |
| 16 | SKHYNIX | $882.68 | +11.82% | 1.1815 | 54.16 / 45.84 | Extremely Bearish | 2.91 | Extremely Bearish | 2.84 | - |
| 17 | MU | $709.39 | +14.45% | 0.7346 | 42.35 / 57.65 | Bearish | 2.00 | Bullish | 1.73 | - |
| 18 | GOOGL | $283.34 | +2.79% | 0.6423 | 39.11 / 60.89 | Extremely Bearish | 4.65 | Bearish | 6.39 | - |
| 19 | XAG | $43.14 | +3.75% | 0.734 | 42.33 / 57.67 | Extremely Bearish | 6.75 | Extremely Bearish | 5.07 | - |
| 20 | CL | $80.44 | -4.23% | 6.5075 | 86.68 / 13.32 | Extremely Bearish | 2.57 | Extremely Bearish | 2.21 | - |

## A6 · Fear & Greed

URL: https://www.coinglass.com/pro/i/FearGreedIndex

Captura: 2026-11-23T21:38:08 UTC

El valor actual del índice no está en el DOM de esta página: 10 (Extreme Fear), tomado de A1.

Distribución histórica de regímenes (toda la serie):

| Régimen | Días | % de la serie |
|---|---|---|
| Extreme Fear | 423 | 13.24% |
| Fear | 1012 | 31.67% |
| Neutral | 821 | 25.70% |
| Greed | 790 | 24.73% |
| Extreme Greed | 149 | 4.66% |

Total 3.195 días. El régimen actual (Extreme Fear) es el segundo menos frecuente de los cinco.

## A7 · Coinbase Premium

URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index

Captura: 2026-11-23T21:38:33 UTC

Current Premium: −0,12% (cambio +0,02%) · 30D Average: −0,15% (−0,07%) · 1-Year Average: −0,06% (−0,07%) · 1-Year Percentile: 1,37% · Z-Score (1Y): −2,49 ("Relatively Low") · Negative Streak: 61 días, desde 2026-09-22.

Distribución histórica de la tasa de premium: Negative 36,50% (365 días) · Near-Zero 44,50% (445 días) · Positive 19,00% (190 días).

Historical Premium Extremes:

| Fecha | Premium | BTC Price | Retorno 30D |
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

Dato de contexto para la serie histórica: cuatro de los veinte extremos de premium de toda la historia ocurrieron en los últimos 25 días (30-oct, 31-oct, 21-nov, 22-nov), todos del lado negativo.
