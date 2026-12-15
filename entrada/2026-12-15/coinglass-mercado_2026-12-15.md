---
schema: 3
doc: mercado
fecha: 2026-12-15
captura_utc_inicio: 2026-12-15T21:35
captura_utc_fin: 2026-12-15T21:46
btc_precio: 45342.6
viewport: 1600x1200
btc_24h_pct: -2.33
btc_funding_pct: 0.0096
btc_dominance_pct: 54.66
fear_greed: 4
avg_rsi: 41.74
altcoin_season_index: 68
vol_futuros_24h: 196850000000
vol_spot_24h: 19240000000
vol_btc_futuros_24h: 81040000000
vol_btc_spot_24h: 7250000000
oi_total: 91100220937
oi_total_24h_pct: -0.07
oi_btc_total: 34860000000
oi_btc_24h_pct: -0.30
oi_venue_anomalo: BingX
oi_venue_anomalo_pct: 62.04
options_oi: 35470000000
options_oi_24h_pct: null
long_short_global: 1.1519
coinbase_premium_pct: -0.13
coinbase_premium_30d_pct: -0.12
coinbase_premium_zscore: 0.01
coinbase_premium_percentil_1y: 50.14
coinbase_racha_negativa_dias: 83
etf_ultimo_dia: 2026-12-14
etf_flujo_ultimo_dia_btc: -6070
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -3230
etf_dias_negativos_ultimos_10: 5
etf_fila_hoy_publicada: false
anomalias:
  - "Options Open Interest marcó +865.50% de cambio 24h: artefacto de panel, options_oi_24h_pct va null y no se cita. El nivel ($35.47B) sí se transcribe."
  - "BingX reportó +62.04% de cambio de OI 24h en BTC: concentración en un solo venue, no citable como evidencia."
  - "ETF Net Inflow: la fila 2026-12-15 viene con todos los fondos en 0/guion (fila sin publicar). El último día con dato real es 2026-12-14."
  - "La tabla ETF mostró solo 9 filas diarias individuales (del 2026-12-02 al 2026-12-14) más la fila agregada histórica; etf_dias_negativos_ultimos_10 = 5 sobre esas 9 filas, no sobre 10."
  - "A1 no publica Fear & Greed con percentil propio; el valor (4) viene de la barra de índices de A1 y la distribución de regímenes de A6."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);
# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*,
# libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h,
# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra
# oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las
# vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están
# en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Mercado · 2026-12-15

- **Hora local de captura:** 18:35 – 18:46 (UTC-3)
- **Ventana UTC:** 2026-12-15T21:35 / 2026-12-15T21:46
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200. Sin OCR, sin API interna.
- **Anomalías:** 5 (ver frontmatter). Ninguno de los datos marcados se usa como evidencia abajo.

## Para el War Room

- **BTC $45.343, −2,33% en 24 h.** El precio se movió entre $45.180 y $45.370 durante los 11 minutos de captura.
- **ETF spot de BTC: el último día publicado es el 2026-12-14, con −6.070 BTC netos.** De los 9 días publicados que muestra el panel, 5 son negativos. **IBIT es el que más drena** (−3.230 BTC ese día; −10.000 BTC el 2026-12-04). La fila de hoy todavía no está publicada.
- **Coinbase Premium −0,13%, percentil 1Y 50,14%, Z-score 0,01 (Normal), y 83 días consecutivos en negativo desde el 2026-09-22.** La demanda institucional estadounidense lleva casi tres meses sin pagar prima, aunque la lectura de hoy está en la mediana del año, no en un extremo.
- **Dominancia de BTC 54,66% (−0,83%); Altcoin Season Index 68 (Neutral).** El capital no está rotando hacia alts, pero tampoco se concentra más en BTC.
- **Fear & Greed en 4 ("Extreme Fear").** Históricamente el régimen de Extreme Fear ocupa solo el 13,83% de los días registrados (445 de 3.217), contra 31,46% de Fear y 25,52% de Neutral. Es una lectura del decil inferior del registro.
- **Acciones cripto y semis en la tabla de OI (24 h):** NVDA −4,51%, SOXL −3,91%, MU −0,68%, GOOGL −1,81%, SP500 −1,46%, XYZ100 −1,11%. SNDK figura en el ranking de volumen de futuros ($2,61B) y, según A5, cayó −6,29% en 24 h. MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen hoy en el top 20 por OI.
- **Oro y plata al alza mientras cripto cae:** XAU +1,32%, XAG +2,36%, DXY −0,16%.

