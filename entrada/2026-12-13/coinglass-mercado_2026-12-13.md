---
schema: 3
doc: mercado
fecha: 2026-12-13
captura_utc_inicio: 2026-12-13T22:13:00Z
captura_utc_fin: 2026-12-13T22:15:22Z
btc_precio: 47700.1
viewport: 1600x1200
btc_24h_pct: -0.60
btc_funding_pct: 0.0025
btc_dominance_pct: 55.44
fear_greed: 6
avg_rsi: 46.83
altcoin_season_index: 68
vol_futuros_24h: 84890000000
vol_spot_24h: 8130000000
vol_btc_futuros_24h: 41090000000
vol_btc_spot_24h: 2830000000
oi_total: 92175045219
oi_total_24h_pct: -0.59
oi_btc_total: 35420000000
oi_btc_24h_pct: -1.05
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 35220000000
options_oi_24h_pct: null
long_short_global: "49.52/50.48"
coinbase_premium_pct: -0.08
coinbase_premium_30d_pct: -0.12
coinbase_premium_zscore: 0.14
coinbase_premium_percentil_1y: 53.42
coinbase_racha_negativa_dias: 81
etf_ultimo_dia: 2026-12-11
etf_flujo_ultimo_dia_btc: -4200
etf_fondo_mayor_salida: FBTC
etf_fondo_mayor_salida_btc: -2590
etf_dias_negativos_ultimos_10: 6
etf_fila_hoy_publicada: false
anomalias:
  - "A1: la tabla ETF no trae fila para 2026-12-12 ni 2026-12-13 (fin de semana); último día publicado 2026-12-11. etf_fila_hoy_publicada=false."
  - "A1: Options Open Interest se publica sin cambio 24h en el DOM; options_oi_24h_pct=null (no se cita)."
  - "A3 vs A1: OI 24h de BTC difiere, -1.05% (A3, base monedas) vs -1.59% (A1, base USD). Divergencia 0.54 puntos, por debajo del umbral de 5%; se registra como contexto, no como anomalía citable."
  - "A5: XAG y SNDK no aparecen en el top 20 de la tabla de OI de A1; su variación 24h no se capturó en esta sección."
# --- cambios de schema 2 -> 3 ---
# cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita;
# se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*,
# liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss;
# libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*;
# entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter
# están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Mercado — 2026-12-13

- Hora local de captura: 19:13–19:15 (UTC-3)
- Ventana UTC: 2026-12-13T22:13:00Z / 2026-12-13T22:15:22Z
- Método: extracción por JavaScript sobre el DOM (sin OCR, sin captura de pantalla, sin API interna). Viewport 1600×1200.
- Anomalías: 4 (ver frontmatter). Ningún dato marcado como anómalo se usa como evidencia en las síntesis.

## Para el War Room

- BTC cotiza en 47.700 USD, −0,60% en 24 h; el índice de miedo y codicia marca 6 (Extreme Fear), un régimen que ocupa el 13,78% de la historia del índice (443 días de 3.215).
- Flujo de ETF spot de Bitcoin: el último día publicado es el viernes 2026-12-11, con −4.200 BTC netos; FBTC fue el que más drenó (−2.590 BTC) e IBIT aportó −1.620 BTC. No hay fila publicada para 12-12 ni para hoy.
- De los últimos 10 días hábiles publicados, 6 fueron de salida neta, incluidos dos días de −10.140 y −12.150 BTC (04-dic y 03-dic). La acumulación de salidas es el rasgo dominante del mes.
- Coinbase Premium: −0,08%, percentil 53,42% del último año y Z-Score 0,14 ("Normal"); pero acumula 81 días consecutivos en negativo desde el 2026-09-22. La demanda institucional estadounidense no está pagando prima, aunque tampoco está en un extremo de descuento.
- Dominancia de BTC 55,44% (−0,38%) y Altcoin Season Index 68 (NEUTRAL): el capital no está rotando con fuerza hacia altcoins.
- Acciones y semis tokenizados presentes en la tabla de OI, variación 24 h: NVDA −0,02%, MU +0,17%, SOXL +0,32%, GOOGL −0,31%, SPCX −0,64%. MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen en el top 20 de OI de hoy.
- Volumen de futuros 24 h 84,89 B USD (+9,04%) contra volumen spot 8,13 B (−1,73%): la actividad sigue siendo abrumadoramente de derivados.

