---
schema: 3
doc: mercado
fecha: 2026-12-03
captura_utc_inicio: 2026-12-03T21:36:00Z
captura_utc_fin: 2026-12-03T21:39:07Z
btc_precio: 53970
viewport: 1600x1200
btc_24h_pct: -8.89
btc_funding_pct: 0.0075
btc_dominance_pct: 56.75
fear_greed: 12
avg_rsi: 49.31
altcoin_season_index: 72
vol_futuros_24h: 433950631885
vol_spot_24h: 47360000000
vol_btc_futuros_24h: 206730000000
vol_btc_spot_24h: 23310000000
oi_total: 106075207210
oi_total_24h_pct: -0.06
oi_btc_total: 42120000000
oi_btc_24h_pct: -1.36
oi_venue_anomalo: BingX
oi_venue_anomalo_pct: 36.91
options_oi: 37370000000
options_oi_24h_pct: null
long_short_global: 0.9467
coinbase_premium_pct: -0.20
coinbase_premium_30d_pct: -0.13
coinbase_premium_zscore: -0.81
coinbase_premium_percentil_1y: 23.01
coinbase_racha_negativa_dias: 71
etf_ultimo_dia: 2026-12-02
etf_flujo_ultimo_dia_btc: 3190
etf_fondo_mayor_salida: FBTC
etf_fondo_mayor_salida_btc: -283.23
etf_dias_negativos_ultimos_10: 8
etf_fila_hoy_publicada: false
anomalias:
  - "sesion de CoinGlass cerrada: la barra superior muestra 'Login' en todas las paginas; afecta C2 (Liquidated in 24h no legible)"
  - "Options Open Interest cambio 24h +1104.94% (>±100%): artefacto de panel, options_oi_24h_pct = null, no citable; el nivel $37.37B si se transcribe"
  - "Futures Volume 24h cambio +178.81% y BTC Futures Volume +328.18% (>±100%): mismos sintomas de artefacto de panel; los niveles se transcriben, los porcentajes no se citan"
  - "concentracion en un solo venue (OI BTC 24h, en monedas): BingX +36.91% y Hyperliquid On-chain +35.57%; evento real dentro de la ventana de 24h, no glitch, no citable como evidencia"
  - "etf_dias_negativos_ultimos_10 = 8 sobre 9 filas publicadas visibles (la decima fila es la de hoy, sin publicar), no sobre 10"
  - "liq_metales / XAG: XAG no aparece en la pagina 1 del ranking por activo de C1; ver archivo de liquidaciones"
# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass — Mercado · 2026-12-03

- Fecha (America/New_York al inicio de la captura): 2026-12-03
- Hora local del sitio (UTC-3): 18:36 – 18:39
- Ventana UTC de captura: 2026-12-03T21:36:00Z – 2026-12-03T21:39:07Z
- Método: extracción por JavaScript sobre el DOM, viewport 1600x1200. Sin OCR, sin captura de pantalla, sin llamadas a la API interna.
- Anomalías: 6 (ver frontmatter). La sesión de CoinGlass figura cerrada; Options OI y los cambios 24h de volumen de futuros quedan fuera de la evidencia citable.

## Para el War Room

