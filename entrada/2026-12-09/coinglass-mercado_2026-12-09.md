---
schema: 3
doc: mercado
fecha: 2026-12-09
captura_utc_inicio: 2026-12-09T21:36
captura_utc_fin: 2026-12-09T21:38
btc_precio: 50179.2
viewport: 1600x1200
btc_24h_pct: +5.85
btc_funding_pct: +0.0022
btc_dominance_pct: 56.30
fear_greed: 6
avg_rsi: 50.9
altcoin_season_index: 64
vol_futuros_24h: 216920000000
vol_spot_24h: 19190000000
vol_btc_futuros_24h: 86360000000
vol_btc_spot_24h: 7330000000
oi_total: 95576392079
oi_total_24h_pct: +3.93
oi_btc_total: 38300000000
oi_btc_24h_pct: +7.00
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 38150000000
options_oi_24h_pct: null
long_short_global: 1.0206
coinbase_premium_pct: -0.02
coinbase_premium_30d_pct: -0.13
coinbase_premium_zscore: 0.15
coinbase_premium_percentil_1y: 53.7
coinbase_racha_negativa_dias: 77
etf_ultimo_dia: 2026-12-08
etf_flujo_ultimo_dia_btc: 8820
etf_fondo_mayor_salida: GBTC
etf_fondo_mayor_salida_btc: -232.09
etf_dias_negativos_ultimos_10: 6
etf_fila_hoy_publicada: false
anomalias:
  - "A1: Options Open Interest sin cambio 24h en el DOM (el panel solo expone el nivel, $38.15B); options_oi_24h_pct va null"
  - "A1: la tabla ETF fusiona la fila 10 con la fila de acumulados ('2026-11-24 2024-01-11'), por lo que solo 9 filas diarias son legibles; etf_dias_negativos_ultimos_10 = 6 sobre esas 9"
  - "A1: la fila ETF 2026-12-09 viene con todos los fondos en 0/'-': fila sin publicar, no flujo cero"
  - "Cruce A1 vs C1, liquidaciones 24h: barra superior A1 $576.50M (21:36 UTC) vs C1 $593.26M (21:44 UTC), divergencia 2.9%, bajo el umbral de 5%"
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier
---

# CoinGlass · Mercado · 2026-12-09

- **Fecha (America/New_York):** 2026-12-09
- **Hora local de inicio (UTC-3):** 18:36
- **Ventana UTC de captura:** 2026-12-09T21:36 – 2026-12-09T21:38
- **Método:** extracción por JavaScript sobre el DOM del navegador integrado, viewport 1600×1200. Sin captura de pantalla, sin OCR, sin llamadas a la API interna.
- **Anomalías:** 4 (ver frontmatter). Options OI 24h no legible; tabla ETF con fila 10 fusionada; fila ETF de hoy sin publicar; divergencia de liquidaciones 24h entre A1 y C1 del 2.9% (bajo umbral).

## Para el War Room

1. **BTC $50,179 (+5.85% 24h).** Rebote dentro de un tramo bajista: el premio de Coinbase lleva 77 días negativos y el precio está muy por debajo de los extremos de octubre ($77.8K el 30-oct).
2. **ETF spot BTC — último día publicado 2026-12-08: +8.82K BTC netos.** De los 9 días diarios legibles en la tabla, **6 fueron negativos**. El fondo que más drena es **GBTC (−232.09 BTC el 08-dic)**; en la serie reciente IBIT aportó las salidas gruesas (−10.00K el 04-dic, −7.14K el 03-dic, −6.69K el 01-dic). La fila de hoy todavía no está publicada.
3. **Coinbase Premium −0.02%**, percentil 1Y 53.7%, Z-score 0.15 ("Normal"), **racha negativa de 77 días desde 2026-09-22**. La demanda institucional estadounidense sigue sin pagar prima, aunque hoy el premio está casi plano y por encima de su media de 30 días (−0.13%).
4. **Dominancia BTC 56.30% (+1.61%)** y **Altcoin Season Index 64 (NEUTRAL)**: el capital se concentra en BTC, sin rotación hacia alts.
5. **Fear & Greed 6 — "Extreme Fear".** Históricamente el régimen "Extreme Fear" ocupa solo **439 de 3,211 días (13.67%)** de la serie; es un extremo poco frecuente, no un estado normal.
6. **Acciones cripto y semis en la tabla de OI (24h):** SOXL $36.22 **+10.84%**, MU $738.41 **+10.80%**, NVDA $132.83 **+1.68%**, SNDK $93.72 **+4.84%**, SPCX $138.38 **+3.01%**, GOOGL $283.21 **−0.45%**, SP500 $7,258.7 **+0.18%**. MSTR, COIN, CRCL, BMNR, IREN, CRWV y SKHYNIX no aparecen en el top 20 por OI de hoy.
7. **Oro y dólar:** Gold Futures $3,837.01 (+2.07%), U.S. Dollar Index $104.270 (−0.12%). XAU y XAG figuran entre los 20 mayores OI del sitio, con volúmenes 24h +79.58% y +98.42%.
8. **Balance de BTC en exchanges: 2.61M, −12.74K en el día.** Salida de monedas de los exchanges mientras el precio rebota.