## Síntesis de mercado

- El cuadro es de capitulación en curso, no de pánico fresco: precio en zona baja, Extreme Fear en 6, pero funding de BTC apenas positivo (0,0025%) y OI total cayendo solo −0,59% en 24 h. No hay señal de desapalancamiento violento hoy.
- Lo que coincide: ETF en salida neta 6 de 10 días, Coinbase Premium 81 días negativo y precio en mínimos del rango. Las tres apuntan a oferta persistente desde el lado estadounidense y de producto regulado.
- Lo que se contradice: Fear & Greed en 6 (extremo de miedo) contra un Coinbase Premium en el percentil 53% del año, que es exactamente neutral. El sentimiento del retail está mucho más abajo que el diferencial de demanda institucional.
- Segunda contradicción: la tabla de Long/Short (A5) muestra ratios retail de 2,09 en Binance y OKX para BTC — retail netamente largo — mientras el Long/Short global de la barra superior es 49,52/50,48, prácticamente equilibrado. Los ratios por cuenta y por posición no se agregan al mismo número.
- Advertencia de dato: las etiquetas `Smart Money Sentiment`, `Whale bias` y `Extremely Bullish/Bearish` del sitio son contradictorias entre paneles de la misma página (ver A5) y no son citables como dirección. Lo citable son los ratios numéricos.
- Advertencia de dato: el cambio 24 h del Options OI no está en el DOM; el nivel (35,22 B) sí. No se infiere tendencia de opciones.
- El OI de BTC bajó −1,05% en monedas y el de Hyperliquid −5,94% y Gate −3,63%: la caída de posición abierta se concentra en los venues más apalancados, no en CME (0,00%) ni en el agregado institucional.
- Dominancia estable y Altcoin Season 68 neutral: no hay evidencia de rotación. Para una cartera con exposición cripto solo vía ETF y acciones, el vector relevante hoy es el flujo de ETF, no la rotación de altcoins.
- El volumen de futuros subió 9% mientras el spot cayó 1,7%: el movimiento de precio lo está haciendo el apalancamiento, con el spot ausente. Es el patrón típico de rebote frágil o de rango.

## A1 · Panorama global

- URL: `https://www.coinglass.com/`
- Captura: 2026-12-13T22:13:04Z

**Barra superior**

| Métrica | Valor | 24h |
|---|---|---|
| 24h Volume | $84,851,584,394 | +8.99% |
| Open Interest | $92,175,045,219 | -0.59% |
| 24h Liquidation | $155,105,364 | +22.60% |
| 24h Long/Short | 49.52% / 50.48% | — |

**Índices y derivados**

| Métrica | Valor | Cambio |
|---|---|---|
| Open Interest | 92.18B | -0.59% |
| Liquidation | 155.08M | +22.58% |
| AVG RSI | 46.83 | NEUTRAL |
| Altcoin Season Index | 68 | NEUTRAL |
| Gold Futures | $3731.42 | +1.32% |
| U.S. Dollar Index | $105.160 | -0.17% |
| Bitcoin Dominance | 55.44% | -0.38% |
| Bitcoin Exchange Balance | 2.62M | +750.00 |
| Fear & Greed Index | 6 | Extreme Fear |
| Futures Volume (24h) | $84.85B | +8.99% |
| Options Open Interest | $35.22B | (sin cambio 24h en el DOM) |
| CME BTC Open Interest | $4.62B | +0.00% |

**Funding de referencia (panel de cabecera)**

| Mercado | Funding |
|---|---|
| Binance BTC/USDT (USDⓈ-M) | 0.0047% |
| Binance BTC/USD (Token-M) | 0.0026% |
| Bybit BTC/USDT (Token-M) | 0.0027% |
| OKX BTC/USDT (USDⓈ-M) | -0.0020% |

**Top Gainers (4h)**: 1 NESA $0.1099 +34.27% · 2 NES $0.1092 +33.29% · 3 XPL $0.02762 +6.48% · 4 BROCCOLIF3B $0.003973 +6.23% · 5 KOMA $0.0092 +5.09%