- BTC cotiza $53,970, −8.89% en 24 h; el ranking de Long/Short, leído tres minutos después, ya marcaba $53,606 (−9.39%). Es un día de caída, no una foto de cierre.
- Flujo ETF spot de Bitcoin: el último día publicado es el 2026-12-02 con **+3.19K BTC de entrada neta**, el primer día positivo en más de dos semanas. La fila de hoy (12-03) todavía no está publicada. De los 9 días publicados visibles, 8 fueron negativos; el fondo que más drenó en el período fue **IBIT** (−8.79K BTC el 20-nov, −8.58K el 19-nov, −8.32K el 23-nov), y dentro del día positivo del 12-02 el que más salida tuvo fue FBTC (−283 BTC).
- Coinbase Premium en **−0.20%**, percentil 23 de un año, Z-score −0.81, con una **racha negativa de 71 días** que arranca el 2026-09-22. La demanda institucional estadounidense sigue pagando por debajo del offshore; es la lectura más persistente del panel.
- Dominancia de BTC **56.75%** (−2.68% en 24 h) y Altcoin Season Index **72** (etiqueta "Neutral" del sitio). La dominancia cediendo en un día de caída de BTC es inusual y conviene mirarla contra el rebote de ZEC (+20.63%).
- Fear & Greed en **12 (Extreme Fear)**. El régimen de Extreme Fear ocupa 433 de 3,205 días de historia, un **13.51%** del registro: es un estado poco frecuente, no el modo habitual del mercado.
- Acciones y semis que aparecen en la tabla de OI, variación 24 h: **SNDK +18.06%**, **SOXL +14.03%**, **SKHYNIX +9.48%**, **MU +7.11%**, **GOOGL +0.22%**, **NVDA −0.63%**. MSTR, COIN, CRCL, BMNR, IREN y CRWV no entran al top 20 por OI hoy. El complejo de memoria y semis sube con fuerza el mismo día en que BTC pierde casi 9%.

## Síntesis de mercado

- La caída de BTC es de precio y de apalancamiento a la vez: $2.81B de liquidaciones en 24 h, +1065% sobre el día anterior, con 79.3% del lado largo. El dato de liquidaciones cruza bien entre la barra de A1 y C1.
- Hay una contradicción limpia entre precio y posicionamiento: el precio cae 8.89% mientras los ratios de retail en Binance (4.41) y OKX (3.99) marcan largos extremos. Los minoristas no capitularon; el régimen de Extreme Fear convive con largos apilados.
- El OI total apenas se mueve (−0.06% en USD) pero en monedas de BTC sube +8.16%: con el precio cayendo 9%, el notional se sostiene porque entraron más contratos. Eso no es desapalancamiento, es rotación con reposición.
- Coinbase Premium negativo por 71 días seguidos y flujo ETF que recién hoy publica un día positivo apuntan a la misma cosa: el bid estadounidense ha estado ausente durante todo el tramo de caída. El +3.19K BTC del 12-02 es un dato, no todavía una tendencia.
- Advertencia de dato: los cambios 24 h de Options OI (+1104.94%) y de volumen de futuros (+178.81%, BTC +328.18%) están en territorio de artefacto de panel. Los niveles absolutos se transcriben; los porcentajes no entran en ninguna lectura.
- Advertencia de dato: la sesión de CoinGlass figura cerrada en toda la corrida. No afecta al bloque de mercado, pero sí anula "Liquidated in 24h" en el mapa de liquidaciones.
- Advertencia de dato: BingX (+36.91%) y Hyperliquid (+35.57%) concentran el salto de OI en monedas. Es concentración en un solo venue, no error, y queda fuera de la evidencia.
- El funding sigue positivo y chato (Binance BTC/USDT 0.0075%, predicho 0.0077%; varios venues clavados en el techo de 0.0100%). Nadie está pagando por estar corto: en un hold largo el carry sigue corriendo contra el corto, no a favor.

## A1 · Panorama global

- URL: https://www.coinglass.com/
- Captura: 2026-12-03T21:36:00Z (sitio 18:36, UTC-3)

Barra superior:

| Métrica | Valor | Cambio 24h |
|---|---|---|
| 24h Volume | $433,950,631,885 | +178.81% (artefacto, no citable) |
| Open Interest | $106,075,207,210 | −0.06% |
| 24h Liquidation | $2,805,445,693 | +1065.37% |
| 24h Long/Short | 48.63% / 51.37% | — |

Índices y panel de derivados:

| Índice | Valor | Cambio |
|---|---|---|
| Gold Futures | $3736.91 | +2.08% |
| U.S. Dollar Index | $105.030 | +0.22% |
| Bitcoin Dominance | 56.75% | −2.68% |
| Bitcoin Exchange Balance | 2.62M BTC | +13.23K |
| Fear & Greed Index | 12 | Extreme Fear |
| AVG RSI | 49.31 | NEUTRAL |
| Altcoin Season Index | 72 | NEUTRAL |
| Open Interest (derivados) | $106.08B | −0.06% |
| Futures Volume (24h) | $433.95B | +178.81% (artefacto) |
| 24h Liquidation | $2.81B | +1065.37% |
| Options Open Interest | $37.37B | +1104.94% (artefacto, null en frontmatter) |
| CME BTC Open Interest | $4.66B | −6.40% |