## Síntesis de mercado

- La foto es de aversión al riesgo dentro de cripto y, al mismo tiempo, de compresión en semis: BTC −2,33% y NVDA −4,51% el mismo día, con oro y plata en verde. No es una rotación cripto→alts; es salida de riesgo.
- El volumen de futuros saltó +37,12% a $196,85B y el de BTC +74,07% a $81,04B, mientras el OI total cae apenas −0,07%. Volumen que sube sin que el OI suba es rotación y cierre de posiciones, no apertura de nuevas.
- Funding sigue positivo y normal (BTC 0,0096%, predicho 0,0100% en casi todos los venues). No hay el funding negativo que suele acompañar a una capitulación de largos. **Esto contradice la lectura de pánico que da el Fear & Greed de 4.**
- El Coinbase Premium en 83 días negativos consecutivos es el dato más persistente del bloque, pero su percentil 1Y (50,14) y su Z-score (0,01) dicen que el nivel de hoy es normal, no extremo. La racha es la señal, no la profundidad.
- Los extremos históricos del premium muestran que el 2026-12-04 (−0,19%, BTC $52.753) ya figura entre los 20 peores registros: es decir, esta fase ya dejó su huella en el ranking histórico.
- Los ratios Long/Short de BTC están largos en retail (2,43 Binance, 2,40 OKX) mientras las etiquetas de ballenas de Binance y Bybit están en "Extremely Bearish". Lo citable son los ratios; las etiquetas no (ver A5).
- Advertencia de dato: el cambio 24 h del Options OI (+865,50%) es artefacto de panel y no se usa. El +62,04% de OI de BingX es concentración en un venue, no evidencia de mercado.
- El Altcoin Season Index en 68 con dominancia bajando −0,83% es una contradicción menor que no se resuelve hoy: hay algo de dispersión en alts (FRAX +21,95%, RARE +11,39%) pero sin un flujo sostenido.

## A1 · Panorama global

`https://www.coinglass.com/` · captura 2026-12-15T21:35Z

**Barra superior:** 24h Volume $196.831.697.231 (+37,11%) · Open Interest $91.100.220.937 (−0,07%) · 24h Liquidation $719.708.116 (+120,45%) · 24h Long/Short 50,31%/49,69%

**Índices:** AVG RSI 41,74 (NEUTRAL) · Altcoin Season Index 68 (NEUTRAL) · Gold Futures +1,17% $3.708,83 · U.S. Dollar Index −0,16% $105,410 · Bitcoin Dominance −0,83% 54,66% · Bitcoin Exchange Balance −10,14K (2,63M) · Fear & Greed Index 4 (Extreme Fear)

**Derivados:** Open Interest $91,10B (−0,07%) · Futures Volume 24h $196,83B (+37,11%) · 24h Liquidation $719,71M (+120,45%) · Options Open Interest $35,47B (+865,50% — artefacto, no citable) · CME BTC Open Interest $4,52B (−4,05%)

**Funding (panel):** Binance BTC/USDT (USDⓈ-M) 0,0100% · Binance BTC/USD (Token-M) 0,0100% · Bybit BTC/USDT (Token-M) 0,0100% · OKX BTC/USDT (USDⓈ-M) 0,0100%

**Long/Short (panel):** Binance BTC/USDT Top Trader Long/Short (Positions) 1,98 (+6,27%) · Binance BTC/USDT Top Trader Long/Short (Accounts) 2,74 (+1,74%) · OKX BTC Longs/Shorts (Accounts) 2,41 (+3,88%) · Binance BTC/USDT Longs/Shorts (Accounts) 2,43 (+3,14%)

**Top Gainers (4h):** 1 FRAX $0,2622 +21,95% · 2 RARE $0,00964 +11,39% · 3 RIVER $0,8242 +10,69% · 4 CFG $0,05569 +10,10% · 5 BASED $0,05117 +6,92%

**OI Change % (4h):** 1 FRAX $8,63M +73,84% · 2 QUBT $111,72K +66,86% · 3 RARE $4,26M +44,76% · 4 DODO $1,52M +37,39% · 5 CFG $11,31M +36,28%