**OI Change % (4h)**: 1 NES $3.33M +35.99% · 2 BROCCOLIF3B $2.12M +14.32% · 3 MOG $773.25K +11.89% · 4 XPL $83.04M +10.51% · 5 RITUAL $290.04K +9.86%

**Long/Short de cabecera**: Binance BTC/USDT Top Trader L/S (Positions) 1.67 (+5.31%) · Binance BTC/USDT Top Trader L/S (Accounts) 2.35 (+2.35%) · OKX BTC L/S (Accounts) 2.09 (+2.45%) · Binance BTC/USDT L/S (Accounts) 2.1 (+0.72%)

**Top 20 por Open Interest**

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47700.1 | -0.60% | 0.0025% | $41.08B | +11.36% | $961.69B | $35.41B | -0.63% | -1.59% | $83.12M |
| 2 | ETH | $1468.42 | +0.06% | 0.0003% | $15.52B | +31.05% | $180.31B | $18.73B | -0.75% | +1.32% | $28.15M |
| 3 | SOL | $57.39 | -0.33% | -0.0007% | $2.83B | -2.30% | $34.27B | $3.19B | -0.58% | -0.88% | $4.00M |
| 4 | HYPE | $61.402 | +2.93% | 0.0079% | $1.00B | +37.55% | $15.39B | $2.43B | -0.85% | +4.21% | $650.99K |
| 5 | XAU | $3730.33 | -0.13% | 0.0007% | $350.26M | +25.94% | - | $1.48B | -0.08% | +0.94% | $171.44K |
| 6 | ZEC | $723 | -0.20% | 0.0094% | $2.61B | -14.73% | $12.34B | $1.37B | -1.01% | -0.27% | $2.42M |
| 7 | ANT | $120.64 | +0.62% | 0.0005% | $147.80M | -28.85% | $433.30B | $1.32B | +0.13% | +0.39% | $81.91K |
| 8 | XRP | $0.7854 | +0.40% | 0.0053% | $982.06M | +7.69% | $50.27B | $1.31B | -0.65% | +0.80% | $1.94M |
| 9 | NVDA | $128.06 | -0.02% | 0.0007% | $314.39M | +12.81% | $3.06T | $1.30B | +0.00% | -0.03% | $136.69K |
| 10 | BNB | $449.01 | -0.65% | 0.0018% | $301.63M | +7.01% | $59.24B | $827.34M | -0.64% | +0.71% | $382.76K |
| 11 | SOXL | $34.67 | +0.32% | 0.0004% | $789.74M | -3.03% | $7.03B | $755.57M | -0.59% | +0.81% | $1.04M |
| 12 | NEAR | $2.494 | -0.12% | 0.0072% | $441.20M | -2.31% | $3.30B | $592.59M | -1.21% | +0.22% | $741.01K |
| 13 | SPCX | $144.53 | -0.64% | -0.0013% | $69.55M | -51.44% | $1.97T | $575.96M | -0.01% | -1.27% | $17.11K |
| 14 | DOGE | $0.04763 | -0.23% | 0.0002% | $570.72M | +27.51% | $7.52B | $552.18M | -1.05% | -2.43% | $984.23K |
| 15 | GOOGL | $271.16 | -0.31% | 0.0010% | $44.56M | -15.77% | $3.26T | $547.10M | -0.11% | -2.65% | $3.78K |
| 16 | XAUT | $3706.58 | -0.08% | 0.0065% | $34.13M | +18.23% | $2.78B | $519.38M | -0.05% | +0.16% | $1.70K |
| 17 | MU | $769.72 | +0.17% | -0.0009% | $170.07M | -12.93% | $858.86B | $514.05M | -0.34% | +0.47% | $173.15K |
| 18 | SP500 | $7096.3 | +0.10% | -0.0003% | $31.86M | -39.76% | - | $479.99M | -0.13% | -0.27% | $0 |
| 19 | XYZ100 | $26400 | +0.02% | 0.0001% | $51.55M | -45.37% | - | $475.59M | -0.10% | +0.96% | $0 |
| 20 | CL | $76.53 | -0.12% | 0.0005% | $49.74M | -4.36% | - | $426.05M | -0.09% | -1.84% | $22.00K |