## Síntesis de mercado

- El rebote de hoy (+5.85%) ocurre con Fear & Greed en 6 y addresses in profit en el percentil 2 de 4 años: es un rebote dentro de un régimen de capitulación, no un cambio de régimen confirmado por los datos de esta captura.
- **Coincide:** dominancia BTC al alza + Altcoin Season 64 + funding BTC casi plano (+0.0022%) → sin apalancamiento direccional agresivo detrás del movimiento.
- **Coincide:** volumen de futuros 24h $216.92B (+30.60%) y de spot $19.19B (+14.11%) → el rebote llegó con volumen real, no en vacío.
- **Se contradice:** el ETF más reciente publicado es positivo (+8.82K BTC el 08-dic) pero 6 de los 9 días legibles son negativos, y el premio de Coinbase sigue en racha negativa de 77 días. El flujo institucional estadounidense no confirma el rebote.
- **Se contradice:** los paneles de Long/Short del sitio se contradicen entre sí para BTC (ver nota en A5), por lo que ninguna etiqueta de sentimiento se usa como dirección.
- **Advertencia de dato:** el cambio 24h de Options Open Interest no está en el DOM; el nivel ($38.15B) se transcribe, el porcentaje no existe y no se cita.
- **Advertencia de dato:** la fila ETF del día de hoy está sin publicar. CoinGlass revisa filas hacia atrás; la fila del 08-dic puede cambiar mañana.
- **Advertencia de dato:** el OI de BTC medido en monedas (+1.86% 24h, A3) y en USD (+7.00% 24h, A1) difieren porque el precio subió 5.85%. No son el mismo dato.

## A1 · Panorama global

- **URL:** https://www.coinglass.com/
- **Captura:** 2026-12-09T21:36 UTC

**Barra superior:** 24h Volume $216,818,997,176 (+30.54%) · Open Interest $95,576,392,079 (+3.93%) · 24h Liquidation $576,503,120 (+106.26%) · 24h Long/Short 50.51%/49.49%

**Índices:** Gold Futures +2.07% $3,837.01 · U.S. Dollar Index −0.12% $104.270 · Bitcoin Dominance +1.61% 56.30% · Bitcoin Exchange Balance −12.74K / 2.61M · Fear & Greed Index 6 (Extreme Fear) · AVG RSI 50.9 (NEUTRAL) · Altcoin Season Index 64 (NEUTRAL)

**Panel Derivatives:** Open Interest +3.93% $95.58B · Futures Volume(24h) +30.54% $216.82B · 24h Liquidation +106.26% $576.50M · Options Open Interest $38.15B (sin cambio 24h en el DOM) · CME BTC Open Interest +0.00% $4.62B

**Funding Rate (panel):** Binance BTC/USDT (USDⓈ-M) 0.0030% · Binance BTC/USD (Token-M) −0.0102% · Bybit BTC/USDT (Token-M) 0.0019% · OKX BTC/USDT (USDⓈ-M) −0.0045%

**Long/Short (panel):** Binance BTC/USDT Top Trader L/S (Positions) 1.54 (−3.87%) · Top Trader L/S (Accounts) 1.59 (−36.87%) · OKX BTC Longs/Shorts (Accounts) 1.44 (−28.00%) · Binance BTC/USDT Longs/Shorts (Accounts) 1.43 (−33.44%)