**RSI (4 hour):** 1 FRAX $0,2622 90,14 · 2 ARK $0,147 84,43 · 3 TZA $57,58 78,7 · 4 BASED $0,05117 77,51 · 5 NVD $7,023 76,53

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $45342.6 | -2.33% | 0.0096% | $81.04B | +74.07% | $909.71B | $34.84B | -0.30% | -0.30% | $426.21M |
| 2 | ETH | $1407.07 | -1.29% | 0.0063% | $34.74B | +43.53% | $171.82B | $18.15B | +0.16% | +0.02% | $109.98M |
| 3 | SOL | $55.78 | -1.27% | 0.0031% | $5.23B | +24.49% | $33.22B | $3.10B | -0.72% | +0.50% | $16.62M |
| 4 | HYPE | $63.683 | +2.85% | 0.0073% | $2.27B | +47.07% | $15.94B | $2.56B | -0.40% | +5.27% | $6.15M |
| 5 | ANT | $129.76 | +4.01% | -0.0199% | $2.76B | -0.51% | $428.79B | $1.57B | -0.52% | +4.22% | $1.27M |
| 6 | XAU | $3713.87 | +1.32% | 0.0007% | $3.76B | -0.12% | - | $1.44B | +1.13% | -0.20% | $4.28M |
| 7 | NVDA | $119.22 | -4.51% | 0.0110% | $2.17B | +13.08% | $2.86T | $1.43B | -0.25% | +11.80% | $5.32M |
| 8 | ZEC | $633.9 | -3.91% | 0.0083% | $5.09B | +17.97% | $10.75B | $1.36B | +0.06% | -3.29% | $26.68M |
| 9 | XRP | $0.7565 | -0.12% | 0.0058% | $2.11B | +39.63% | $48.16B | $1.27B | +0.59% | +1.70% | $5.93M |
| 10 | BNB | $437.77 | -0.64% | 0.0109% | $746.14M | +89.50% | $57.48B | $823.50M | -0.21% | +0.98% | $2.92M |
| 11 | SOXL | $30.46 | -3.91% | 0.0003% | $7.13B | -10.87% | $7.03B | $697.95M | -3.06% | -2.66% | $5.26M |
| 12 | SPCX | $149.22 | +1.59% | 0.0009% | $617.99M | +5.26% | $2.03T | $629.07M | -0.08% | +3.48% | $639.36K |
| 13 | NEAR | $2.367 | +1.24% | 0.0088% | $943.76M | +35.66% | $3.11B | $609.81M | -0.91% | +8.10% | $3.57M |
| 14 | XAUT | $3693.68 | +1.31% | 0.0034% | $252.49M | +13.28% | $2.77B | $563.78M | +0.50% | +2.41% | $84.70K |
| 15 | DOGE | $0.04498 | -3.31% | 0.0064% | $1.11B | +67.51% | $7.06B | $538.24M | +0.68% | -0.02% | $3.26M |
| 16 | GOOGL | $263.04 | -1.81% | 0.0102% | $291.74M | -18.16% | $3.18T | $506.06M | +0.15% | -1.44% | $350.56K |
| 17 | MU | $749.25 | -0.68% | 0.0005% | $1.84B | -5.88% | $843.55B | $486.29M | +1.36% | +3.70% | $649.68K |
| 18 | SP500 | $6911 | -1.46% | 0.0006% | $474.03M | +16.18% | - | $470.72M | +0.38% | -0.72% | $4.88K |
| 19 | XYZ100 | $25770 | -1.11% | 0.0005% | $370.83M | -5.48% | - | $422.89M | -10.05% | -11.10% | $0 |
| 20 | XAG | $42.93 | +2.36% | 0.0046% | $1.24B | +3.32% | - | $402.46M | -1.86% | -1.65% | $2.10M |