**ETF Net Inflow spot BTC (BTC, 10 filas completas)**

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-11 | 0 | -1.62K | -2.59K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -4.20K |
| 2026-12-10 | -620.98 | +809.46 | -817.40 | 0 | -172.61 | 0 | -73.41 | +93.25 | +109.12 | +15.87 | 0 | -152.77 | -809.47 |
| 2026-12-09 | 0 | +1.29K | +2.75K | 0 | -131.06 | 0 | -73.99 | 0 | 0 | 0 | -88.78 | 0 | +3.74K |
| 2026-12-08 | -232.09 | +2.87K | +6.29K | 0 | -37.98 | 0 | 0 | 0 | 0 | 0 | -65.41 | 0 | +8.82K |
| 2026-12-07 | 0 | -2.58K | +7.34K | +646.50 | 0 | - | +73.27 | 0 | 0 | 0 | 0 | -866.31 | +4.61K |
| 2026-12-04 | -213.91 | -10.00K | 0 | +126.83 | -198.77 | 0 | 0 | 0 | 0 | 0 | +81.40 | +66.26 | -10.14K |
| 2026-12-03 | -1.01K | -7.14K | -3.46K | -81.49 | -302.21 | 0 | 0 | 0 | -50.93 | 0 | -188.45 | +76.40 | -12.15K |
| 2026-12-02 | 0 | +3.71K | -283.23 | 0 | -108.94 | 0 | 0 | 0 | 0 | 0 | -132.40 | 0 | +3.19K |
| 2026-12-01 | +703.18 | -6.69K | +352.43 | 0 | -302.08 | 0 | 0 | 0 | 0 | 0 | +568.92 | +87.27 | -5.28K |
| 2026-11-30 | 0 | -6.84K | 0 | -225.06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -7.06K |
| Acumulado desde 2024-01-11 | -457.58K | +755.73K | +179.99K | +32.39K | +38.87K | +5.00K | +13.03K | +9.54K | +5.60K | +2.16K | +33.74K | +12.58K | +631.06K |
| Total (holdings) | -458.95K | +729.55K | +189.57K | +32.86K | +37.62K | +5.00K | +12.96K | +9.64K | +5.66K | +2.18K | +33.92K | +11.79K | +611.78K |

Nota de regla ETF: no hay fila para 2026-12-12 ni para 2026-12-13. El último día con al menos un fondo distinto de 0 es 2026-12-11 → `etf_ultimo_dia: 2026-12-11`, `etf_fila_hoy_publicada: false`.

## A2 · Volumen

- URL: `https://www.coinglass.com/volume`
- Captura: 2026-12-13T22:13:42Z

| Métrica | Valor | 24h% |
|---|---|---|
| Futures Volume | $84.89B | +9.04% |
| Spot Volume | $8.13B | -1.73% |
| BTC Futures Volume | $41.09B (48.41% del total de futuros) | +11.38% |
| BTC Spot Volume | $2.83B (34.81% del total spot) | -8.14% |

El cambio 24 h del Spot Volume (−1,73%) está dentro de ±100%: es citable esta vez.

**Ranking de futuros 24h**

| Símbolo | Volumen | Cuota |
|---|---|---|
| BTC | 41.09B | 48.41% |
| ETH | 15.53B | 18.30% |
| SOL | 2.83B | 3.33% |
| ZEC | 2.61B | 3.07% |
| HYPE | 1.00B | 1.18% |
| XRP | 984.32M | 1.16% |
| EDEN | 914.70M | 1.08% |
| BTW | 883.30M | 1.04% |
| SOXL | 791.05M | 0.93% |
| INIT | 675.51M | 0.80% |

**Crypto Volume Gainers (30d)**: ANTX +9.571.016,97% · TDG +9.984,60% · ANT +8.812,10% · FIGHT +7.337,63% · CCJ +4.631,71% · IVV +3.685,10% · POWER +3.162,84% · IGV +3.027,31% · EDEN +2.719,24% · MMT +2.462,09%.