**Top Gainers (4h):** 1 VKTX $34.96 +13.32% · 2 JELLYJELLY $0.04509 +9.12% · 3 CP $0.004543 +8.37% · 4 PORTAL $0.01857 +8.28% · 5 SPORTFUN $0.0108 +7.89%

**OI Change(%) (4h):** 1 RBLX $426.98K +148.38% · 2 OL $351.21K +31.37% · 3 MEMECOIN $258.45K +23.60% · 4 BABYDOGE $7.76K +22.69% · 5 ZIL $4.94M +22.22%

**RSI(4 hour):** 1 CHF $1.186 / 92.57 · 2 ALLO $0.16307 / 86.15 · 3 IOTX $0.004277 / 86.02 · 4 RIF $0.03953 / 83.27 · 5 PORTAL $0.01857 / 81.92

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $50179.2 | +5.85% | 0.0022% | $86.33B | +32.68% | $1.01T | $38.25B | +0.76% | +7.00% | $340.91M |
| 2 | ETH | $1508.4 | +5.46% | 0.0010% | $38.15B | +39.32% | $184.15B | $19.06B | +1.40% | +5.64% | $105.24M |
| 3 | SOL | $62.09 | +3.86% | -0.0065% | $5.59B | +12.91% | $36.77B | $3.24B | +1.08% | +0.51% | $11.78M |
| 4 | HYPE | $63.003 | +5.88% | 0.0076% | $2.04B | +32.65% | $15.76B | $2.48B | +1.49% | +4.01% | $2.47M |
| 5 | XAU | $3839.69 | +2.08% | 0.0015% | $7.33B | +79.58% | - | $1.53B | +3.01% | +2.11% | $8.06M |
| 6 | ZEC | $761.3 | -0.25% | -0.0008% | $5.04B | +11.61% | $12.79B | $1.46B | +3.48% | +2.62% | $8.97M |
| 7 | NVDA | $132.83 | +1.68% | 0.0089% | $3.64B | +25.50% | $3.21T | $1.37B | +2.53% | +1.26% | $3.13M |
| 8 | XRP | $0.8151 | +3.27% | -0.0086% | $2.41B | +30.74% | $51.91B | $1.33B | +1.01% | +0.16% | $4.67M |
| 9 | ANT | $119.34 | +3.10% | -0.0058% | $1.27B | -27.80% | $453.97B | $1.09B | -0.82% | +7.47% | $542.45K |
| 10 | BNB | $456.16 | +2.02% | -0.0055% | $712.18M | +26.25% | $59.91B | $860.02M | -0.25% | -0.39% | $924.60K |
| 11 | SOXL | $36.22 | +10.84% | -0.0000% | $10.49B | +52.10% | $7.03B | $799.81M | +8.50% | -13.18% | $11.02M |
| 12 | XAUT | $3813.84 | +2.03% | 0.0036% | $353.26M | +80.48% | $2.86B | $640.91M | +2.64% | +0.11% | $431.11K |
| 13 | NEAR | $2.79 | -6.53% | -0.0017% | $1.19B | +29.08% | $3.63B | $610.38M | +2.17% | -7.41% | $3.71M |
| 14 | GOOGL | $283.21 | -0.45% | 0.0031% | $364.33M | +18.84% | $3.42T | $590.45M | +0.63% | +1.65% | $213.48K |
| 15 | DOGE | $0.04911 | +0.80% | 0.0014% | $1.05B | +22.53% | $7.70B | $580.36M | +1.37% | +3.02% | $2.03M |
| 16 | SPCX | $138.38 | +3.01% | 0.0016% | $1.86B | +152.64% | $1.87T | $578.67M | -0.26% | -27.51% | $932.76K |
| 17 | MU | $738.41 | +10.80% | 0.0008% | $2.20B | +87.59% | $838.81B | $518.99M | +12.00% | -1.94% | $1.60M |
| 18 | SP500 | $7258.7 | +0.18% | 0.0006% | $467.80M | +111.33% | - | $489.71M | -1.86% | +6.13% | $1.38K |
| 19 | CL | $81.76 | -0.29% | -0.0669% | $483.46M | -4.82% | - | $473.24M | +0.56% | -3.17% | $218.88K |
| 20 | XAG | $47.07 | +4.30% | 0.0014% | $2.15B | +98.42% | - | $400.47M | +1.55% | +6.77% | $2.06M |