### ETF Bitcoin spot · Net Inflow (BTC)

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-15 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-12-14 | -1.01K | -3.23K | -2.43K | - | -69.36 | 0 | 0 | 0 | 0 | 0 | +781.92 | -117.71 | -6.07K |
| 2026-12-11 | 0 | -1.62K | -2.59K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -4.20K |
| 2026-12-10 | -620.98 | +809.46 | -817.40 | 0 | -172.61 | 0 | -73.41 | +93.25 | +109.12 | +15.87 | 0 | -152.77 | -809.47 |
| 2026-12-09 | 0 | +1.29K | +2.75K | 0 | -131.06 | 0 | -73.99 | 0 | 0 | 0 | -88.78 | 0 | +3.74K |
| 2026-12-08 | -232.09 | +2.87K | +6.29K | 0 | -37.98 | 0 | 0 | 0 | 0 | 0 | -65.41 | 0 | +8.82K |
| 2026-12-07 | 0 | -2.58K | +7.34K | +646.50 | 0 | - | +73.27 | 0 | 0 | 0 | 0 | -866.31 | +4.61K |
| 2026-12-04 | -213.91 | -10.00K | 0 | +126.83 | -198.77 | 0 | 0 | 0 | 0 | 0 | +81.40 | +66.26 | -10.14K |
| 2026-12-03 | -1.01K | -7.14K | -3.46K | -81.49 | -302.21 | 0 | 0 | 0 | -50.93 | 0 | -188.45 | +76.40 | -12.15K |
| 2026-12-02 | 0 | +3.71K | -283.23 | 0 | -108.94 | 0 | 0 | 0 | 0 | 0 | -132.40 | 0 | +3.19K |
| 2026-12-01 … 2024-01-11 (agregado) | -456.88K | +742.20K | +180.34K | +32.17K | +38.57K | +5.00K | +13.03K | +9.54K | +5.60K | +2.16K | +34.31K | +12.67K | +618.72K |
| **Total** | -459.96K | +726.31K | +187.15K | +32.86K | +37.55K | +5.00K | +12.96K | +9.64K | +5.66K | +2.18K | +34.70K | +11.67K | **+605.71K** |

La fila 2026-12-15 tiene todos los fondos en 0/guion: **fila sin publicar**, no flujo cero.

## A2 · Volumen

`https://www.coinglass.com/volume` · captura 2026-12-15T21:36Z

- **Futures Volume 24h:** $196,85B (+37,12%)
- **Spot Volume 24h:** $19,24B (+25,99%) — el cambio está dentro de ±100%, se cita
- **BTC Futures Volume:** $81,04B (+74,07%) — 41,17% del volumen de futuros
- **BTC Spot Volume:** $7,25B (+77,45%) — 37,67% del volumen spot

### Ranking de futuros 24h

| Símbolo | Volumen | Cuota |
|---|---|---|
| BTC | 81.05B | 41.17% |
| ETH | 34.74B | 17.65% |
| SOXL | 7.13B | 3.62% |
| SOL | 5.23B | 2.66% |
| ZEC | 5.09B | 2.59% |
| XAU | 3.76B | 1.91% |
| ANT | 2.76B | 1.40% |
| SNDK | 2.61B | 1.33% |
| HYPE | 2.27B | 1.15% |
| NVDA | 2.17B | 1.10% |

**Verificación cruzada A1 vs A2:** volumen de futuros 24h $196,83B (A1, 21:35Z) vs $196,85B (A2, 21:36Z) → 0,01% de divergencia. Dentro de tolerancia.

## A3 · Open Interest BTC

`https://www.coinglass.com/open-interest/BTC` · captura 2026-12-15T21:36Z

