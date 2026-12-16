---
schema: 3
doc: mercado
fecha: 2026-12-16
captura_utc_inicio: 2026-12-16T21:35:47Z
captura_utc_fin: 2026-12-16T21:38:06Z
btc_precio: 43966.1
viewport: 1600x1200
btc_24h_pct: -2.96
btc_funding_pct: 0.0083
btc_dominance_pct: 54.39
fear_greed: 7
avg_rsi: 45.53
altcoin_season_index: 68
vol_futuros_24h: 188157537737
vol_spot_24h: 17490000000
vol_btc_futuros_24h: 75860000000
vol_btc_spot_24h: 6670000000
oi_total: 91639270360
oi_total_24h_pct: +0.60
oi_btc_total: 35630000000
oi_btc_24h_pct: +2.27
oi_venue_anomalo: dYdX On-chain
oi_venue_anomalo_pct: +40.19
options_oi: null
options_oi_24h_pct: null
long_short_global: 49.78
coinbase_premium_pct: -0.15
coinbase_premium_30d_pct: -0.12
coinbase_premium_zscore: -0.94
coinbase_premium_percentil_1y: 19.73
coinbase_racha_negativa_dias: 84
etf_ultimo_dia: 2026-12-15
etf_flujo_ultimo_dia_btc: -5490
etf_fondo_mayor_salida: IBIT
etf_fondo_mayor_salida_btc: -3080
etf_dias_negativos_ultimos_10: 6
etf_fila_hoy_publicada: false
anomalias:
  - "Sesion de CoinGlass cerrada: la barra de navegacion muestra 'Login' y en C2 el campo 'Liquidated in 24h' devuelve 'Sign in'. Los campos que requieren sesion van null en el archivo de liquidaciones."
  - "Options Open Interest no aparece en la barra superior ni en el bloque de indices de A1: options_oi y options_oi_24h_pct van null. No se cita."
  - "Fila ETF del dia de hoy (2026-12-16) con todos los fondos en 0 o guion: fila sin publicar, no flujo cero. etf_fila_hoy_publicada=false y el ultimo dia publicado es 2026-12-15."
  - "La tabla ETF de A1 incluye una fila con dos fechas fusionadas ('2026-12-02 2024-01-11') seguida de una fila 'Total': son las filas acumuladas historicas del panel, no un dia de flujo. Se transcriben pero no se cuentan como dia."
  - "Concentracion en un solo venue: dYdX On-chain reporta OI 24h +40.19% sobre un OI absoluto de 8.29M USD (0.02% del total BTC). Registrado como concentracion en un solo venue, no como error. No citable como evidencia."
  - "oi_btc_24h_pct: A1 reporta +2.27% (denominado en USD) y A3 +5.36% (denominado en monedas, columna 'OI (Coins) 24h'). Son magnitudes distintas por denominacion; se registran ambas y el frontmatter usa la de A1."
  - "La tabla de cuotas de A3 suma 99.88% (22 venues): 0.12 puntos por debajo de 100, dentro de tolerancia."
# --- Cambios de schema 2 -> 3 ---
# cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D media ~150 dias);
# cvd_15m_* ahora tiene ventana explicita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*,
# libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h,
# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra
# oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan
# las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter
# estan en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Mercado — 2026-12-16

- **Fecha:** 2026-12-16 (America/New_York al inicio de la captura)
- **Hora local de captura:** 18:35–18:38 (UTC-3)
- **Ventana UTC:** 2026-12-16T21:35:47Z / 2026-12-16T21:38:06Z
- **Método:** extracción por JavaScript sobre el DOM del navegador integrado. Sin captura de pantalla, sin OCR, sin llamadas a la API interna.
- **Viewport:** 1600×1200
- **Anomalías:** 7 (ver frontmatter). La más relevante: la sesión de CoinGlass está cerrada, por lo que "Liquidated in 24h" no se pudo leer. Options OI no está en el DOM.

## Para el War Room