Funding del panel: Binance BTC/USDT (USDⓈ-M) 0.0075% · Binance BTC/USD (Token-M) 0.0100% · Bybit BTC/USDT (Token-M) 0.0033% · OKX BTC/USDT (USDⓈ-M) 0.0100%.

Long/Short del panel: Binance BTC/USDT Top Trader Long/Short (Positions) 2.12 (−7.16%) · Binance BTC/USDT Top Trader Long/Short (Accounts) 5.19 (+46.87%) · OKX BTC Longs/Shorts (Accounts) 4.06 (+36.70%) · Binance BTC/USDT Longs/Shorts (Accounts) 4.41 (+44.43%).

Top 20 por Open Interest:

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $53970 | -8.89% | 0.0085% | $206.71B | +328.15% | $1.09T | $42.15B | +2.83% | -1.36% | $1.76B |
| 2 | ETH | $1639.84 | -1.28% | 0.0091% | $80.18B | +231.42% | $200.09B | $20.43B | +1.48% | +3.13% | $521.74M |
| 3 | SOL | $69.45 | -3.31% | 0.0059% | $14.41B | +270.20% | $40.99B | $3.95B | +1.46% | +0.80% | $76.23M |
| 4 | HYPE | $65.162 | -0.94% | 0.0068% | $5.58B | +247.85% | $16.56B | $2.60B | +0.43% | -3.44% | $21.68M |
| 5 | ZEC | $941.9 | +20.63% | -0.0003% | $14.22B | +207.22% | $16.03B | $1.99B | +2.19% | +21.32% | $62.03M |
| 6 | XRP | $0.8717 | -6.73% | 0.0048% | $4.30B | +236.29% | $55.24B | $1.61B | +2.35% | -1.94% | $34.93M |
| 7 | XAU | $3743.95 | +2.09% | 0.0000% | $6.58B | +51.89% | - | $1.38B | -2.89% | +2.98% | $9.90M |
| 8 | ANT | $121 | +8.00% | -0.0194% | $3.25B | +34.31% | $437.97B | $1.24B | -1.02% | +8.59% | $5.33M |
| 9 | NVDA | $150.94 | -0.63% | 0.0038% | $3.49B | +35.62% | $3.64T | $1.14B | +1.11% | +2.82% | $5.87M |
| 10 | SOXL | $47.86 | +14.03% | 0.0009% | $14.15B | +37.93% | $7.03B | $989.41M | +1.04% | -9.36% | $15.25M |
| 11 | BNB | $522.88 | -7.16% | 0.0043% | $1.56B | +300.55% | $68.53B | $914.04M | +1.33% | +2.19% | $9.38M |
| 12 | SPCX | $138.96 | -0.21% | 0.0001% | $871.85M | +28.50% | $1.88T | $897.58M | -0.80% | -3.51% | $983.73K |
| 13 | NEAR | $3.47 | +5.69% | 0.0079% | $2.80B | +183.84% | $4.57B | $806.52M | +6.12% | +3.50% | $13.63M |
| 14 | DOGE | $0.05711 | -2.43% | 0.0070% | $1.95B | +153.46% | $8.95B | $767.43M | +2.52% | +0.74% | $9.83M |
| 15 | GOOGL | $292.29 | +0.22% | 0.0116% | $543.11M | +20.91% | $3.54T | $656.23M | -0.21% | -2.76% | $357.91K |
| 16 | SP500 | $7408.3 | +0.12% | -0.0012% | $687.69M | +155.08% | - | $643.05M | +0.23% | +28.25% | $4.85K |
| 17 | XAUT | $3719.78 | +1.88% | 0.0035% | $327.26M | +41.70% | $2.79B | $594.39M | -0.68% | +9.75% | $596.06K |
| 18 | MU | $770.58 | +7.11% | 0.0016% | $1.92B | +8.61% | $863.80B | $576.32M | +0.06% | +0.35% | $2.06M |
| 19 | SKHYNIX | $1065.31 | +9.48% | 0.0478% | $4.31B | +24.72% | - | $506.82M | +5.90% | +13.95% | $6.29M |
| 20 | SNDK | $105.11 | +18.06% | 0.0009% | $5.08B | +31.47% | $115.11B | $493.02M | +0.66% | +8.00% | $19.41M |