### ETF Bitcoin Net Inflow (BTC, 10 filas completas)

| Time(UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-12-08 | -232.09 | +2.87K | +6.29K | 0 | -37.98 | 0 | 0 | 0 | 0 | 0 | -65.41 | 0 | +8.82K |
| 2026-12-07 | 0 | -2.58K | +7.34K | +646.50 | 0 | - | +73.27 | 0 | 0 | 0 | 0 | -866.31 | +4.61K |
| 2026-12-04 | -213.91 | -10.00K | 0 | +126.83 | -198.77 | 0 | 0 | 0 | 0 | 0 | +81.40 | +66.26 | -10.14K |
| 2026-12-03 | -1.01K | -7.14K | -3.46K | -81.49 | -302.21 | 0 | 0 | 0 | -50.93 | 0 | -188.45 | +76.40 | -12.15K |
| 2026-12-02 | 0 | +3.71K | -283.23 | 0 | -108.94 | 0 | 0 | 0 | 0 | 0 | -132.40 | 0 | +3.19K |
| 2026-12-01 | +703.18 | -6.69K | +352.43 | 0 | -302.08 | 0 | 0 | 0 | 0 | 0 | +568.92 | +87.27 | -5.28K |
| 2026-11-30 | 0 | -6.84K | 0 | -225.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7.06K |
| 2026-11-27 | -379.89 | -5.40K | -343.55 | -94.15 | -203.16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6.43K |
| 2026-11-25 | -232.44 | -5.51K | -108.69 | -249.16 | -304.34 | 0 | -162.20 | 0 | 0 | 0 | -1.00K | 0 | -7.58K |
| 2026-11-24 *(fila fusionada con acumulado 2024-01-11)* | -456.97K | +766.64K | +180.44K | +32.74K | +39.38K | +5.00K | +13.19K | +9.54K | +5.60K | +2.16K | +34.75K | +12.58K | +645.06K |
| **Total acumulado** | -458.33K | +729.07K | +190.23K | +32.86K | +37.92K | +5.00K | +13.10K | +9.54K | +5.55K | +2.16K | +34.01K | +11.94K | +613.05K |

La fila `2026-11-24` aparece en el DOM con las cifras del acumulado histórico desde 2024-01-11; la fila diaria del 24-nov no es separable. Anomalía registrada.

## A2 · Volumen

- **URL:** https://www.coinglass.com/volume
- **Captura:** 2026-12-09T21:37 UTC

**Volume Overview (24h):** Futures Volume $216.92B (+30.60%) · Spot Volume $19.19B (+14.11%) · BTC Futures Volume $86.36B (+32.72%, 39.81% del volumen de futuros) · BTC Spot Volume $7.33B (+23.29%, 38.19% del volumen spot)

El cambio 24h del Spot Volume (+14.11%) está dentro de ±100%, por lo que es citable en esta corrida.

**Ranking de futuros 24h:** BTC 86.36B (39.81%) · ETH 38.17B (17.60%) · SOXL 10.50B (4.84%) · XAU 7.33B (3.38%) · SOL 5.59B (2.58%) · ZEC 5.05B (2.33%) · SNDK 3.69B (1.70%) · NVDA 3.65B (1.68%) · SOXS 2.45B (1.13%) · XRP 2.42B (1.11%)

**Crypto Volume Gainers (30d):** 1 ANT $119.38 +3.18% / vol 24h $1.27B (−27.79%) / 30d +17425.73% · 2 FIGHT $0.028909 +21.62% / $239.61M (+110.38%) / +6215.27% · 3 IVV $731 +1.77% / $17.50K (−2.65%) / +4890.04% · 4 IGV $101.08 −1.56% / $5.92M (−16.10%) / +3030.63% · 5 USD1 $0.9986 −0.01% / $219.88K (−49.91%) / +2771.33% · 6 MMT $0.1056 +0.29% / $16.71M (−22.30%) / +2180.31% · 7 ZETA $0.033 −33.47% / $1.01B (−56.72%) / +1954.66% · 8 POWER $0.09501 −12.75% / $180.19M (−55.90%) / +1831.90% · 9 NVDL $10.57 +4.03% / $49.61M (+173.88%) / +1768.60% · 10 MEME $0.0003617 −2.22% / $19.68M (−13.85%) / +1714.07%

**Cruce A1 vs A2 (volumen de futuros 24h):** $216.82B (A1, 21:36 UTC) vs $216.92B (A2, 21:37 UTC) → divergencia 0.05%. Dentro de tolerancia.

## A3 · Open Interest BTC

- **URL:** https://www.coinglass.com/open-interest/BTC
- **Captura:** 2026-12-09T21:37 UTC

| Exchange | OI (BTC) | OI (USD) | Share | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|
| **Total** | **768.00K BTC** | **$38.30B** | 100.00% | -0.10% | +0.03% | -0.79% | +1.86% | 2.26 | 3.80% |
| 1 Binance | 159.45K | $8.00B | 20.89% | -0.01% | -0.31% | -1.24% | +0.66% | -- | 0.79% |
| 2 MEXC | 95.27K | $4.78B | 12.48% | -0.14% | +0.53% | -0.34% | +4.38% | -- | 0.47% |
| 3 CME Institutional | 97.48K | $4.62B | 12.06% | 0.00% | 0.00% | 0.00% | 0.00% | -- | 0.46% |
| 4 Bybit | 83.95K | $4.21B | 11.00% | -0.10% | +1.38% | -0.01% | +4.42% | -- | 0.42% |
| 5 Gate | 69.99K | $3.52B | 9.17% | +0.17% | -0.78% | -3.25% | +6.67% | -- | 0.35% |
| 6 OKX | 44.88K | $2.25B | 5.88% | -0.10% | -0.50% | -1.81% | -0.38% | -- | 0.22% |
| 7 Hyperliquid On-chain | 44.15K | $2.22B | 5.78% | -0.84% | -0.84% | -2.05% | -4.99% | -- | 0.22% |
| 8 Deribit Coin-margined | 33.85K | $1.70B | 4.45% | -0.19% | -1.35% | -0.22% | -6.13% | -- | 0.17% |
| 9 BingX | 24.51K | $1.23B | 3.21% | -0.20% | +2.50% | +12.40% | +27.78% | -- | 0.12% |
| 10 Bitget | 24.50K | $1.23B | 3.21% | +0.10% | +0.38% | -2.28% | +4.54% | -- | 0.12% |
| 11 WhiteBIT | 21.48K | $1.08B | 2.81% | -0.04% | -0.35% | -3.79% | -1.90% | -- | 0.11% |
| 12 KuCoin | 13.71K | $688.47M | 1.79% | +0.17% | +0.85% | -0.71% | -2.89% | -- | 0.07% |
| 13 Crypto.com | 11.32K | $576.02M | 1.50% | +0.04% | -0.04% | -0.04% | +0.34% | -- | 0.06% |
| 14 Hotcoin | 10.75K | $539.75M | 1.40% | 0.00% | 0.00% | 0.00% | -0.02% | -- | 0.05% |
| 15 Bitfinex | 9.54K | $479.45M | 1.25% | +0.00% | -0.03% | -0.42% | -4.21% | -- | 0.05% |
| 16 Bitunix | 7.38K | $370.75M | 0.96% | -0.08% | +0.50% | -1.22% | +4.57% | -- | 0.04% |
| 17 Aster On-chain | 5.62K | $282.28M | 0.73% | -0.50% | -1.59% | -2.40% | +0.89% | -- | 0.03% |
| 18 Lighter On-chain | 3.62K | $181.80M | 0.47% | -1.11% | -0.83% | -12.29% | -5.06% | -- | 0.02% |
| 19 LBank | 2.52K | $126.45M | 0.33% | -0.25% | +3.93% | +1.06% | +9.08% | -- | 0.01% |
| 20 Kraken | 2.46K | $123.66M | 0.32% | -0.03% | -0.78% | +1.20% | +7.00% | -- | 0.01% |
| 21 HTX | 1.50K | $75.34M | 0.19% | +0.08% | +3.52% | +2.51% | +7.44% | -- | <0.01% |
| 22 dYdX On-chain | 133.44 | $6.70M | 0.01% | -1.01% | -1.84% | -0.83% | -3.96% | -- | <0.01% |

**Verificaciones:** suma de OI por exchange $38.291B vs total declarado $38.30B → 0.02% (tolerancia 0.5%, pasa). Suma de cuotas 99.89% vs 100% → 0.11 puntos (tolerancia 1 punto, pasa). Cruce con el top-20 de A1 ($38.25B) → 0.13%, pasa. Ningún exchange supera ±30% en el cambio de OI 24h; el máximo es BingX +27.78%, por debajo del umbral de concentración en un solo venue.

## A4 · Funding Rate

- **URL:** https://www.coinglass.com/FundingRate
- **Captura:** 2026-12-09T21:37 UTC

Matriz de funding predicho por activo y exchange. Las últimas cuatro columnas son los contratos Token-margined (Binance, OKX, Bybit, Hotcoin). `*` marca valores con nota del sitio; `-` indica que el par no cotiza en ese venue.

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance(T) | OKX(T) | Bybit(T) | Hotcoin(T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0.0030% | -0.0046% | 0.0019% | -0.0049% | 0.0029% | 0.0028% | 0.0043% | 0.0011% | -0.0018% | 0.0073% | 0.0030% | - | -0.0102% | -0.0051% | -0.0015% | -0.0096% |
| ETH | 0.0005% | -0.0013% | 0.0023% | -0.0023% | 0.0005% | 0.0023% | -0.0022% | 0.0007% | 0.0019% | 0.0021% | 0.0005% | - | -0.0021% | -0.0041% | 0.0034% | -0.0046% |
| SOL | -0.0043% | -0.0105% | -0.0088% | -0.0117% | -0.0042% | -0.0034% | -0.0088% | -0.0043% | -0.0086% | 0.0019% | -0.0043% | - | -0.0078% | -0.0112% | -0.0198% | 0.0096% |
| HYPE | 0.0050%* | 0.0087% | 0.0100% | 0.0050%* | 0.0050%* | 0.0050%* | 0.0050%* | 0.0050% | 0.0017%* | 0.0050%* | 0.0050%* | - | - | -0.0050% | 0.0050%* | - |
| XAU | 0.0041%* | 0.0000% | 0.0000% | - | 0.0041%* | - | 0.0000% | 0.0045% | 0.0000% | - | - | - | - | - | - | - |
| ZEC | -0.0011% | -0.0010% | -0.0031% | -0.0023% | -0.0009% | 0.0020% | -0.0070% | -0.0008% | 0.0022% | 0.0100% | -0.0011% | - | - | - | - | - |
| NVDA | 0.0095% | 0.0099% | 0.0060% | 0.0256% | - | - | 0.0134% | 0.0101% | 0.0248% | - | 0.0095% | 0.0011%* | - | - | - | - |
| XRP | -0.0090% | -0.0060% | -0.0131% | -0.0077% | -0.0089% | -0.0040% | -0.0030% | 0.0139% | -0.0051% | -0.0161% | -0.0090% | - | -0.0190% | -0.0171% | 0.0072% | -0.0112% |
| ANT | -0.0099% | - | -0.0099% | 0.0000% | - | - | 0.0000% | - | 0.0000% | - | - | -0.0003%* | - | - | - | - |
| BNB | 0.0012% | -0.0095% | -0.0197% | 0.0100% | 0.0011% | -0.0194% | -0.0157% | 0.0006% | 0.0011% | -0.0065% | 0.0012% | - | 0.0000% | - | - | - |
| SOXL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0061% | 0.0000% | - | 0.0000% | -0.0004%* | - | - | - | - |
| XAUT | 0.0050%* | - | 0.0048%* | -0.0164%* | 0.0050%* | - | 0.0000% | 0.0050% | 0.0050%* | 0.0050%* | - | - | - | - | - | - |
| NEAR | -0.0052% | -0.0090% | -0.0022% | 0.0100% | -0.0050% | 0.0007% | -0.0091% | -0.0053% | 0.0007% | 0.0100% | - | - | 0.0095% | - | 0.0100% | - |
| GOOGL | 0.0054% | 0.0054% | 0.0040% | 0.0005% | 0.0054% | - | 0.0000% | 0.0055% | 0.0078% | - | 0.0054% | 0.0006%* | - | - | - | - |
| DOGE | 0.0037% | -0.0006% | -0.0051% | 0.0002% | 0.0037% | 0.0039% | -0.0024% | 0.0039% | 0.0034% | 0.0100% | 0.0037% | - | -0.0063% | -0.0034% | 0.0100% | 0.0165% |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0026% | 0.0000% | - | 0.0000% | -0.0002% | 0.0255% | - | - | 0.0006%* | - | - | - | - |
| MU | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0019% | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| SP500 | - | - | - | - | - | - | - | - | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| CL | -0.0847%* | -0.0732%* | -0.1426% | -0.0727%* | -0.0200% | - | -0.0852% | -0.0832% | -0.0653%* | - | - | -0.0159%* | - | - | - | - |
| XAG | 0.0000% | 0.0069% | 0.0000% | 0.0000% | - | - | 0.0000% | 0.0022% | 0.0040%* | - | - | - | - | - | - | - |

El funding de BTC en BingX, el venue de ejecución, es **+0.0028%** cada 8 h. A ese nivel, un hold largo paga ~0.0084%/día, ~2.6%/año; el funding en Gate (+0.0043%) y WhiteBIT (+0.0073%) es el más caro para largos, y OKX (−0.0046%) y KuCoin (−0.0049%) pagan a los largos. El `btc_funding_pct` del frontmatter (+0.0022%) es el valor agregado que publica A1, no el de BingX.

## A5 · Long/Short Ratio

- **URL:** https://www.coinglass.com/LongShortRatio
- **Captura:** 2026-12-09T21:38 UTC

**Paneles de cabecera (tres venues):**

| Panel | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| 1 | 1.43 Bullish | 1.59 Bullish | 1.54 Bullish | Bearish |
| 2 | 1.44 Bullish | 0.41 🔥 Extremely Bearish | 0.18 🔥 Extremely Bearish | Bearish |
| 3 | 1.77 Bullish | 1.78 Bullish | 0.99 Neutral | 🔥 Extremely Bearish |

Las etiquetas `Smart Money Sentiment`, `Whale bias` y `Extremely Bullish/Bearish` son **etiquetas del sitio, contradictorias entre paneles: no citables como dirección**. El panel 1 marca a las ballenas en 1.59/1.54 "Bullish" y el panel 2 las marca en 0.41/0.18 "Extremely Bearish" para el mismo activo y la misma hora. Lo citable son los ratios numéricos.

**Ranking por activo (20 primeras filas, panel de divs, no `<table>`):**

| # | Activo | Precio | 24h% | L/S (5m) | Long% | Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $50176.8 | +5.82% | 1.2712 | 55.97% | 44.03% | Bearish | 1.43 | Bearish | 1.44 | 🔥 Extremely Bearish |
| 2 | ETH | $1508.77 | +5.48% | 1.0986 | 52.35% | 47.65% | Bearish | 1.55 | Bearish | 2.24 | 🔥 Extremely Bearish |
| 3 | SOL | $62.12 | +3.95% | 1.7278 | 63.34% | 36.66% | 🔥 Extremely Bearish | 2.99 | Bearish | 2.75 | 🔥 Extremely Bearish |
| 4 | HYPE | $62.992 | +5.93% | 1.2242 | 55.04% | 44.96% | 🔥 Extremely Bullish | 1.40 | Neutral | 1.89 | 🔥 Extremely Bearish |
| 5 | XAU | $3837.62 | +2.05% | 1.2743 | 56.03% | 43.97% | Bullish | 1.60 | 🔥 Extremely Bearish | 2.09 | - |
| 6 | ZEC | $760.53 | -0.44% | 1.0982 | 52.34% | 47.66% | 🔥 Extremely Bullish | 1.19 | Bullish | 1.70 | - |
| 7 | NVDA | $132.94 | +1.97% | 0.8983 | 47.32% | 52.68% | 🔥 Extremely Bearish | 8.57 | 🔥 Extremely Bearish | 7.62 | - |
| 8 | XRP | $0.8152 | +3.25% | 1.1844 | 54.22% | 45.78% | 🔥 Extremely Bearish | 2.28 | Neutral | 2.42 | 🔥 Extremely Bearish |
| 9 | ANT | $119.38 | +3.19% | 0.9956 | 49.89% | 50.11% | Bullish | 0.42 | - | - | - |
| 10 | BNB | $456.18 | +2.03% | 0.7743 | 43.64% | 56.36% | 🔥 Extremely Bearish | 2.15 | Bearish | 1.63 | - |
| 11 | SOXL | $36.14 | +10.42% | 0.908 | 47.59% | 52.41% | 🔥 Extremely Bearish | 3.58 | 🔥 Extremely Bearish | 3.61 | - |
| 12 | XAUT | $3812.62 | +2.03% | 0.4144 | 29.30% | 70.70% | 🔥 Extremely Bullish | 1.15 | - | - | - |
| 13 | NEAR | $2.785 | -6.61% | 1.4931 | 59.89% | 40.11% | Bearish | 1.45 | Bullish | 2.62 | - |
| 14 | GOOGL | $283.28 | -0.43% | 0.7156 | 41.71% | 58.29% | 🔥 Extremely Bearish | 5.24 | Neutral | 6.21 | - |
| 15 | DOGE | $0.04906 | +0.64% | 1.1533 | 53.56% | 46.44% | 🔥 Extremely Bearish | 1.90 | 🔥 Extremely Bearish | 2.88 | 🔥 Extremely Bearish |
| 16 | SPCX | $138.38 | +3.02% | 1.0105 | 50.26% | 49.74% | 🔥 Extremely Bearish | 2.50 | 🔥 Extremely Bearish | 3.05 | - |
| 17 | MU | $737.63 | +10.59% | 0.5135 | 33.93% | 66.07% | Bearish | 1.30 | Bullish | 0.91 | - |
| 18 | CL | $81.79 | -0.24% | 3.0388 | 75.24% | 24.76% | 🔥 Extremely Bearish | 2.87 | Neutral | 1.77 | - |
| 19 | XAG | $47.04 | +4.23% | 0.8776 | 46.74% | 53.26% | 🔥 Extremely Bearish | 4.41 | Bearish | 3.46 | - |
| 20 | SNDK | $93.72 | +4.84% | 0.8591 | 46.21% | 53.79% | Bearish | 2.06 | Bearish | 2.07 | - |

El ranking total tiene 14 páginas; se transcriben las 20 primeras filas según el método.

## A6 · Fear & Greed

- **URL:** https://www.coinglass.com/pro/i/FearGreedIndex
- **Captura:** 2026-12-09T21:38 UTC

**Distribución histórica de regímenes (serie completa, 3,211 días):**

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 439 | 13.67% |
| Fear | 1012 | 31.52% |
| Neutral | 821 | 25.57% |
| Greed | 790 | 24.60% |
| Extreme Greed | 149 | 4.64% |

El valor actual del índice no está en el DOM de esta página; se toma de A1: **6, "Extreme Fear"**.

## A7 · Coinbase Premium

- **URL:** https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index
- **Captura:** 2026-12-09T21:38 UTC

**Current Premium:** −0.02% (+0.02%) · **30D Average:** −0.13% (+0.01%) · **1-Year Average:** −0.07% (−0.07%) · **1-Year Percentile:** 53.7% · **Z-Score (1Y):** 0.15 ("Normal") · **Negative Streak:** 77 días, desde 2026-09-22

**Historical Premium Rate Distribution:** Negative 38.10% (381 días) · Near-Zero 44.40% (444 días) · Positive 17.50% (175 días)

**Historical Premium Extremes (20 filas):**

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

Nueve de las veinte lecturas más extremas de la serie son de 2026, y cinco de ellas (30-oct, 31-oct, 01-nov, 03-nov, 28-may) fueron seguidas por retornos de 30 días entre −19% y −24%. Las de 2024 y principios de 2025 fueron seguidas por retornos positivos. El registro no distingue causa de coincidencia; es contexto, no señal.