- **BTC 43.966 USD, −2,96% en 24 h.** Dominancia en 54,39% (−0,60% en el día).
- **ETF spot de BTC: el último día publicado es el 15-dic con −5.490 BTC de salida neta.** La fila del 16-dic todavía no se publicó (todos los fondos en cero), así que no es flujo cero. De los últimos 10 días de tabla, **9 están publicados y 6 son negativos**. El fondo que más drena es **IBIT, con −3.080 BTC el 15-dic**, y arrastra −1.620 el 11-dic y −3.230 el 14-dic: tres de los últimos cuatro días hábiles.
- **Coinbase Premium en −0,15%, percentil 19,73% del último año, Z-score −0,94, y 84 días consecutivos en negativo desde el 22-sep.** Como proxy de demanda institucional estadounidense, lleva casi tres meses sin un solo día de prima positiva.
- **Altcoin Season Index en 68 (Neutral)** con la dominancia de BTC cediendo: dinero rotando hacia alts dentro de un mercado que cae en conjunto.
- **Fear & Greed en 7 (Extreme Fear).** El régimen "Extreme Fear" ocupa solo 446 de 3.218 días de historia del índice (13,86%): es el régimen más raro después de "Extreme Greed".
- **Acciones y semis en la tabla de OI (variación 24 h):** SOXL +19,86%, SNDK +13,41%, MU +8,15%, NVDA +3,72%, GOOGL +1,43%, SPCX −1,13%. MSTR, COIN, CRCL, BMNR, IREN, CRWV y SKHYNIX no entran al top 20 por OI hoy (MSTR y SKHYNIX sí aparecen en el heatmap de liquidaciones, sin cifra legible).
- Lectura de contraste: los semis suben con fuerza mientras BTC cae casi 3% — la correlación cripto/semis no está actuando hoy.

## Síntesis de mercado

- El cuadro es de **salida institucional estadounidense sostenida**: ETF negativos 6 de 9 días publicados y una racha de 84 días de Coinbase Premium negativo. Las dos series apuntan igual y son independientes entre sí.
- Pero **el sentimiento ya está en el extremo**: Fear & Greed 7 es el 13,86% más raro de la historia del índice. Dato de posicionamiento, no de dirección.
- **Contradicción abierta:** el funding de BTC sigue positivo (0,0083% agregado; 0,0073% en Binance predicho) con precio cayendo 3%. Los largos pagan por sostener posición en una caída: no es capitulación de apalancamiento, es terquedad.
- **Segunda contradicción:** el OI total sube +0,60% en 24 h y el de BTC +2,27% con el precio cayendo. Se está abriendo posición nueva contra la caída, no cerrando.
- El volumen de futuros cae −4,38% y el spot −11,10%: la caída se da con **menos participación, no con más**. Eso resta convicción al movimiento.
- Long/Short global en 49,78/50,22 — prácticamente neutro, sin señal.
- **Advertencia de dato (1):** Options OI no está disponible; no se puede cruzar el posicionamiento de opciones hoy.
- **Advertencia de dato (2):** la sesión de CoinGlass está cerrada. El reparto de liquidados en 24 h por lado (C2) no se pudo leer. Conviene reiniciar sesión antes de la próxima corrida.
- **Advertencia de dato (3):** dYdX On-chain con +40,19% de OI en 24 h es concentración en un solo venue sobre 8,29M USD. No es evidencia de nada a escala de mercado.
- Lo que NO se puede afirmar con estos datos: que la salida de ETF esté acelerando. El 16-dic no está publicado y el 15-dic (−5.490) es menor que el 14-dic (−6.070) y que el 3-dic (−12.150).

## A1 · Panorama global

`https://www.coinglass.com/` · captura 2026-12-16T21:35:47Z

**Barra superior**

| Métrica | Valor | 24h |
|---|---|---|
| 24h Volume | $188,157,537,737 | −4.38% |
| Open Interest | $91,639,270,360 | +0.60% |
| 24h Liquidation | $514,472,910 | −28.84% |
| 24h Long/Short | 49.78% / 50.22% | — |

**Índices**