Top Gainers (5m): EVAA $13.3584 +35.48% · ANSEM $0.0199 +21.95% · GRIFFAIN $0.010157 +12.05% · OPG $0.1471 +10.25% · BLESS $0.013027 +8.92%.
OI Change 5m: MEMECOIN $35.36K +26.20% · QBTS $208.98K +25.95% · KOR $384.88K +25.40% · BDX $181.28K +22.03% · EVAA $297.82M +19.41%.
RSI (4h) top: QNTX $55.9 → 90.33 · FHE $0.02176 → 88.54 · ZS $304.59 → 87.35 · IBM $275.62 → 85.29 · CRWD $272.83 → 84.70.

### ETF Net Inflow (BTC) — 10 filas completas

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-03 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-12-02 | 0 | +3.71K | -283.23 | 0 | -108.94 | 0 | 0 | 0 | 0 | 0 | -132.40 | 0 | +3.19K |
| 2026-12-01 | +703.18 | -6.69K | +352.43 | 0 | -302.08 | 0 | 0 | 0 | 0 | 0 | +568.92 | +87.27 | -5.28K |
| 2026-11-30 | 0 | -6.84K | 0 | -225.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7.06K |
| 2026-11-27 | -379.89 | -5.40K | -343.55 | -94.15 | -203.16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6.43K |
| 2026-11-25 | -232.44 | -5.51K | -108.69 | -249.16 | -304.34 | 0 | -162.20 | 0 | 0 | 0 | -1.00K | 0 | -7.58K |
| 2026-11-24 | 0 | -2.86K | -718.48 | -258.00 | -168.19 | 0 | 0 | 0 | +112.67 | 0 | +65.32 | +50.62 | -3.78K |
| 2026-11-23 | 0 | -8.32K | +217.19 | 0 | -205.76 | 0 | 0 | 0 | 0 | 0 | -997.76 | 0 | -9.30K |
| 2026-11-20 | -529.38 | -8.79K | -1.17K | 0 | -112.98 | 0 | 0 | 0 | -27.44 | 0 | -208.20 | +37.12 | -10.80K |
| 2026-11-19 | -220.51 | -8.58K | -728.14 | -496.53 | 0 | 0 | 0 | 0 | 0 | +4.76 | 0 | +786.84 | -9.24K |
| Acumulado desde 2024-01-11 | -456.22K | +795.20K | +182.84K | +33.49K | +39.87K | +5.00K | +13.19K | +9.54K | +5.51K | +2.16K | +35.89K | +11.70K | +678.18K |
| Total | -456.88K | +745.92K | +180.06K | +32.17K | +38.46K | +5.00K | +13.03K | +9.54K | +5.60K | +2.16K | +34.18K | +12.67K | +621.91K |

La fila 2026-12-03 tiene todos los fondos en `-` o 0: es **fila sin publicar**, no flujo cero (`etf_fila_hoy_publicada: false`). El último día con al menos un fondo distinto de 0 es 2026-12-02.

## A2 · Volumen

- URL: https://www.coinglass.com/volume
- Captura: 2026-12-03T21:37:11Z (sitio 18:37)

| Métrica | Valor | Cambio 24h |
|---|---|---|
| Futures Volume | $433.94B | +178.81% (no citable) |
| Spot Volume | $47.36B | +41.86% |
| BTC Futures Volume | $206.73B | +328.18% (no citable) — 47.64% del volumen de futuros |
| BTC Spot Volume | $23.31B | +445.83% (no citable) — 49.22% del volumen spot |