| Exchange | OI (BTC) | OI (USD) | Cuota | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|
| **Total** | 768.61K BTC | $34.86B | 100.00% | -0.13% | -0.15% | +0.08% | +2.12% | 2.33 | 3.83% |
| 1 Binance | 160.49K | $7.28B | 20.87% | -0.09% | +0.10% | +1.29% | +2.75% | -- | 0.80% |
| 2 CME Institutional | 99.84K | $4.53B | 12.98% | 0.00% | 0.00% | 0.00% | -1.70% | -- | 0.50% |
| 3 MEXC | 87.88K | $3.99B | 11.43% | -0.36% | +0.35% | +0.58% | -0.80% | -- | 0.44% |
| 4 Bybit | 85.02K | $3.86B | 11.06% | +0.10% | -0.27% | +0.69% | +4.86% | -- | 0.42% |
| 5 Gate | 66.62K | $3.02B | 8.66% | -0.39% | -0.80% | -2.88% | -2.99% | -- | 0.33% |
| 6 Hyperliquid On-chain | 46.86K | $2.13B | 6.09% | +0.13% | -1.30% | +2.41% | +1.73% | -- | 0.23% |
| 7 OKX | 44.76K | $2.03B | 5.82% | -0.40% | +0.78% | -1.64% | -1.25% | -- | 0.22% |
| 8 Deribit Coin-margined | 37.00K | $1.68B | 4.81% | -0.17% | -0.30% | -1.44% | +4.24% | -- | 0.18% |
| 9 BingX | 26.23K | $1.19B | 3.41% | -0.43% | -1.57% | +1.84% | **+62.04%** | -- | 0.13% |
| 10 Bitget | 24.06K | $1.09B | 3.12% | -0.06% | -0.31% | -0.20% | +2.84% | -- | 0.12% |
| 11 WhiteBIT | 21.11K | $957.41M | 2.74% | -0.20% | +0.26% | +0.94% | +1.59% | -- | 0.11% |
| 12 KuCoin | 13.23K | $599.58M | 1.71% | -0.01% | +0.52% | -0.41% | -4.40% | -- | 0.07% |
| 13 Crypto.com | 11.20K | $512.91M | 1.47% | +0.00% | +0.14% | +0.29% | +0.12% | -- | 0.06% |
| 14 Bitfinex | 9.79K | $444.51M | 1.27% | +0.00% | +0.01% | +0.04% | +8.81% | -- | 0.05% |
| 15 Hotcoin | 9.70K | $439.91M | 1.26% | 0.00% | 0.00% | -7.77% | +4.76% | -- | 0.05% |
| 16 Bitunix | 7.63K | $345.64M | 0.99% | -0.32% | -0.98% | +0.43% | -16.49% | -- | 0.04% |
| 17 Aster On-chain | 5.76K | $261.07M | 0.74% | +0.01% | -0.08% | -0.78% | +2.35% | -- | 0.03% |
| 18 Lighter On-chain | 4.11K | $186.46M | 0.53% | -0.15% | -1.36% | -0.30% | +2.05% | -- | 0.02% |
| 19 Kraken | 3.04K | $137.67M | 0.39% | -0.18% | +0.37% | -4.05% | +2.36% | -- | 0.02% |
| 20 LBank | 2.86K | $129.64M | 0.37% | +0.04% | +0.18% | +0.46% | +2.08% | -- | 0.01% |
| 21 HTX | 1.31K | $59.48M | 0.17% | -0.16% | -0.45% | -1.61% | -0.82% | -- | <0.01% |
| 22 dYdX On-chain | 134.70 BTC | $6.10M | 0.01% | +0.00% | -0.03% | +1.29% | +2.13% | -- | <0.01% |

**Verificaciones:**
- Suma de OI por exchange = $34,880B vs total declarado $34,86B → 0,06%. Dentro de tolerancia (0,5%).
- Suma de cuotas % = 99,90% vs 100% → 0,10 puntos. Dentro de tolerancia (1 punto).
- OI BTC: A1 ($34,84B) vs A3 ($34,86B) → 0,06%. Dentro de tolerancia (5%).
- **BingX +62,04% de OI 24h: concentración en un solo venue.** No es un error ni dato contaminado; el OI absoluto del venue es $1,19B (3,41% del total). No se cita como evidencia.
- El 24h de A3 (+2,12%) está medido en monedas; el de A1 (−0,30%) en USD. `oi_btc_24h_pct` usa el de A1.

## A4 · Funding Rate

`https://www.coinglass.com/FundingRate` · captura 2026-12-15T21:37Z