Verificación cruzada: volumen de futuros 24 h, A1 $84.85B vs A2 $84.89B → divergencia 0,05%, muy por debajo del umbral de 5%.

## A3 · Open Interest BTC

- URL: `https://www.coinglass.com/open-interest/BTC`
- Captura: 2026-12-13T22:14:01Z

| Exchange | OI (BTC) | OI (USD) | Share | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|
| Total | 742.71K BTC | $35.42B | 100.00% | +0.02% | -0.13% | -0.50% | -1.05% | 1.16 | 3.68% |
| 1 Binance | 153.53K | $7.32B | 20.67% | -0.03% | -0.10% | -0.17% | -1.46% | -- | 0.76% |
| 2 CME Institutional | 97.48K | $4.62B | 13.04% | 0.00% | 0.00% | 0.00% | 0.00% | -- | 0.48% |
| 3 MEXC | 90.54K | $4.32B | 12.19% | +0.14% | +0.06% | +0.60% | +0.36% | -- | 0.45% |
| 4 Bybit | 84.78K | $4.05B | 11.42% | +0.02% | -0.13% | -0.45% | -0.01% | -- | 0.42% |
| 5 Gate | 67.83K | $3.24B | 9.13% | +0.03% | -0.23% | -1.24% | -3.63% | -- | 0.34% |
| 6 OKX | 45.24K | $2.16B | 6.09% | -0.03% | -0.24% | -0.71% | -1.35% | -- | 0.22% |
| 7 Hyperliquid On-chain | 42.80K | $2.04B | 5.76% | -0.04% | -0.75% | -2.47% | -5.94% | -- | 0.21% |
| 8 Deribit Coin-margined | 34.70K | $1.66B | 4.69% | +0.14% | +0.29% | -0.48% | -1.02% | -- | 0.17% |
| 9 Bitget | 23.59K | $1.13B | 3.17% | -0.05% | +0.11% | -1.27% | -0.71% | -- | 0.12% |
| 10 WhiteBIT | 20.96K | $1.00B | 2.82% | -0.08% | -0.26% | -0.41% | -0.09% | -- | 0.10% |
| 11 KuCoin | 13.31K | $635.16M | 1.79% | -0.04% | -0.71% | -0.78% | -0.53% | -- | 0.07% |
| 12 BingX | 12.97K | $618.87M | 1.74% | +0.11% | -0.40% | -1.10% | +18.29% | -- | 0.06% |
| 13 Crypto.com | 11.18K | $540.17M | 1.52% | +0.05% | +0.06% | +0.05% | +0.06% | -- | 0.06% |
| 14 Hotcoin | 9.35K | $446.30M | 1.25% | 0.00% | 0.00% | 0.00% | -9.69% | -- | 0.05% |
| 15 Bitfinex | 9.00K | $429.74M | 1.21% | +0.00% | -0.01% | +0.02% | -0.83% | -- | 0.04% |
| 16 Bitunix | 8.36K | $398.79M | 1.12% | -0.05% | +0.76% | -5.22% | -3.10% | -- | 0.04% |
| 17 Aster On-chain | 5.60K | $267.10M | 0.75% | -0.05% | -0.11% | -0.39% | -1.21% | -- | 0.03% |
| 18 Lighter On-chain | 4.11K | $195.93M | 0.55% | -0.42% | -3.46% | -0.72% | -5.05% | -- | 0.02% |
| 19 Kraken | 2.95K | $140.70M | 0.39% | -0.04% | -0.60% | +0.31% | +0.48% | -- | 0.01% |
| 20 LBank | 2.68K | $128.03M | 0.36% | +0.64% | +0.45% | -0.89% | +2.47% | -- | 0.01% |
| 21 HTX | 1.65K | $78.84M | 0.22% | 0.00% | -0.12% | -0.73% | +6.19% | -- | <0.01% |
| 22 dYdX On-chain | 129.81 | $6.19M | 0.01% | -0.00% | -0.02% | -0.23% | +0.21% | -- | <0.01% |