| Índice | Valor | Cambio |
|---|---|---|
| AVG RSI | 45.53 (NEUTRAL) | — |
| Altcoin Season Index | 68 (NEUTRAL) | — |
| Gold Futures | $3659.89 | −1.18% |
| U.S. Dollar Index | $106.280 | +0.85% |
| Bitcoin Dominance | 54.39% | −0.60% |
| Bitcoin Exchange Balance | 2.62M BTC | −7.97K |
| Fear & Greed Index | 7 (Extreme Fear) | — |
| Options Open Interest | no presente en el DOM | null |

**Top Gainers (5m)**: MOVR $0.2467 +62.90% · VRAX $0.002463 +26.57% · HEI $0.02231 +26.26% · GRVT $0.1351 +12.58% · SHAZ $27.91 +12.09%

**OI Change % (5m)**: MOVR $2.80M +113.85% · KIMCHI $64.00K +29.09% · HEI $694.62K +23.53%

**Top 20 por Open Interest**

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $43966.1 | -2.96% | 0.0083% | $75.86B | -6.35% | $883.61B | $35.63B | -0.04% | +2.27% | $244.54M |
| 2 | ETH | $1351.25 | -3.89% | -0.0001% | $33.27B | -4.20% | $165.11B | $17.87B | -0.49% | -1.49% | $124.27M |
| 3 | SOL | $54.06 | -3.01% | 0.0046% | $4.58B | -12.35% | $32.17B | $3.07B | +0.44% | -0.97% | $12.57M |
| 4 | HYPE | $62.491 | -1.80% | 0.0065% | $1.85B | -18.64% | $15.67B | $2.48B | -1.66% | -3.33% | $2.51M |
| 5 | ANT | $132.88 | +2.29% | -0.0124% | $2.76B | +0.16% | $440.84B | $1.60B | -1.01% | +1.59% | $2.71M |
| 6 | XAU | $3666.92 | -1.26% | -0.0001% | $4.01B | +6.55% | - | $1.50B | -0.50% | +3.80% | $5.21M |
| 7 | NVDA | $123.62 | +3.72% | 0.0051% | $3.00B | +38.98% | $2.96T | $1.47B | -0.76% | +2.94% | $4.79M |
| 8 | ZEC | $627.59 | -0.73% | 0.0100% | $3.99B | -21.64% | $10.68B | $1.34B | -1.67% | -0.95% | $7.22M |
| 9 | XRP | $0.728 | -3.66% | 0.0036% | $1.89B | -10.32% | $46.40B | $1.24B | -0.30% | -2.62% | $4.49M |
| 10 | SOXL | $36.49 | +19.86% | 0.0001% | $8.58B | +20.30% | $7.03B | $901.10M | +7.37% | +28.78% | $10.71M |
| 11 | BNB | $427.55 | -2.27% | 0.0057% | $567.77M | -23.90% | $56.14B | $817.96M | +0.40% | -0.68% | $1.59M |
| 12 | SPCX | $147.56 | -1.13% | 0.0009% | $700.13M | +13.26% | $2.00T | $617.13M | -1.28% | -1.91% | $1.13M |
| 13 | DOGE | $0.0435 | -3.18% | -0.0021% | $952.80M | -14.53% | $6.85B | $556.95M | -0.16% | +3.51% | $2.97M |
| 14 | XAUT | $3645.94 | -1.29% | 0.0040% | $233.23M | -7.62% | $2.73B | $545.46M | +0.25% | -3.24% | $107.45K |
| 15 | NEAR | $2.225 | -5.84% | 0.0057% | $742.81M | -21.29% | $2.92B | $534.07M | +0.06% | -12.42% | $3.65M |
| 16 | GOOGL | $266.88 | +1.43% | 0.0048% | $379.27M | +29.97% | $3.22T | $516.87M | -1.27% | +2.11% | $700.00K |
| 17 | MU | $809.93 | +8.15% | 0.0011% | $2.04B | +10.86% | $909.98B | $504.55M | -0.73% | +3.68% | $1.71M |
| 18 | SP500 | $6985.3 | +1.10% | 0.0005% | $502.03M | +5.90% | - | $466.23M | -0.60% | -0.96% | $13.45K |
| 19 | XAG | $42.52 | -0.93% | 0.0031% | $1.19B | -4.38% | - | $408.57M | -0.21% | +1.26% | $2.09M |
| 20 | XYZ100 | $26269 | +1.94% | 0.0003% | $503.71M | +35.83% | - | $402.05M | -1.37% | -4.95% | $0 |