| Símbolo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0084% | 0.0100% | 0.0068% | 0.0100% | 0.0100% | - |
| ETH | 0.0053% | 0.0050% | 0.0081% | 0.0067% | 0.0052% | 0.0080% | 0.0040% | 0.0050% | -0.0065% | 0.0100% | 0.0053% | - |
| SOL | 0.0062% | 0.0034% | 0.0055% | 0.0029% | 0.0061% | 0.0060% | -0.0017% | 0.0057% | -0.0044% | -0.0202% | 0.0062% | - |
| HYPE | 0.0050%* | 0.0100% | 0.0100% | 0.0050%* | 0.0050%* | 0.0050%* | 0.0009%* | 0.0050% | 0.0050%* | 0.0050%* | 0.0050%* | - |
| ANT | -0.0337% | - | -0.0235% | -0.0052% | - | - | 0.0000% | - | -0.0346% | - | - | -0.0011%* |
| XAU | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | - | 0.0000% | 0.0059% | 0.0000% | - | - | - |
| NVDA | 0.0141% | 0.0148% | 0.0164% | 0.0643% | - | - | 0.0145% | 0.0139% | 0.0121% | - | 0.0141% | 0.0020%* |
| ZEC | 0.0100% | 0.0056% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0039% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | - |
| XRP | 0.0079% | 0.0058% | 0.0035% | 0.0100% | 0.0078% | 0.0079% | 0.0046% | 0.0134% | 0.0076% | 0.0100% | 0.0079% | - |
| BNB | 0.0128% | 0.0100% | 0.0100% | 0.0100% | 0.0127% | 0.0070% | 0.0100% | -0.0117% | 0.0100% | 0.0097% | 0.0128% | - |
| SOXL | 0.0000% | 0.0000% | 0.0000% | 0.0055% | 0.0000% | - | 0.0000% | 0.0013% | 0.0000% | - | 0.0000% | 0.0015%* |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0002% | 0.0000% | - | - | 0.0006%* |
| NEAR | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0040% | 0.0100% | 0.0100% | 0.0100% | - | - |
| XAUT | 0.0050%* | - | 0.0029%* | 0.0050%* | 0.0050%* | - | 0.0000% | 0.0050% | 0.0050%* | 0.0050%* | - | - |
| DOGE | 0.0100% | 0.0040% | 0.0042% | 0.0073% | 0.0100% | 0.0100% | 0.0004% | 0.0100% | 0.0086% | 0.0017% | 0.0100% | - |
| GOOGL | 0.0192% | 0.0152% | 0.0083% | 0.0309% | 0.0191% | - | 0.0125% | 0.0178% | 0.0100% | - | 0.0192% | 0.0015%* |
| MU | 0.0000% | 0.0000% | 0.0000% | 0.0111% | 0.0000% | - | 0.0000% | 0.0008% | 0.0000% | - | - | 0.0006%* |
| SP500 | - | - | - | - | - | - | - | - | 0.0000% | - | - | 0.0006%* |
| XYZ100 | - | - | - | - | - | - | - | - | - | - | - | 0.0005%* |
| XAG | 0.0090%* | 0.0082% | 0.0063%* | 0.0131%* | - | - | 0.0000% | 0.0079% | 0.0072%* | - | - | - |

Columnas coin-margined (segundo bloque de la tabla del sitio): Binance / OKX / Bybit / Hotcoin — BTC Predicted 0,0100% / 0,0100% / 0,0100% / 0,0130%.

## A5 · Long/Short Ratio

`https://www.coinglass.com/LongShortRatio` · captura 2026-12-15T21:37Z

**Paneles de cabecera (tres venues):**

| Tipo | Panel 1 | Panel 2 | Panel 3 |
|---|---|---|---|
| Retail | 2.43 (Bullish) | 2.41 (Bullish) | 2.19 (Bullish) |
| Whale Account | 2.74 (Extremely Bullish) | 0.39 (Extremely Bearish) | 2.20 (Bullish) |
| Whale Position | 1.98 (Bullish) | 0.49 (Extremely Bearish) | 0.98 (Neutral) |
| Smart Money Sentiment | — (Extremely Bearish) | — (Bullish) | — (Extremely Bearish) |

> Las etiquetas `Smart Money Sentiment`, `Whale bias` y `Extremely Bullish/Bearish` son etiquetas del sitio, contradictorias entre paneles: no citables como dirección. Lo citable son los ratios numéricos.

### Ranking por activo (no es `<table>`; leído con `__txt`) — 20 primeras filas