El cambio 24 h del Spot Volume agregado (+41.86%) está por debajo de ±100% y sí es citable. Los de BTC futuros y BTC spot lo superan y no.

Ranking de futuros 24h: BTC 206.73B (47.64%) · ETH 80.18B (18.48%) · SOL 14.40B (3.32%) · ZEC 14.22B (3.28%) · SOXL 14.15B (3.26%) · XAU 6.58B (1.52%) · HYPE 5.58B (1.29%) · SNDK 5.09B (1.17%) · SKHYNIX 4.31B (0.99%) · XRP 4.30B (0.99%).

Crypto Volume Gainers (30d): ANT +33199.20% · IVV +5228.80% · FIGHT +4683.66% · USD1 +3165.33% · IGV +2915.01% · NVDL +2423.85% · PIEVERSE +2025.41% · MMT +1830.10% · LISTA +1408.75% · MEME +1274.12%.

## A3 · Open Interest BTC

- URL: https://www.coinglass.com/open-interest/BTC
- Captura: 2026-12-03T21:37:32Z (sitio 18:37)

| Exchange | OI (BTC) | OI (USD) | Share | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|
| Total | 780.80K BTC | $42.12B | 100.00% | +0.06% | -0.41% | -0.03% | +8.16% | 4.91 | 3.86% |
| 1 Binance | 168.76K | $9.10B | 21.60% | -0.02% | +0.23% | +0.26% | +12.58% | -- | 0.83% |
| 2 MEXC | 100.28K | $5.40B | 12.83% | -0.22% | -0.85% | -1.74% | +0.19% | -- | 0.50% |
| 3 Bybit | 87.10K | $4.69B | 11.14% | -0.18% | -2.24% | +1.05% | +4.75% | -- | 0.43% |
| 4 CME Institutional | 86.45K | $4.66B | 11.07% | 0.00% | 0.00% | 0.00% | +2.86% | -- | 0.43% |
| 5 Gate | 68.39K | $3.69B | 8.75% | +0.08% | -0.55% | +1.60% | +3.66% | -- | 0.34% |
| 6 OKX | 52.60K | $2.83B | 6.73% | +0.27% | -2.11% | -1.14% | +12.58% | -- | 0.26% |
| 7 Hyperliquid On-chain | 47.80K | $2.58B | 6.12% | +0.71% | +5.33% | +1.12% | +35.57% | -- | 0.24% |
| 8 Deribit Coin-margined | 31.93K | $1.73B | 4.10% | -0.19% | -3.59% | +2.57% | +23.42% | -- | 0.16% |
| 9 WhiteBIT | 24.12K | $1.30B | 3.08% | -0.11% | +0.10% | +0.37% | +12.50% | -- | 0.12% |
| 10 Bitget | 23.76K | $1.28B | 3.03% | +0.03% | -0.26% | +0.46% | -0.94% | -- | 0.12% |
| 11 BingX | 19.25K | $1.04B | 2.46% | +2.84% | -3.03% | -7.07% | +36.91% | -- | 0.10% |
| 12 Hotcoin | 11.50K | $620.05M | 1.47% | 0.00% | +7.02% | -0.28% | +24.87% | -- | 0.06% |
| 13 KuCoin | 11.42K | $616.05M | 1.46% | +0.30% | -0.78% | -1.26% | -2.87% | -- | 0.06% |
| 14 Crypto.com | 11.34K | $616.00M | 1.46% | +0.01% | -0.14% | +0.21% | +1.53% | -- | 0.06% |
| 15 Bitfinex | 8.89K | $480.61M | 1.14% | -0.04% | -0.06% | -0.11% | -0.23% | -- | 0.04% |
| 16 Bitunix | 7.30K | $393.82M | 0.93% | -2.05% | +1.08% | +3.41% | -17.43% | -- | 0.04% |
| 17 Aster On-chain | 6.28K | $338.31M | 0.80% | -0.01% | -1.32% | -0.26% | +1.27% | -- | 0.03% |
| 18 HTX | 5.28K | $284.90M | 0.67% | +0.12% | -5.56% | -9.21% | -12.39% | -- | 0.03% |
| 19 Lighter On-chain | 3.70K | $199.44M | 0.47% | -0.04% | -2.32% | +2.35% | -10.49% | -- | 0.02% |
| 20 Kraken | 2.37K | $127.79M | 0.30% | +0.31% | +1.32% | +4.31% | +7.67% | -- | 0.01% |
| 21 LBank | 2.20K | $118.62M | 0.28% | -0.28% | -3.08% | -0.31% | -21.77% | -- | 0.01% |
| 22 dYdX On-chain | 167.73 BTC | $9.04M | 0.02% | -0.00% | -0.02% | -0.48% | -14.55% | -- | <0.01% |