Verificaciones: suma de OI por exchange $35,426B contra total declarado $35,42B → 0,02% de desvío (tolerancia 0,5%) ✔. Suma de cuotas 99,89% (tolerancia 1 punto) ✔. Ningún venue supera ±30% de cambio de OI 24 h, el máximo es BingX +18,29% → `oi_venue_anomalo: null`.

## A4 · Funding Rate

- URL: `https://www.coinglass.com/FundingRate`
- Captura: 2026-12-13T22:14:26Z

| Símbolo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC (predicho) | 0.0047% | -0.0020% | 0.0027% | -0.0026% | 0.0047% | 0.0050% | 0.0010% | 0.0050% | 0.0005% | 0.0032% | 0.0047% | - |
| ETH | 0.0007% | -0.0006% | 0.0012% | -0.0012% | 0.0006% | 0.0019% | -0.0066% | 0.0014% | 0.0018% | -0.0004% | 0.0007% | - |
| SOL | -0.0021% | -0.0018% | -0.0011% | -0.0040% | -0.0021% | -0.0007% | -0.0026% | -0.0021% | -0.0021% | 0.0100% | -0.0021% | - |
| HYPE | 0.0050%* | 0.0080% | 0.0100% | 0.0050%* | 0.0050%* | 0.0050%* | 0.0050%* | 0.0050% | 0.0050%* | 0.0050%* | 0.0050%* | - |
| XAU | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | - | 0.0000% | 0.0010% | 0.0000% | - | - | - |
| ZEC | 0.0100% | 0.0100% | 0.0100% | -0.0028% | 0.0100% | 0.0100% | 0.0081% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | - |
| ANT | 0.0000% | - | 0.0000% | 0.0000% | - | - | 0.0000% | - | 0.0000% | - | - | 0.0006%* |
| XRP | 0.0081% | 0.0071% | 0.0018% | 0.0069% | 0.0081% | 0.0083% | 0.0057% | 0.0134% | 0.0057% | 0.0100% | 0.0081% | - |
| NVDA | 0.0000% | 0.0000% | 0.0000% | -0.0273% | - | - | 0.0000% | 0.0001% | 0.0000% | - | 0.0000% | -0.0000%* |
| BNB | 0.0000% | 0.0032% | -0.0005% | 0.0070% | 0.0000% | 0.0078% | 0.0016% | -0.0006% | 0.0076% | 0.0100% | 0.0000% | - |
| SOXL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0013% | 0.0000% | - | 0.0000% | -0.0081%* |
| NEAR | 0.0051% | 0.0071% | 0.0023% | 0.0100% | 0.0051% | 0.0100% | 0.0094% | 0.0050% | 0.0100% | 0.0100% | - | - |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | -0.0002% | 0.0000% | - | - | 0.0006%* |
| DOGE | 0.0026% | -0.0012% | -0.0009% | -0.0009% | 0.0027% | 0.0028% | -0.0030% | 0.0029% | 0.0001% | 0.0100% | 0.0026% | - |
| GOOGL | 0.0000% | 0.0000% | 0.0000% | -0.0097% | 0.0000% | - | 0.0000% | 0.0036% | 0.0000% | - | 0.0000% | 0.0006%* |
| XAUT | 0.0050%* | - | 0.0050%* | 0.0050%* | 0.0050%* | - | 0.0113% | 0.0050% | 0.0050%* | 0.0050%* | - | - |
| MU | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | 0.0005% | 0.0000% | - | - | -0.0037%* |
| SP500 | - | - | - | - | - | - | - | - | 0.0000% | - | - | -0.0005%* |
| XYZ100 | - | - | - | - | - | - | - | - | - | - | - | -0.0001%* |
| CL | 0.0000% | 0.0000% | 0.0000% | 0.0000% | 0.0123% | - | 0.0000% | -0.0046% | 0.0000% | - | - | 0.0003%* |

Columnas adicionales de la matriz (coin-margined): BTC → Binance 0.0026%, OKX 0.0040%, Bybit 0.0043%, Hotcoin -0.0004%. ETH → Binance 0.0011%, OKX -0.0008%, Bybit 0.0048%, Hotcoin -0.0016%.

## A5 · Long/Short Ratio

- URL: `https://www.coinglass.com/LongShortRatio`
- Captura: 2026-12-13T22:14:45Z