| # | Activo | Precio | 24h% | Long/Short (5m) | Long% / Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $45271 | -2.50% | 1.1519 | 53.53% / 46.47% | Extremely Bearish | 2.43 | Bullish | 2.40 | Extremely Bearish |
| 2 | ETH | $1405.29 | -1.50% | 0.5179 | 34.12% / 65.88% | Extremely Bearish | 2.20 | Bearish | 3.47 | Extremely Bearish |
| 3 | SOL | $55.7 | -1.47% | 1.12 | 52.83% / 47.17% | Extremely Bearish | 3.13 | Extremely Bearish | 3.54 | Extremely Bearish |
| 4 | HYPE | $63.614 | +2.65% | 0.7947 | 44.28% / 55.72% | Bearish | 1.66 | Neutral | 2.39 | Extremely Bearish |
| 5 | ANT | $130 | +3.99% | 6.1685 | 86.05% / 13.95% | Bullish | 0.21 | - | - | - |
| 6 | XAU | $3713.21 | +1.26% | 0.4686 | 31.91% / 68.09% | Extremely Bearish | 1.73 | Bearish | 2.07 | - |
| 7 | NVDA | $119.15 | -4.67% | 1.9886 | 66.54% / 33.46% | Extremely Bearish | 7.74 | Extremely Bearish | 6.76 | - |
| 8 | ZEC | $633.2 | -4.07% | 0.9011 | 47.40% / 52.60% | Bullish | 1.14 | Neutral | 2.34 | - |
| 9 | XRP | $0.7558 | -0.21% | 1.0964 | 52.30% / 47.70% | Extremely Bearish | 2.17 | Extremely Bullish | 2.81 | Extremely Bearish |
| 10 | BNB | $437.22 | -0.77% | 0.7062 | 41.39% / 58.61% | Extremely Bearish | 2.26 | Bullish | 2.59 | - |
| 11 | SOXL | $30.49 | -3.88% | 1.594 | 61.45% / 38.55% | Extremely Bearish | 5.28 | Extremely Bearish | 5.27 | - |
| 12 | SPCX | $149.24 | +1.61% | 1.3408 | 57.28% / 42.72% | Bearish | 1.67 | Bearish | 1.45 | - |
| 13 | NEAR | $2.363 | +1.24% | 0.8619 | 46.29% / 53.71% | Bullish | 1.05 | Bullish | 1.46 | - |
| 14 | XAUT | $3692.85 | +1.26% | 1.6399 | 62.12% / 37.88% | Extremely Bullish | 0.92 | - | - | - |
| 15 | DOGE | $0.04492 | -3.48% | 0.8054 | 44.61% / 55.39% | Bearish | 1.80 | Extremely Bearish | 3.32 | Extremely Bearish |
| 16 | GOOGL | $262.99 | -1.86% | 0.6015 | 37.56% / 62.44% | Extremely Bearish | 6.34 | Extremely Bearish | 7.83 | - |
| 17 | MU | $749.52 | -0.72% | 2.2573 | 69.30% / 30.70% | Bearish | 1.12 | Bullish | 1.10 | - |
| 18 | XAG | $42.92 | +2.24% | 0.2677 | 21.12% / 78.88% | Extremely Bearish | 3.86 | Bearish | 3.34 | - |
| 19 | SNDK | $81.94 | -6.29% | 1.4201 | 58.68% / 41.32% | Extremely Bearish | 4.07 | Extremely Bearish | 3.80 | - |
| 20 | CL | $75.77 | -1.50% | 0.4459 | 30.84% / 69.16% | Extremely Bearish | 5.86 | Extremely Bearish | 2.83 | - |

## A6 · Fear & Greed

`https://www.coinglass.com/pro/i/FearGreedIndex` · captura 2026-12-15T21:37Z

**Distribución histórica de regímenes:**

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 445 | 13.83% |
| Fear | 1012 | 31.46% |
| Neutral | 821 | 25.52% |
| Greed | 790 | 24.56% |
| Extreme Greed | 149 | 4.63% |

Total: 3.217 días registrados.

El valor actual del índice no está en el DOM de esta página; **4 (Extreme Fear)** viene de A1.

## A7 · Coinbase Premium

`https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index` · captura 2026-12-15T21:38Z

- **Current Premium:** −0,13% (cambio −0,03%)
- **30D Average:** −0,12% (+0,03%)
- **1-Year Average:** −0,07% (−0,07%)
- **1-Year Percentile:** 50,14%
- **Z-Score (1Y):** 0,01 — "Normal"
- **Negative Streak:** 83 días, desde 2026-09-22

**Distribución histórica del premium:** Negativo 38,30% (383 días) · Cerca de cero 44,20% (442 días) · Positivo 17,50% (175 días)

### Historical Premium Extremes (20 registros)

| Fecha | Premium | Precio BTC | Retorno 30D |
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