**ETF spot de Bitcoin — flujo neto en BTC (10 filas completas, tal como las sirve el panel)**

| Time(UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-16 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-12-15 | 0 | -3.08K | -2.44K | - | 0 | 0 | +28.44 | 0 | 0 | 0 | 0 | 0 | -5.49K |
| 2026-12-14 | -1.01K | -3.23K | -2.43K | - | -69.36 | 0 | 0 | 0 | 0 | 0 | +781.92 | -117.71 | -6.07K |
| 2026-12-11 | 0 | -1.62K | -2.59K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -4.20K |
| 2026-12-10 | -620.98 | +809.46 | -817.40 | 0 | -172.61 | 0 | -73.41 | +93.25 | +109.12 | +15.87 | 0 | -152.77 | -809.47 |
| 2026-12-09 | 0 | +1.29K | +2.75K | 0 | -131.06 | 0 | -73.99 | 0 | 0 | 0 | -88.78 | 0 | +3.74K |
| 2026-12-08 | -232.09 | +2.87K | +6.29K | 0 | -37.98 | 0 | 0 | 0 | 0 | 0 | -65.41 | 0 | +8.82K |
| 2026-12-07 | 0 | -2.58K | +7.34K | +646.50 | 0 | - | +73.27 | 0 | 0 | 0 | 0 | -866.31 | +4.61K |
| 2026-12-04 | -213.91 | -10.00K | 0 | +126.83 | -198.77 | 0 | 0 | 0 | 0 | 0 | +81.40 | +66.26 | -10.14K |
| 2026-12-03 | -1.01K | -7.14K | -3.46K | -81.49 | -302.21 | 0 | 0 | 0 | -50.93 | 0 | -188.45 | +76.40 | -12.15K |
| 2026-12-02 2024-01-11 (fila acumulada) | -456.88K | +745.92K | +180.06K | +32.17K | +38.46K | +5.00K | +13.03K | +9.54K | +5.60K | +2.16K | +34.18K | +12.67K | +621.91K |
| Total (fila acumulada) | -459.96K | +723.23K | +184.71K | +32.86K | +37.55K | +5.00K | +12.99K | +9.64K | +5.66K | +2.18K | +34.70K | +11.67K | +600.22K |

Nota: las dos últimas filas son los acumulados históricos del panel, no días de flujo. La fila del 2026-12-16 tiene todos los fondos en 0 o guion: **fila sin publicar**.

## A2 · Volumen

`https://www.coinglass.com/volume` · captura 2026-12-16T21:36:25Z

| Métrica | Valor | 24h% |
|---|---|---|
| Futures Volume | $188.16B | -4.38% |
| Spot Volume | $17.49B | -11.10% |
| BTC Futures Volume | $75.86B (40.32% del total de futuros) | -6.35% |
| BTC Spot Volume | $6.67B (38.11% del total spot) | -8.17% |

El cambio 24 h del Spot Volume (−11,10%) está dentro de ±100%: es citable esta vez.

**Ranking de volumen de futuros 24h**

| # | Símbolo | Volumen | Cuota |
|---|---|---|---|
| 1 | BTC | 75.86B | 40.32% |
| 2 | ETH | 33.27B | 17.68% |
| 3 | SOXL | 8.58B | 4.56% |
| 4 | SOL | 4.58B | 2.44% |
| 5 | XAU | 4.01B | 2.13% |
| 6 | ZEC | 3.99B | 2.12% |
| 7 | SNDK | 3.24B | 1.72% |
| 8 | NVDA | 3.00B | 1.60% |
| 9 | ANT | 2.76B | 1.47% |
| 10 | SOXS | 2.19B | 1.16% |

**Crypto Volume Gainers (30d)**: ANTX +90815.03% · ANT +9542.75% · FIGHT +8055.25% · CCJ +5020.84% · EDEN +4755.94% · POWER +3592.95% · IGV +3063.80% · MMT +2568.34% · ZETA +2547.78% · USD1 +2247.93%

## A3 · Open Interest BTC

`https://www.coinglass.com/open-interest/BTC` · captura 2026-12-16T21:36:42Z

| Exchange | OI (BTC) | OI (USD) | Share | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|
| Total | 810.00K BTC | $35.63B | 100.00% | +0.18% | -0.20% | +0.16% | +5.36% | 2.13 | 4.03% |
| 1 Binance | 166.87K | $7.33B | 20.57% | +0.07% | -0.41% | -1.08% | +3.97% | -- | 0.83% |
| 2 CME Institutional | 107.44K | $4.72B | 13.25% | 0.00% | 0.00% | 0.00% | +7.61% | -- | 0.53% |
| 3 MEXC | 87.38K | $3.84B | 10.77% | +0.04% | -0.12% | +1.07% | -0.68% | -- | 0.43% |
| 4 Bybit | 85.63K | $3.76B | 10.56% | +0.17% | +0.06% | -1.94% | +0.78% | -- | 0.43% |
| 5 Gate | 81.88K | $3.60B | 10.10% | +0.34% | +2.21% | +4.21% | +22.91% | -- | 0.41% |
| 6 Hyperliquid On-chain | 50.46K | $2.22B | 6.23% | +1.01% | -3.22% | +6.89% | +7.03% | -- | 0.25% |
| 7 OKX | 47.38K | $2.08B | 5.84% | -0.04% | -0.37% | -2.49% | +5.85% | -- | 0.24% |
| 8 Deribit Coin-margined | 38.61K | $1.70B | 4.77% | -0.07% | -0.48% | -2.99% | +4.24% | -- | 0.19% |
| 9 BingX | 26.27K | $1.15B | 3.23% | -0.09% | +3.09% | +4.75% | -0.28% | -- | 0.13% |
| 10 Bitget | 23.30K | $1.02B | 2.87% | +0.11% | -0.54% | -3.06% | -3.13% | -- | 0.12% |
| 11 WhiteBIT | 22.98K | $1.01B | 2.83% | +0.10% | -0.28% | -0.69% | +8.81% | -- | 0.11% |
| 12 KuCoin | 13.65K | $600.37M | 1.68% | +0.07% | -0.61% | -0.59% | +3.21% | -- | 0.07% |
| 13 Crypto.com | 11.19K | $493.00M | 1.38% | +0.01% | -0.05% | +0.07% | -0.08% | -- | 0.06% |
| 14 Hotcoin | 10.13K | $445.35M | 1.24% | 0.00% | -11.68% | -9.55% | +4.37% | -- | 0.05% |
| 15 Bitfinex | 9.91K | $436.18M | 1.22% | -0.01% | +0.18% | +0.15% | +1.24% | -- | 0.05% |
| 16 Bitunix | 9.36K | $411.24M | 1.15% | +0.06% | +0.70% | +7.92% | +22.33% | -- | 0.05% |
| 17 Aster On-chain | 5.84K | $256.86M | 0.72% | +0.25% | +0.21% | +0.86% | +1.49% | -- | 0.03% |
| 18 Lighter On-chain | 4.18K | $183.59M | 0.51% | +0.03% | +0.06% | -4.40% | +1.58% | -- | 0.02% |
| 19 Kraken | 3.24K | $142.22M | 0.39% | +0.55% | +0.62% | -0.71% | +6.59% | -- | 0.02% |
| 20 LBank | 3.19K | $140.07M | 0.39% | +0.79% | +0.19% | -0.08% | +11.46% | -- | 0.02% |
| 21 HTX | 1.35K | $59.42M | 0.16% | +32.60% | +0.42% | -0.48% | +2.97% | -- | <0.01% |
| 22 dYdX On-chain | 188.84 | $8.29M | 0.02% | +3.58% | +38.22% | +38.76% | +40.19% | -- | <0.01% |

**Verificaciones:** suma de OI por exchange = $35.61B vs total declarado $35.63B (0,06%, dentro de 0,5%) ✓ · suma de cuotas = 99,88% (0,12 pt de 100) ✓ · OI BTC de A1 ($35.63B) vs A3 ($35.62B en la cabecera) = 0,03% ✓ · **concentración en un solo venue:** dYdX On-chain +40,19% en 24 h.

## A4 · Funding Rate

`https://www.coinglass.com/FundingRate` · captura 2026-12-16T21:37:09Z

| Símbolo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC (predicho) | 0.0073% | 0.0093% | 0.0056% | 0.0100% | 0.0075% | 0.0096% | 0.0097% | 0.0088% | 0.0019% | 0.0086% | 0.0073% | - |
| ETH | 0.0004% | -0.0021% | -0.0005% | -0.0008% | 0.0003% | 0.0002% | -0.0041% | 0.0005% | -0.0021% | -0.0075% | 0.0004% | - |
| SOL | 0.0033% | 0.0051% | 0.0002% | 0.0044% | 0.0034% | 0.0079% | 0.0081% | 0.0043% | 0.0077% | -0.0026% | 0.0034% | - |
| HYPE | 0.0050%* | 0.0065% | -0.0028% | 0.0050%* | 0.0050%* | 0.0050%* | 0.0019%* | 0.0050% | 0.0050%* | 0.0050%* | 0.0050%* | - |
| ANT | -0.0248% | - | -0.0169% | 0.0000% | - | - | 0.0000% | - | 0.0000% | - | - | 0.0001%* |
| XAU | 0.0002%* | 0.0000% | 0.0000% | - | 0.0003%* | - | 0.0000% | 0.0004% | 0.0000% | - | - | - |
| NVDA | 0.0101% | 0.0014% | 0.0077% | 0.0791% | - | - | 0.0028% | 0.0032% | 0.0000% | - | 0.0101% | 0.0021%* |
| ZEC | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | - |
| XRP | 0.0065% | 0.0040% | 0.0027% | 0.0077% | 0.0065% | 0.0067% | 0.0073% | 0.0121% | 0.0057% | -0.0170% | 0.0065% | - |
| SOXL | 0.0000% | 0.0000% | 0.0000% | 0.0179% | 0.0000% | - | 0.0000% | 0.0013% | 0.0000% | - | 0.0000% | 0.0020%* |
| BNB | 0.0000% | 0.0076% | 0.0030% | 0.0100% | 0.0000% | 0.0100% | 0.0100% | -0.0019% | 0.0100% | 0.0093% | 0.0000% | - |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0002% | 0.0000% | - | - | 0.0006%* |
| DOGE | 0.0056% | -0.0001% | -0.0087% | -0.0053% | 0.0056% | 0.0057% | -0.0024% | 0.0053% | -0.0016% | -0.0509% | 0.0056% | - |
| XAUT | 0.0050%* | - | 0.0050%* | 0.0050%* | 0.0050%* | - | 0.0000% | 0.0050% | 0.0050%* | 0.0050%* | - | - |
| NEAR | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | -0.0096% | 0.0100% | 0.0100% | 0.0100% | - | - |
| GOOGL | 0.0067% | 0.0042% | 0.0175% | 0.0366% | 0.0065% | - | 0.0065% | 0.0064% | 0.0002% | - | 0.0067% | 0.0006%* |
| MU | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0009% | 0.0000% | - | - | 0.0005%* |
| SP500 | - | - | - | - | - | - | - | - | 0.0000% | - | - | 0.0005%* |
| XAG | 0.0042%* | 0.0159% | 0.0037%* | 0.0042%* | - | - | 0.0000% | 0.0045% | 0.0099%* | - | - | - |
| XYZ100 | - | - | - | - | - | - | - | - | - | - | - | 0.0003%* |

Columnas adicionales del panel (predicho siguiente), Binance / OKX / Bybit / Hotcoin: BTC 0.0100% / 0.0100% / 0.0100% / 0.0012% · ETH 0.0016% / 0.0029% / 0.0033% / 0.0059% · SOL 0.0100% / 0.0073% / 0.0000% / 0.0080% · XRP 0.0020% / 0.0100% / -0.0221% / 0.0068% · DOGE 0.0064% / 0.0027% / 0.0100% / 0.0005% · BNB 0.0184% / - / - / - · NEAR -0.0195% / - / 0.0100% / - · HYPE - / 0.0100% / 0.0050%* / -

El funding de BTC es positivo en los 11 venues con dato, con el precio cayendo 2,96%: los largos están pagando por mantener posición en la caída.

## A5 · Long/Short Ratio

`https://www.coinglass.com/LongShortRatio` · captura 2026-12-16T21:37:28Z

**Cabecera (Taker Buy/Sell Volume, ventana 4 hour)**: 4H Long Volume $6.75B (52.14%) · 4H Short Volume $6.20B (47.86%)

**Encuesta del sitio "What Is Your Current BTC Sentiment?"**: Very Bullish 37% · Bullish 20% · Neutral 18% · Bearish 15% · Very Bearish 11%

**Paneles de Binance / OKX / Bybit Bitcoin Long/Short Ratio**

| Venue | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| Binance | 3.22 (Extremely Bullish) | 3.64 (Extremely Bullish) | 1.97 (Bullish) | Extremely Bearish |
| OKX | 3.00 (Extremely Bullish) | 0.39 (Extremely Bearish) | 0.94 (Neutral) | Extremely Bullish |
| Bybit | 2.45 (Bullish) | 2.46 (Bullish) | 0.98 (Neutral) | Extremely Bearish |

> **Nota obligatoria:** las etiquetas `Smart Money Sentiment`, `Whale bias` y `Extremely Bullish/Bearish` son etiqueta del sitio, contradictoria entre paneles: no citable como dirección. Binance dice "Extremely Bearish" y OKX "Extremely Bullish" sobre el mismo activo y el mismo minuto. **Lo citable son los ratios numéricos.**

**Ranking por activo (20 primeras filas; el panel no es `<table>`, leído con `__txt`)**

| # | Activo | Precio | 24h% | Long/Short 5m | long% | short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $44005 | -2.81% | 1.4004 | 58.34% | 41.66% | Extremely Bearish | 3.22 | Extremely Bullish | 3.00 | Extremely Bearish |
| 2 | ETH | $1351.65 | -3.82% | 0.6562 | 39.62% | 60.38% | Extremely Bearish | 2.63 | Bearish | 4.16 | Extremely Bearish |
| 3 | SOL | $54.12 | -2.82% | 1.4771 | 59.63% | 40.37% | Extremely Bearish | 3.20 | Extremely Bearish | 3.69 | Extremely Bearish |
| 4 | HYPE | $62.501 | -1.72% | 1.0829 | 51.99% | 48.01% | Bearish | 2.00 | Neutral | 2.59 | Extremely Bearish |
| 5 | ANT | $132.83 | +2.21% | 1.5038 | 60.06% | 39.94% | Bullish | 0.23 | - | - | - |
| 6 | XAU | $3667.36 | -1.23% | 1.8703 | 65.16% | 34.84% | Extremely Bearish | 1.93 | Extremely Bearish | 2.69 | - |
| 7 | NVDA | $123.65 | +3.79% | 0.6192 | 38.24% | 61.76% | Extremely Bearish | 6.79 | Extremely Bearish | 6.54 | - |
| 8 | ZEC | $628.7 | -0.63% | 1.2553 | 55.66% | 44.34% | Bullish | 1.06 | Bullish | 2.03 | - |
| 9 | XRP | $0.7291 | -3.55% | 1.4213 | 58.70% | 41.30% | Extremely Bearish | 2.12 | Extremely Bullish | 2.67 | Extremely Bearish |
| 10 | SOXL | $36.54 | +19.93% | 1.3958 | 58.26% | 41.74% | Extremely Bearish | 1.71 | Extremely Bearish | 2.07 | - |
| 11 | BNB | $427.92 | -2.14% | 0.6515 | 39.45% | 60.55% | Extremely Bearish | 2.38 | Bullish | 2.59 | - |
| 12 | SPCX | $147.6 | -1.11% | 2.8226 | 73.84% | 26.16% | Bearish | 1.47 | Bearish | 1.52 | - |
| 13 | DOGE | $0.04357 | -2.98% | 1.3935 | 58.22% | 41.78% | Bullish | 1.72 | Extremely Bearish | 3.30 | Extremely Bearish |
| 14 | XAUT | $3646.2 | -1.26% | 1.9019 | 65.54% | 34.46% | Extremely Bullish | 0.86 | - | - | - |
| 15 | NEAR | $2.227 | -5.72% | 1.4432 | 59.07% | 40.93% | Bullish | 1.04 | Bullish | 1.52 | - |
| 16 | GOOGL | $266.94 | +1.50% | 1.4894 | 59.83% | 40.17% | Extremely Bearish | 6.17 | Extremely Bearish | 8.40 | - |
| 17 | MU | $810.25 | +8.12% | 1.0251 | 50.62% | 49.38% | Bullish | 0.80 | Bullish | 0.87 | - |
| 18 | XAG | $42.53 | -0.91% | 0.6644 | 39.92% | 60.08% | Extremely Bearish | 4.06 | Bearish | 3.59 | - |
| 19 | SNDK | $92.92 | +13.41% | 1.8035 | 64.33% | 35.67% | Bearish | 1.61 | Neutral | 1.15 | - |
| 20 | CL | $78.42 | +3.54% | 0.4019 | 28.67% | 71.33% | Extremely Bearish | 4.96 | Extremely Bearish | 2.61 | - |

## A6 · Fear & Greed

`https://www.coinglass.com/pro/i/FearGreedIndex` · captura 2026-12-16T21:37:44Z

El valor actual del índice no está en el DOM de esta página: se toma de A1 (**7 · Extreme Fear**).

**Distribución histórica de regímenes (desde el inicio del índice)**

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 446 | 13.86% |
| Fear | 1012 | 31.45% |
| Neutral | 821 | 25.51% |
| Greed | 790 | 24.55% |
| Extreme Greed | 149 | 4.63% |

Total: 3.218 días. El mercado está hoy en el segundo régimen menos frecuente de su historia.

## A7 · Coinbase Premium

`https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index` · captura 2026-12-16T21:38:06Z

| Métrica | Valor | Cambio |
|---|---|---|
| Current Premium | -0.15% | -0.06% |
| 30D Average | -0.12% | +0.02% |
| 1-Year Average | -0.07% | -0.07% |
| 1-Year Percentile | 19.73% | — |
| Z-Score (1Y) | -0.94 (Normal) | — |
| Negative Streak | 84 días | desde 2026-09-22 |

**Distribución histórica de la prima**: Negative 38.40% (384 días) · Near-Zero 44.10% (441 días) · Positive 17.50% (175 días)

**Historical Premium Extremes**

| Fecha | Prima | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0.27% | $77,782.75 | -23.74% |
| 2025-01-01 | -0.24% | $93,347.6 | +12.20% |
| 2026-10-31 | -0.24% | $77,180.42 | -23.19% |
| 2026-11-21 | -0.23% | $58,815.33 | — |
| 2026-02-05 | -0.23% | $72,998 | -6.70% |
| 2025-01-02 | -0.22% | $94,383.59 | +8.51% |
| 2026-11-22 | -0.22% | $60,086 | — |
| 2026-11-01 | -0.20% | $77,423.98 | -23.10% |
| 2024-10-26 | -0.20% | $66,564.51 | +47.30% |
| 2026-02-06 | -0.19% | $62,788.28 | +7.12% |
| 2026-06-04 | -0.19% | $64,018.86 | -2.34% |
| 2024-06-29 | -0.19% | $60,312.36 | +13.15% |
| 2026-12-04 | -0.19% | $52,753.09 | — |
| 2024-12-30 | -0.19% | $93,563.35 | +8.26% |
| 2024-12-31 | -0.18% | $92,620.7 | +12.02% |
| 2026-11-03 | -0.18% | $76,674.12 | -23.24% |
| 2024-12-29 | -0.18% | $95,125.59 | +7.29% |
| 2025-10-11 | +0.18% | $112,976.01 | -7.34% |
| 2026-05-28 | -0.18% | $74,316.71 | -19.26% |
| 2026-01-31 | -0.18% | $84,110.99 | -21.80% |