**Cabecera**: Taker Buy/Sell Volume, vista 4 hour — 48.63% / 4H Long Volume $1.51B · 51.37% / 4H Short Volume $1.59B.
**Encuesta del sitio (no es dato de mercado)**: Very Bullish 32% · Bullish 19% · Neutral 18% · Bearish 17% · Very Bearish 14%.

**Paneles Binance Bitcoin Long/Short Ratio (tres paneles de la misma página)**

| Panel | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| 1 | 2.09 Bullish | 2.35 Bullish | 1.66 Bullish | 🔥 Extremely Bearish |
| 2 | 2.09 Bullish | 0.32 🔥 Extremely Bearish | 0.34 🔥 Extremely Bearish | Bullish |
| 3 | 2.02 Bullish | 2.02 Bullish | 0.99 Neutral | 🔥 Extremely Bearish |

> Nota de regla: las etiquetas `Smart Money Sentiment`, `Whale bias`, `Extremely Bullish/Bearish` son etiquetas del sitio, contradictorias entre paneles: no citables como dirección. Lo citable son los ratios numéricos. Los tres paneles de arriba dan a la vez "Whale Account 2.35", "0.32" y "2.02" para el mismo activo y exchange; eso es la contradicción, literal, en una sola pantalla.

**Ranking por activo (20 primeras filas)**

| # | Activo | Precio | 24h% | Long/Short (5m) | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47694.5 | -0.62% | 0.6364 · 38.89%/61.11% | 🔥 Extremely Bearish | 2.09 | Bullish | 2.09 | 🔥 Extremely Bearish |
| 2 | ETH | $1469.09 | +0.12% | 0.6603 · 39.77%/60.23% | 🔥 Extremely Bearish | 1.84 | Bearish | 2.48 | 🔥 Extremely Bearish |
| 3 | SOL | $57.42 | -0.24% | 0.6335 · 38.78%/61.22% | 🔥 Extremely Bearish | 3.15 | 🔥 Extremely Bearish | 3.52 | 🔥 Extremely Bearish |
| 4 | HYPE | $61.507 | +3.10% | 0.8783 · 46.76%/53.24% | 🔥 Extremely Bullish | 1.53 | Neutral | 2.80 | 🔥 Extremely Bearish |
| 5 | XAU | $3730.7 | -0.12% | 1.4079 · 58.47%/41.53% | Bearish | 1.66 | 🔥 Extremely Bearish | 2.13 | - |
| 6 | ZEC | $723.22 | -0.25% | 0.5223 · 34.31%/65.69% | 🔥 Extremely Bullish | 1.15 | Bullish | 1.95 | - |
| 7 | ANT | $120.78 | +0.80% | 1.2573 · 55.70%/44.30% | Bullish | 0.20 | - | - | - |
| 8 | XRP | $0.7857 | +0.49% | 0.4691 · 31.93%/68.07% | 🔥 Extremely Bearish | 2.19 | Bullish | 2.57 | 🔥 Extremely Bearish |
| 9 | NVDA | $128.05 | +0.05% | 0.53 · 34.64%/65.36% | 🔥 Extremely Bearish | 5.92 | 🔥 Extremely Bearish | 6.80 | - |
| 10 | BNB | $448.93 | -0.66% | 0.2905 · 22.51%/77.49% | 🔥 Extremely Bearish | 2.37 | Bullish | 2.39 | - |
| 11 | SOXL | $34.67 | +0.32% | 0.6946 · 40.99%/59.01% | 🔥 Extremely Bearish | 2.88 | Bearish | 3.35 | - |
| 12 | NEAR | $2.499 | +0.08% | 0.4941 · 33.07%/66.93% | Bearish | 1.31 | Bullish | 1.67 | - |
| 13 | SPCX | $144.46 | -0.70% | 0.4562 · 31.33%/68.67% | 🔥 Extremely Bearish | 1.96 | 🔥 Extremely Bearish | 1.80 | - |
| 14 | DOGE | $0.04767 | -0.17% | 0.5092 · 33.74%/66.26% | 🔥 Extremely Bearish | 1.97 | 🔥 Extremely Bearish | 3.11 | 🔥 Extremely Bearish |
| 15 | GOOGL | $271.06 | -0.30% | 1.0064 · 50.16%/49.84% | 🔥 Extremely Bearish | 5.66 | 🔥 Extremely Bearish | 8.26 | - |
| 16 | XAUT | $3705.45 | -0.11% | 0.2932 · 22.67%/77.33% | 🔥 Extremely Bullish | 0.93 | - | - | - |
| 17 | MU | $769.92 | +0.24% | 0.9547 · 48.84%/51.16% | Bearish | 1.06 | Bullish | 0.86 | - |
| 18 | CL | $76.48 | -0.18% | 1.0004 · 50.01%/49.99% | 🔥 Extremely Bearish | 4.03 | Bearish | 2.82 | - |
| 19 | XAG | $43.86 | +0.05% | 0.9535 · 48.81%/51.19% | 🔥 Extremely Bearish | 5.43 | Bearish | 3.58 | - |
| 20 | SNDK | $87.02 | +0.61% | 0.6565 · 39.63%/60.37% | 🔥 Extremely Bearish | 3.12 | 🔥 Extremely Bearish | 2.97 | - |