Las columnas de cambio de esta tabla están en **monedas**, no en USD. Por eso el +8.16% de 24 h en monedas convive con el −1.36% en USD de A1: con el precio cayendo ~9%, entraron más contratos y el notional igual se achicó un poco. `oi_btc_24h_pct` del frontmatter es el valor en USD (A1).

## A4 · Funding Rate

- URL: https://www.coinglass.com/FundingRate
- Captura: 2026-12-03T21:38:08Z (sitio 18:38)

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0.0077% | 0.0100% | 0.0036% | 0.0083% | 0.0075% | 0.0100% | 0.0100% | 0.0074% | 0.0087% | 0.0100% | 0.0077% | - |
| ETH | 0.0100% | 0.0049% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0099% | 0.0100% | 0.0070% | 0.0007% | 0.0100% | - |
| SOL | 0.0100% | 0.0050% | 0.0100% | 0.0043% | 0.0100% | 0.0100% | -0.0012% | 0.0100% | 0.0048% | -0.0176% | 0.0100% | - |
| HYPE | 0.0050% * | 0.0042% | 0.0049% | 0.0050% * | 0.0050% * | 0.0050% * | 0.0050% * | 0.0050% | 0.0014% * | 0.0050% * | 0.0050% * | - |
| ZEC | 0.0024% | -0.0066% | -0.0030% | -0.0044% | 0.0026% | 0.0029% | -0.0067% | 0.0030% | 0.0010% | 0.0100% | 0.0024% | - |
| XRP | 0.0024% | 0.0015% | 0.0039% | 0.0100% | 0.0023% | 0.0042% | 0.0065% | 0.0072% | 0.0042% | 0.0026% | 0.0024% | - |
| XAU | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | - | 0.0000% | 0.0001% | 0.0000% | - | - | - |
| ANT | -0.0344% | - | -0.0356% | -0.0044% | - | - | 0.0000% | - | -0.0071% | - | - | -0.0023% * |
| NVDA | 0.0045% | 0.0036% | 0.0000% | 0.0341% | - | - | 0.0000% | 0.0043% | 0.0066% | - | 0.0046% | 0.0028% * |
| SOXL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0012% | 0.0000% | - | 0.0000% | 0.0006% * |
| BNB | 0.0000% | 0.0021% | 0.0025% | -0.0083% | 0.0000% | 0.0100% | 0.0100% | 0.0000% | 0.0100% | -0.0027% | 0.0000% | - |
| SPCX | -0.0014% | 0.0000% | 0.0000% | 0.0000% | -0.0011% | - | 0.0000% | -0.0005% | 0.0000% | - | - | -0.0005% * |
| NEAR | 0.0069% | 0.0100% | 0.0100% | 0.0100% | 0.0067% | 0.0100% | 0.0028% | 0.0066% | 0.0100% | 0.0100% | - | - |
| DOGE | 0.0080% | 0.0013% | 0.0072% | 0.0100% | 0.0078% | 0.0077% | 0.0071% | 0.0077% | 0.0069% | 0.0100% | 0.0080% | - |
| GOOGL | 0.0282% | 0.0068% | 0.0000% | 0.0131% | 0.0283% | - | 0.0075% | 0.0281% | 0.0258% | - | 0.0283% | 0.0006% * |
| SP500 | - | - | - | - | - | - | - | - | 0.0000% | - | - | -0.0012% * |
| XAUT | 0.0050% * | - | 0.0050% * | -0.0044% * | 0.0050% * | - | 0.0000% | 0.0050% | 0.0050% * | 0.0050% * | - | - |
| MU | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0016% | 0.0000% | - | - | 0.0006% * |
| SKHYNIX | 0.0306% * | 0.1324% | 0.1689% | 0.0557% * | 0.0295% * | - | 0.0329% * | 0.0015% | 0.0695% * | - | 0.0302% * | - |
| SNDK | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0005% | 0.0000% | - | - | 0.0006% * |