(14 páginas de ranking en total; se transcriben las 20 primeras filas según el método.)

## A6 · Fear & Greed

- URL: `https://www.coinglass.com/pro/i/FearGreedIndex`
- Captura: 2026-12-13T22:15:05Z
- El valor actual del índice no está en el DOM de esta página; se toma de A1: **6 (Extreme Fear)**.

**Distribución histórica de regímenes**

| Régimen | Días | % de la historia |
|---|---|---|
| Extreme Fear | 443 | 13.78% |
| Fear | 1012 | 31.48% |
| Neutral | 821 | 25.54% |
| Greed | 790 | 24.57% |
| Extreme Greed | 149 | 4.63% |

Total implícito: 3.215 días. El régimen actual (Extreme Fear) es el segundo menos frecuente de la serie.

## A7 · Coinbase Premium

- URL: `https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index`
- Captura: 2026-12-13T22:15:21Z

| Métrica | Valor | Cambio |
|---|---|---|
| Current Premium | -0.08% | +0.02% |
| 30D Average | -0.12% | +0.02% |
| 1-Year Average | -0.07% | -0.07% |
| 1-Year Percentile | 53.42% | — |
| Z-Score (1Y) | 0.14 (Normal) | — |
| Negative Streak | 81 días | desde 2026-09-22 |

**Distribución histórica de la prima**: Negative 38.20% (382 días) · Near-Zero 44.30% (443 días) · Positive 17.50% (175 días).

**Historical Premium Extremes (20 filas)**

| Fecha | Prima | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0.27% | $77,782.75 | -23.74% |
| 2025-01-01 | -0.24% | $93,347.60 | +12.20% |
| 2026-10-31 | -0.24% | $77,180.42 | -23.19% |
| 2026-11-21 | -0.23% | $58,815.33 | — |
| 2026-02-05 | -0.23% | $72,998.00 | -6.70% |
| 2025-01-02 | -0.22% | $94,383.59 | +8.51% |
| 2026-11-22 | -0.22% | $60,086.00 | — |
| 2026-11-01 | -0.20% | $77,423.98 | -23.10% |
| 2024-10-26 | -0.20% | $66,564.51 | +47.30% |
| 2026-02-06 | -0.19% | $62,788.28 | +7.12% |
| 2026-06-04 | -0.19% | $64,018.86 | -2.34% |
| 2024-06-29 | -0.19% | $60,312.36 | +13.15% |
| 2026-12-04 | -0.19% | $52,753.09 | — |
| 2024-12-30 | -0.19% | $93,563.35 | +8.26% |
| 2024-12-31 | -0.18% | $92,620.70 | +12.02% |
| 2026-11-03 | -0.18% | $76,674.12 | -23.24% |
| 2024-12-29 | -0.18% | $95,125.59 | +7.29% |
| 2025-10-11 | +0.18% | $112,976.01 | -7.34% |
| 2026-05-28 | -0.18% | $74,316.71 | -19.26% |
| 2026-01-31 | -0.18% | $84,110.99 | -21.80% |