Columnas adicionales del panel (Token-margined): BTC Predicted Binance 0.0100% · OKX 0.0100% · Bybit 0.0100% · Hotcoin 0.0068%.

## A5 · Long/Short Ratio

- URL: https://www.coinglass.com/LongShortRatio
- Captura: 2026-12-03T21:38:27Z (sitio 18:38)

Paneles de cabecera (tres venues):

| Venue | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| Panel 1 | 4.41 (Extremely Bullish) | 5.19 (Extremely Bullish) | 2.12 (Bullish) | Extremely Bearish |
| Panel 2 | 3.99 (Extremely Bullish) | 0.69 (Extremely Bearish) | 1.40 (Bullish) | Extremely Bullish |
| Panel 3 | 3.46 (Extremely Bullish) | 3.52 (Extremely Bullish) | 0.97 (Neutral) | Extremely Bearish |

Las etiquetas `Smart Money Sentiment`, `Whale bias` y `Extremely Bullish/Bearish` se transcriben pero son **etiqueta del sitio, contradictoria entre paneles: no citable como dirección**. Lo citable son los ratios numéricos.

Ranking por activo (armado con divs, no es `<table>`; leído con `__txt`):

| # | Activo | Precio | 24h% | Long/Short (5m) | Long% | Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $53606.8 | -9.39% | 0.7334 | 42.31% | 57.69% | Extremely Bearish | 4.41 | Extremely Bullish | 3.99 | Extremely Bearish |
| 2 | ETH | $1636.11 | -1.40% | 0.9936 | 49.84% | 50.16% | Extremely Bearish | 2.40 | Bullish | 3.77 | Extremely Bearish |
| 3 | SOL | $69.25 | -3.51% | 1.07 | 51.69% | 48.31% | Extremely Bearish | 3.75 | Extremely Bearish | 3.06 | Extremely Bearish |
| 4 | HYPE | $64.912 | -1.01% | 0.7989 | 44.41% | 55.59% | Extremely Bullish | 1.55 | Neutral | 2.28 | Extremely Bearish |
| 5 | ZEC | $931.59 | +19.46% | 0.5468 | 35.35% | 64.65% | Extremely Bullish | 0.65 | Extremely Bullish | 0.54 | - |
| 6 | XRP | $0.8691 | -6.95% | 0.9399 | 48.45% | 51.55% | Extremely Bearish | 2.77 | Extremely Bullish | 3.29 | Extremely Bearish |
| 7 | XAU | $3741.7 | +2.03% | 0.5567 | 35.76% | 64.24% | Extremely Bearish | 1.64 | Extremely Bearish | 2.63 | - |
| 8 | ANT | $121.17 | +7.93% | 2.1878 | 68.63% | 31.37% | Bullish | 0.23 | - | - | - |
| 9 | NVDA | $150.87 | -0.68% | 0.8195 | 45.04% | 54.96% | Extremely Bearish | 5.64 | Extremely Bearish | 5.72 | - |
| 10 | SOXL | $47.8 | +13.94% | 1.3425 | 57.31% | 42.69% | Extremely Bullish | 1.07 | Bearish | 1.41 | - |
| 11 | BNB | $521.47 | -7.30% | 0.9257 | 48.07% | 51.93% | Extremely Bearish | 2.79 | Neutral | 1.70 | - |
| 12 | SPCX | $138.92 | -0.15% | 0.4975 | 33.22% | 66.78% | Extremely Bearish | 3.04 | Bullish | 3.09 | - |
| 13 | NEAR | $3.46 | +5.07% | 0.7674 | 43.42% | 56.58% | Extremely Bullish | 1.55 | Bullish | 2.20 | - |
| 14 | DOGE | $0.05693 | -2.62% | 1.134 | 53.14% | 46.86% | Extremely Bearish | 2.57 | Extremely Bearish | 2.85 | Extremely Bearish |
| 15 | GOOGL | $292.39 | +0.26% | 1.4728 | 59.56% | 40.44% | Extremely Bearish | 4.16 | Neutral | 5.48 | - |
| 16 | XAUT | $3717.38 | +1.82% | 0.2442 | 19.63% | 80.37% | Extremely Bullish | 1.45 | - | - | - |
| 17 | MU | $769.85 | +6.99% | 0.926 | 48.08% | 51.92% | Bullish | 1.56 | Bullish | 1.28 | - |
| 18 | SKHYNIX | $1063.77 | +9.37% | 0.5477 | 35.39% | 64.61% | Bullish | 0.48 | Neutral | 0.68 | - |
| 19 | SNDK | $104.91 | +17.83% | 0.9627 | 49.05% | 50.95% | Extremely Bullish | 0.91 | Bullish | 1.05 | - |
| 20 | CL | $84.46 | -3.61% | 1.5615 | 60.96% | 39.04% | Bearish | 1.83 | Extremely Bearish | 1.59 | - |

El ranking tiene 14 páginas; se transcriben las 20 primeras filas (página 1), como pide el método.

## A6 · Fear & Greed

- URL: https://www.coinglass.com/pro/i/FearGreedIndex
- Captura: 2026-12-03T21:38:44Z (sitio 18:38)

Distribución histórica de regímenes:

| Régimen | Días | % de la historia |
|---|---|---|
| Extreme Fear | 433 | 13.51% |
| Fear | 1012 | 31.58% |
| Neutral | 821 | 25.62% |
| Greed | 790 | 24.65% |
| Extreme Greed | 149 | 4.65% |

Total 3,205 días. El valor actual del índice no está en el DOM de esta página; se toma de A1: **12 (Extreme Fear)**.

## A7 · Coinbase Premium

- URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index
- Captura: 2026-12-03T21:39:07Z (sitio 18:39)

| Métrica | Valor | Cambio |
|---|---|---|
| Current Premium | -0.20% | +0.01% |
| 30D Average | -0.13% | -0.01% |
| 1-Year Average | -0.07% | -0.07% |
| 1-Year Percentile | 23.01% | — |
| Z-Score (1Y) | -0.81 (Normal) | — |
| Negative Streak | 71 días | desde 2026-09-22 |

Distribución histórica del premium: Negative 37.50% (375 días) · Near-Zero 44.50% (445 días) · Positive 18.00% (180 días).

Historical Premium Extremes (20 filas):

| Fecha | Premium | Precio BTC | Retorno 30D |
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
| 2026-11-01 | -0.20% | $77,423.98 | -23.10% |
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

El premium de hoy (−0.20%) iguala el décimo extremo del registro. Las lecturas de noviembre 2026 (−0.23%, −0.22%, −0.18%) todavía no tienen retorno 30D calculado.

## Verificaciones aritméticas y cruzadas

- Suma de OI en USD por exchange (A3): $42.105B vs total declarado $42.12B → desvío 0.035%. **Pasa** (tolerancia 0.5%).
- Suma de cuotas % de exchange (A3): 99.91% vs 100% → desvío 0.09 puntos. **Pasa** (tolerancia 1 punto).
- Volumen de futuros 24h: A1 $433.95B vs A2 $433.94B → desvío 0.002%. **Pasa**.
- OI de BTC: A1 $42.15B vs A3 $42.12B → desvío 0.07%. **Pasa**.
- Liquidaciones 24h: A1 $2,805,445,693 vs C1 $2.80B → desvío ~0.2%. **Pasa**.
- Concentración en un solo venue (>±30% en 24 h, monedas): BingX +36.91%, Hyperliquid On-chain +35.57%. Registrado como concentración, no como error.
