---
schema: 3
doc: orderflow
fecha: 2026-12-11
captura_utc_inicio: 2026-12-11T21:39:16Z
captura_utc_fin: 2026-12-11T21:43:50Z
btc_precio: 46658.3
viewport: 1600x1200
cvd_15m_ventana: null
cvd_15m_futuros: 1640000
cvd_15m_spot: 2590000
cvd_15m_taker_buy_pct: 50.7
cvd_15m_lectura: "Both buying"
cvd_15m_coinbase_spot_delta: 238000
cvd_1h_ventana: null
cvd_1h_futuros: -18830000
cvd_1h_spot: -1640000
cvd_1h_taker_buy_pct: 46.3
cvd_1h_lectura: "Both selling"
cvd_1h_coinbase_spot_delta: 613000
cvd_4h_ventana: null
cvd_4h_futuros: null
cvd_4h_spot: null
cvd_4h_taker_buy_pct: null
cvd_4h_lectura: null
cvd_4h_coinbase_spot_delta: null
cvd_mercados_seleccionados: "8/21"
footprint_15m_delta_barra: -83.7
footprint_15m_poc: 46750
footprint_4h_delta_in_view: 1400
footprint_4h_ventana: 2026-12-10T16:00/2026-12-11T20:00
footprint_senal: "Exhaustion Bullish · Seller exhaustion · 1h ago"
libro_futagg_bid_depth_1pct: 454100000
libro_futagg_ask_depth_1pct: 458100000
libro_futagg_imbalance_1pct: -0.4
libro_futagg_imbalance_5min_antes: -1.1
libro_futagg_muro_bid_precio: 46530
libro_futagg_muro_bid_usd: 18410000
libro_futagg_muro_ask_precio: 47890
libro_futagg_muro_ask_usd: 103800000
libro_futagg_mercados: "5/5"
libro_spotagg_bid_depth_1pct: 64890000
libro_spotagg_ask_depth_1pct: 60500000
libro_spotagg_imbalance_1pct: 3.5
libro_spotagg_imbalance_5min_antes: -0.1
libro_spotagg_muro_bid_precio: 46560
libro_spotagg_muro_bid_usd: 4480000
libro_spotagg_muro_ask_precio: 47100
libro_spotagg_muro_ask_usd: 6090000
libro_spotagg_mercados: "7/7"
libro_coinbase_bid_depth_1pct: 5980000
libro_coinbase_ask_depth_1pct: 3520000
libro_coinbase_imbalance_1pct: 25.9
libro_coinbase_imbalance_5min_antes: 8.7
libro_coinbase_muro_bid_precio: 46000
libro_coinbase_muro_bid_usd: 982000
libro_coinbase_muro_ask_precio: null
libro_coinbase_muro_ask_usd: null
libro_binance_bid_depth_1pct: 125200000
libro_binance_ask_depth_1pct: 98680000
libro_binance_imbalance_1pct: 11.9
libro_binance_imbalance_5min_antes: 0.3
libro_binance_muro_bid_precio: 46220
libro_binance_muro_bid_usd: 12290000
libro_binance_muro_ask_precio: 47270
libro_binance_muro_ask_usd: 13740000
libro_agregado_mercados: "6/27"
libro_agregado_bids_05pct: 254470000
libro_agregado_asks_05pct: 197820000
libro_agregado_imbalance_05pct: 12.5
muro_bid_mayor_precio: 45000
muro_bid_mayor_usd: 29600000
muro_ask_mayor_precio: null
muro_ask_mayor_usd: null
muro_mayor_edad: "7h 06m"
muros_bid_ask_ratio: "56:44"
muros_abiertos: 537
muros_colocados_1h: 146
muros_cancelados_1h: 0
muros_exchanges_seleccionados: "5/14"
muros_neto_por_venue:
  binance_perp: 143000000
  binance_spot: -6960000
  okx_perp: 12800000
  okx_spot: 28500000
  bybit_perp: null
  bybit_spot: 7210000
anomalias:
  - "B2 CVD: la etiqueta 'In view' viene degenerada (inicio = fin) en las tres vistas: 15m '11-26 03:45 – 11-26 03:45', 1H '10-10 07:00 – 10-10 07:00', 4H '04-05 21:00 – 04-05 21:00'. Persiste tras recarga completa de la pagina. Las tres ventanas van null: el dato de CVD no esta anclado a una ventana registrable y por eso NO es citable como evidencia direccional."
  - "B2 CVD vista 4H: panel vacio ('No data in view', futuros 0, spot 0, taker buy % '—'). Persiste tras reintento de 8 s. Todos los campos cvd_4h_* van null."
  - "B5 Large Orders: la pagina mostro el aviso 'Large-order data failed to load, retrying shortly' durante la lectura. Los paneles de resumen y por venue si cargaron."
  - "B5 Bybit Perp: la identidad neto = bids - asks no cierra dentro del 2% en ninguna de las dos lecturas (21:43:30: 127 - 129 = -2 vs neto -2.39M; 21:43:50: 134 - 128 = +6 vs neto +6.38M). Ninguna correccion de ceros finales la cierra; el desvio es compatible con el redondeo a 3 cifras significativas del display. El venue va null en muros_neto_por_venue."
  - "B5 muro ask mayor: el panel solo expone 'Largest wall $29.6M - Bid walls 45,000.0 - 7h 06m' (un unico muro mayor, del lado bid). No hay campo separado para el muro ask mayor; muro_ask_mayor_precio y muro_ask_mayor_usd van null. El muro ask mas cercano es 46,714.9 (+0.13%, $1.24M)."
  - "B5: 146 muros colocados en 1 h con 0 cancelados es un valor atipico; se transcribe tal cual."
  - "B4: el selector de mercados paso de '6/26 markets' (corridas anteriores) a '6/27 markets'. Cambio el universo de mercados del sitio, no la seleccion (siguen 6 elegidos)."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass — Order Flow (Bloque B)

**Fecha:** 2026-12-11 · **Hora local de inicio:** 18:39 (UTC-3) · **Ventana UTC:** 21:39:16 – 21:43:50
**Método:** extracción por JavaScript sobre el DOM, viewport 1600x1200. Las métricas "in view" dependen del ancho del gráfico.
**Anomalías:** 7 (ver frontmatter). La más importante: las ventanas "In view" del CVD vienen degeneradas y la vista 4H del CVD vino vacía.

## Síntesis de order flow

- El footprint de 15m muestra la barra en formación con delta negativo (−83,7 BTC, taker buys 224 contra sells 308) y POC en 46.750, por encima del último precio: la agresión inmediata es vendedora pero el volumen se concentró arriba.
- El footprint de 4H en su ventana registrable (12-10 16:00 – 12-11 20:00 UTC) acumula **delta +1,4K BTC**: en el día el agresor neto fue comprador, lo contrario de la última barra de 15m. La última señal del sitio en 15m es "Seller exhaustion" (Exhaustion Bullish, 1 h atrás).
- El CVD **no es utilizable hoy**: las tres vistas traen la ventana "In view" con inicio igual a fin y la vista 4H vino vacía. Los números de 15m (futuros +1,64M, spot +2,59M, "Both buying") y de 1H (futuros −18,83M, spot −1,64M, "Both selling") se contradicen entre sí y, sin ventana, no se puede saber qué período mide cada uno. Se transcriben para la serie histórica; **no se citan como dirección**.
- Los cuatro libros apuntan en direcciones distintas, como es normal: **perpetuos agregados −0,4% (asks apenas más pesados)**, **spot agregado +3,5%**, **Coinbase Spot +25,9%** y **Binance Perp +11,9%**. El sesgo comprador pasivo es mucho más fuerte en el libro estadounidense (Coinbase) que en los perpetuos agregados.
- En las cuatro vistas el desbalance mejoró respecto de 5 minutos antes (futagg −1,1% → −0,4%; spotagg −0,1% → +3,5%; Coinbase +8,7% → +25,9%; Binance +0,3% → +11,9%): los bids se están reponiendo más rápido que los asks en todos los venues a la vez.
- El libro agregado de B4 (±0,5%, 6 de 27 mercados) marca **bids $254,47M contra asks $197,82M, desbalance +12,5%**: coherente con Binance Perp y contrario al signo de B3a, que mide una banda más ancha (±1%) y otra selección de venues.
- Los muros ≥$1M (B5) están **56:44 a favor del bid ($965M contra $772M)** con 537 órdenes abiertas, y el muro mayor es un bid de **$29,6M en 45.000** con 7 h 06 m de antigüedad: hay un piso defendido 3,6% por debajo del precio. El muro ask más cercano es chico ($1,24M a +0,13%) y el bid más cercano es más del doble ($2,77M a −0,11%).
- Por venue, el sesgo comprador de muros se concentra en **Binance Perp (+$143M neto)** y **OKX Spot (+$28,5M)**; Binance Spot está levemente del lado ask (−$6,96M).
- Es normal que el footprint muestre delta de 4H positivo mientras los perpetuos agregados están inclinados a la venta: agresión inmediata contra profundidad pasiva.

## B1 · Footprint BTC
`https://www.coinglass.com/footprint/BTC` · captura 21:39:16 UTC (15m) y 21:39:32 UTC (4H)
**Instrumento: BTCUSDT Perp · Binance**

### Vista 15m (por defecto)

- Last price · Binance Perp: **46.658,3** (−1,36% 24h)
- **Current bar Delta: −83,7** · Buy 224 · Sell 308
- Current bar volume: 531 · 16K trades · avg 0,034
- Current bar imbalances: 0 Buy · 1 Sell · Large cells 0 · ratio 300%
- **Delta in view: +3,04** · ventana del sitio 12-11 16:45 – 12-11 18:30 (UTC-3) = **2026-12-11T19:45/2026-12-11T21:30 UTC**
- Latest signal: **Exhaustion · Bullish · Seller exhaustion · 1h ago**

**Barra 12-11 18:30 · 15m (hora del sitio, UTC-3) = 21:30 UTC — BARRA EN FORMACIÓN**

O 46.673,6 · H 46.777,0 · L 46.650,0 · C 46.658,3 (−0,03%) · Volume 531 · Delta −83,7 (−16%) · Taker buys 224 · Taker sells 308 · Max Delta ≈0 · Min Delta ≈−98,8 · Trades 16K · Avg size 0,034 · **POC 46.750** · Value area 46.680–46.780 · Imbalances buy·sell 0·1 · Large-trade cells 0 · **OI change −36,4** · Unfinished auction: Top · Bottom

*Verificación de huso: barra en formación 18:30 (sitio) + 3 h = 21:30 UTC, dentro de los 15 min previos a la captura (21:39:16). ✓*

Perfil de la barra en formación:

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 46,770 | 6.54 | 11.2 | +4.69 |
| 46,760 | 25.2 | 20.0 | -5.17 |
| 46,750 | 55.0 | 40.4 | -14.6 |
| 46,740 | 29.1 | 17.4 | -11.7 |
| 46,730 | 11.6 | 13.4 | +1.75 |
| 46,720 | 37.0 | 11.5 | -25.5 |
| 46,710 | 22.7 | 13.0 | -9.68 |
| 46,700 | 5.26 | 8.31 | +3.05 |
| 46,690 | 12.7 | 7.07 | -5.67 |
| 46,680 | 43.8 | 21.2 | -22.6 |
| 46,670 | 23.9 | 10.5 | -13.5 |
| 46,660 | 11.3 | 32.8 | +21.6 |
| 46,650 | 23.4 | 16.9 | -6.50 |

### Vista 4H (leída y revertida)

- Last price: 46.655,8 (−0,53% 24h)
- Current bar Delta: **+122** · Buy 5,4K · Sell 5,2K · volumen 11K · 256K trades
- Current bar imbalances: 1 Buy · 1 Sell
- **Delta in view: +1,4K** · ventana del sitio 12-10 13:00 – 12-11 17:00 (UTC-3) = **2026-12-10T16:00/2026-12-11T20:00 UTC** — en 4H cubre ~27 h, es el delta del día
- Latest signal: Exhaustion · Bearish · Buyer exhaustion · 15d ago

**Barra 12-11 17:00 · 4H (sitio) = 20:00 UTC — EN FORMACIÓN:** O 46.630,0 · H 46.799,9 · L 46.363,2 · C 46.655,8 (+0,06%) · Volume 11K · Delta +122 (+1%) · Max Delta ≈+175 · Min Delta ≈−112 · POC 46.500 · Value area 46.450–46.700 · OI change +165

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 46,750 | 173 | 212 | +39.3 |
| 46,700 | 795 | 752 | -43.1 |
| 46,650 | 508 | 625 | +117 |
| 46,600 | 520 | 488 | -31.9 |
| 46,550 | 1.0K | 1.0K | +3.96 |
| 46,500 | 1.3K | 1.4K | +130 |
| 46,450 | 693 | 746 | +52.1 |
| 46,400 | 122 | 78.4 | -43.6 |
| 46,350 | 131 | 29.0 | -102 |

**Restauración:** la página quedó verificada en **15m** (cabecera "BTCUSDT Perp Binance 15m", last price 46.654,2).

## B2 · CVD BTC
`https://www.coinglass.com/cvd/BTC` · capturas 21:40:01 (15m), 21:40:54 (1H), 21:41:10–21:41:21 (4H) UTC
**Mercados seleccionados: 8/21** (son los mercados ELEGIDOS en el filtro, no un indicador de carga).

> **Las tres ventanas "In view" vinieron degeneradas** (inicio = fin), incluso tras recargar la página entera. Sin ventana, estos deltas no están anclados a un período y **no son citables como dirección**. Se transcriben para la serie histórica.

### Vista 15m — etiqueta del sitio: `In view · 11-26 03:45 – 11-26 03:45` (degenerada)

- Futures CVD · in view: **+1,64M** · Buy 101,7M · Sell 100,0M
- Spot CVD · in view: **+2,59M** · Buy 62,12M · Sell 59,53M
- Taker buy % · in view: **50,7%** (Futures 50,4% · Spot 51,1%)
- Spot vs futures: **Both buying**
- Latest divergence (Combined): Bull div, 1d ago, confirmada 12-10 14:15 (sitio) = 12-10T17:15 UTC · 47.638,8
- Taker flow, últimos 60 s: Net +416K · Buys 495K · Sells 79,0K

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Vol share |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 101.7M | 100.0M | +1.64M | 50.4% | 62.4% |
| Σ Spot total | Spot | 62.12M | 59.53M | +2.59M | 51.1% | 37.6% |
| Bybit | Perp | 27.91M | 15.33M | +12.58M | 64.5% | 13.4% |
| Hyperliquid | Perp | 2.93M | 11.33M | -8.41M | 20.5% | 4.4% |
| Binance | Spot | 20.69M | 12.54M | +8.15M | 62.3% | 10.3% |
| Bybit | Spot | 36.66M | 41.98M | -5.32M | 46.6% | 24.3% |
| OKX | Perp | 18.74M | 23.82M | -5.08M | 44.0% | 13.2% |
| Binance | Perp | 52.08M | 49.53M | +2.55M | 51.3% | 31.4% |
| OKX | Spot | 2.56M | 3.03M | -478K | 45.7% | 1.7% |
| Coinbase | Spot | 2.21M | 1.98M | +238K | 52.8% | 1.3% |

**Verificación:** suma de deltas por exchange = +4,23M; futuros +1,64M + spot +2,59M = +4,23M ✓ (tolerancia 1%).

### Vista 1H — etiqueta del sitio: `In view · 10-10 07:00 – 10-10 07:00` (degenerada)

- Futures CVD · in view: **−18,83M** · Buy 101,8M · Sell 120,6M
- Spot CVD · in view: **−1,64M** · Buy 27,25M · Sell 28,89M
- Taker buy % · in view: **46,3%** (Futures 45,8% · Spot 48,5%)
- Spot vs futures: **Both selling**
- Latest divergence (Combined): Bull div, 40m ago, confirmada 12-11 17:00 (sitio) = 12-11T20:00 UTC · 46.498,1

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Vol share |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 101.8M | 120.6M | -18.83M | 45.8% | 79.8% |
| Σ Spot total | Spot | 27.25M | 28.89M | -1.64M | 48.5% | 20.2% |
| Bybit | Perp | 9.83M | 17.91M | -8.08M | 35.4% | 10.0% |
| Binance | Spot | 15.95M | 22.93M | -6.98M | 41.0% | 14.0% |
| Binance | Perp | 66.57M | 73.48M | -6.91M | 47.5% | 50.3% |
| OKX | Spot | 6.06M | 1.71M | +4.35M | 78.0% | 2.8% |
| OKX | Perp | 19.37M | 23.03M | -3.66M | 45.7% | 15.2% |
| Coinbase | Spot | 1.74M | 1.13M | +613K | 60.7% | 1.0% |
| Bybit | Spot | 3.50M | 3.12M | +375K | 52.8% | 2.4% |
| Hyperliquid | Perp | 6.03M | 6.22M | -187K | 49.2% | 4.4% |

**Verificación:** suma de deltas = −20,48M; futuros −18,83M + spot −1,64M = −20,47M ✓.

### Vista 4H — VACÍA

Etiqueta `In view · 04-05 21:00 – 04-05 21:00`. Futures CVD 0 (Buy 0 · Sell 0), Spot CVD 0, Taker buy % "—", tabla por exchange: "No data in view". Reintento a los 8 s: idéntico. Latest divergence (Combined): Bull div, 10d ago, confirmada 12-01 13:00 (sitio) = 12-01T16:00 UTC · 60.630,1. Todos los campos `cvd_4h_*` → null.

**Restauración:** la página quedó verificada en **15m** (cabecera "CVD BTC · 15m").

## B3 · Orderbook Heatmap — cuatro vistas

### B3a · Futures aggregate (5 venues)
`https://www.coinglass.com/LiquidityHeatmap/BTC?exName=agg&type=Futures` · captura 21:41:51 UTC
**BTC · Perp · Futures aggregate · 5/5 mercados · 1m**

- Last price: 46.670,0 · Bid 46.660,0 · Ask 46.670,0
- **Bid depth · 1% below: $454,1M** (9,8K BTC)
- **Ask depth · 1% above: $458,1M** (9,8K BTC)
- **Imbalance · ±1%: −0,4%** (asks heavier) · **5 min ago: −1,1%**
- Largest bid wall: **46.530 · $18,41M** · −0,28% from price · up 51s
- Largest ask wall: **47.890 · $103,8M** · +2,64% from price · up 39m
- Colour range 0 – $55,70M · Price grid 10 · Depth band ±1%

**Escalera completa (Grid 10 · Bid 46.660,0 · Ask 46.670,0 · Spread 10,0):**

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 46,890 Wall | 317 | 14.88M | 266.2M |
| 46,880 | 307 | 14.40M | 251.3M |
| 46,870 | 338 | 15.85M | 236.9M |
| 46,860 | 195 | 9.13M | 221.0M |
| 46,850 | 180 | 8.42M | 211.9M |
| 46,840 | 169 | 7.91M | 203.5M |
| 46,830 | 253 | 11.86M | 195.6M |
| 46,820 | 130 | 6.07M | 183.7M |
| 46,810 | 193 | 9.01M | 177.6M |
| 46,800 Wall | 208 | 9.74M | 168.6M |
| 46,790 | 373 | 17.47M | 158.9M |
| 46,780 Wall | 131 | 6.15M | 141.4M |
| 46,770 | 415 | 19.43M | 135.3M |
| 46,760 | 343 | 16.06M | 115.8M |
| 46,750 | 238 | 11.14M | 99.78M |
| 46,740 | 369 | 17.23M | 88.64M |
| 46,730 | 278 | 13.01M | 71.41M |
| 46,720 | 264 | 12.31M | 58.40M |
| 46,710 | 278 | 12.97M | 46.09M |
| 46,700 | 202 | 9.44M | 33.12M |
| 46,690 | 272 | 12.69M | 23.68M |
| 46,680 | 117 | 5.45M | 10.99M |
| 46,670 | 61.1 | 2.85M | 5.55M |
| 46,660 | 57.7 | 2.69M | 2.69M |
| **46,665.0 — Spread 10.0** | | | |
| 46,650 | 164 | 7.66M | 7.66M |
| 46,640 | 250 | 11.67M | 19.34M |
| 46,630 | 212 | 9.87M | 29.20M |
| 46,620 | 232 | 10.80M | 40.00M |
| 46,610 | 243 | 11.31M | 51.31M |
| 46,600 Wall | 258 | 12.04M | 63.35M |
| 46,590 | 236 | 11.01M | 74.35M |
| 46,580 | 220 | 10.26M | 84.62M |
| 46,570 | 161 | 7.49M | 92.11M |
| 46,560 | 368 | 17.15M | 109.3M |
| 46,550 | 251 | 11.71M | 121.0M |
| 46,540 Wall | 393 | 18.28M | 139.2M |
| 46,530 Wall | 396 | 18.41M | 157.7M |
| 46,520 | 297 | 13.83M | 171.5M |
| 46,510 | 238 | 11.05M | 182.5M |
| 46,500 | 147 | 6.84M | 189.4M |
| 46,490 | 311 | 14.46M | 203.8M |
| 46,480 | 131 | 6.10M | 209.9M |
| 46,470 | 196 | 9.11M | 219.0M |
| 46,460 | 158 | 7.36M | 226.4M |
| 46,450 Wall | 289 | 13.45M | 239.8M |
| 46,440 | 280 | 12.98M | 252.8M |
| 46,430 | 186 | 8.66M | 261.5M |
| 46,420 | 44.0 | 2.04M | 263.5M |

### B3b · Spot aggregate (7 venues)
`https://www.coinglass.com/LiquidityHeatmap/BTC?exName=agg&type=SPOT` · captura 21:42:11 UTC
**BTC · Spot · Spot aggregate · 7/7 mercados · 1m** (Binance, Coinbase, OKX, Bitget, Gate, Kraken, Bitfinex)

- Last price: 46.691,6 · Bid 46.680,0 · Ask 46.690,0
- **Bid depth · 1% below: $64,89M** (1,4K BTC)
- **Ask depth · 1% above: $60,50M** (1,3K BTC)
- **Imbalance · ±1%: +3,5%** (bids heavier) · **5 min ago: −0,1%**
- Largest bid wall: **46.560 · $4,48M** · −0,26% from price · up 28s
- Largest ask wall: **47.100 · $6,09M** · +0,90% from price · up 4,4h
- Colour range 0 – $5,25M

*Escalera completa no requerida en esta vista por el método.*

### B3c · Coinbase Spot BTC-USD (el libro de EE. UU.)
`https://www.coinglass.com/LiquidityHeatmap/BTC?exName=Coinbase&type=SPOT` · captura 21:42:30 UTC
**BTC-USD · Spot · Coinbase · 1m**

- Last price: 46.650,1 · Bid 46.640,0 · Ask 46.660,0
- **Bid depth · 1% below: $5,98M** (129 BTC)
- **Ask depth · 1% above: $3,52M** (75,3 BTC)
- **Imbalance · ±1%: +25,9%** (bids heavier) · **5 min ago: +8,7%**
- Largest bid wall: **46.000 · $982K** · −1,38% from price · up 40m
- Largest ask wall: **None** (umbral $1,50M) → campos ask en null, sin anomalía
- Colour range 0 – $2,34M

**Escalera completa (Grid 10 · Bid 46.640,0 · Ask 46.660,0 · Spread 20,0):**

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 46,880 | - | - | 3.40M |
| 46,870 | - | - | 3.40M |
| 46,860 | - | - | 3.40M |
| 46,850 | - | - | 3.40M |
| 46,840 | - | - | 3.40M |
| 46,830 | 5.14 | 241K | 3.40M |
| 46,820 | 4.34 | 203K | 3.16M |
| 46,810 | 2.29 | 107K | 2.96M |
| 46,800 | 2.51 | 118K | 2.85M |
| 46,790 | 1.92 | 89.8K | 2.73M |
| 46,780 | 2.87 | 134K | 2.64M |
| 46,770 | 2.21 | 103K | 2.51M |
| 46,760 | 2.84 | 133K | 2.41M |
| 46,750 | 2.47 | 115K | 2.27M |
| 46,740 | 2.67 | 125K | 2.16M |
| 46,730 | 2.50 | 117K | 2.03M |
| 46,720 | 6.15 | 287K | 1.92M |
| 46,710 | 7.36 | 344K | 1.63M |
| 46,700 | 5.50 | 257K | 1.28M |
| 46,690 | 5.51 | 257K | 1.03M |
| 46,680 | 3.76 | 176K | 771K |
| 46,670 | 7.84 | 366K | 595K |
| 46,660 | 4.91 | 229K | 229K |
| 46,650 | 0 | - | - |
| **46,650.0 — Spread 20.0** | | | |
| 46,640 | 6.95 | 324K | 324K |
| 46,630 | 4.15 | 193K | 518K |
| 46,620 | 5.22 | 244K | 761K |
| 46,610 | 6.07 | 283K | 1.04M |
| 46,600 | 5.20 | 242K | 1.29M |
| 46,590 | 2.08 | 96.8K | 1.38M |
| 46,580 | 7.46 | 347K | 1.73M |
| 46,570 | 4.73 | 220K | 1.95M |
| 46,560 | 2.78 | 130K | 2.08M |
| 46,550 | 2.19 | 102K | 2.18M |
| 46,540 | 3.49 | 162K | 2.34M |
| 46,530 | 2.30 | 107K | 2.45M |
| 46,520 | 3.22 | 150K | 2.60M |
| 46,510 | 2.36 | 110K | 2.71M |
| 46,500 | 2.53 | 118K | 2.83M |
| 46,490 | 9.16 | 426K | 3.25M |
| 46,480 | 2.24 | 104K | 3.36M |
| 46,470 | 2.04 | 94.9K | 3.45M |
| 46,460 | 2.69 | 125K | 3.58M |
| 46,450 | - | - | 3.58M |
| 46,440 | - | - | 3.58M |
| 46,430 | 2.04 | 94.5K | 3.67M |
| 46,420 | - | - | 3.67M |
| 46,410 | - | - | 3.67M |

### B3d · Binance Perp BTCUSDT (continuidad con schema 2)
`https://www.coinglass.com/LiquidityHeatmap/BTC?exName=Binance&type=Futures` · captura 21:42:50 UTC
**BTCUSDT · Perp · Binance · 1m**

- Last price: 46.646,4 · Bid 46.640,0 · Ask 46.650,0
- **Bid depth · 1% below: $125,2M** (2,7K BTC)
- **Ask depth · 1% above: $98,68M** (2,1K BTC)
- **Imbalance · ±1%: +11,9%** (bids heavier) · **5 min ago: +0,3%**
- Largest bid wall: **46.220 · $12,29M** · −0,90% from price · up 2m
- Largest ask wall: **47.270 · $13,74M** · +1,35% from price · up 2m
- Colour range 0 – $14,25M

La página quedó en esta vista, que es la de por defecto.

## B4 · Orderbook agregado
`https://www.coinglass.com/orderbook/BTC` · captura 21:43:09 UTC
**BTC 46.645,6 (−1,58%) · 6/27 markets · Step $10 · Merged · Live 314ms**

**Within 0.5% of the mid:** Bids **$254,47M** · Asks **$197,82M** · **Imbalance +12,5%** · Narrowest book ±0,000% · hora del sitio 18:43:09 (UTC-3) = 21:43:09 UTC ✓

**Merged order book — 39 levels · mid ±0,41% · 6 markets** (ladder completo):

| Precio | Size | Value | Total |
|---|---|---|---|
| 46830 | 96.9 | 4.54M | 3,521 |
| 46820 | 70.8 | 3.31M | 3,424 |
| 46810 | 127.7 | 5.98M | 3,353 |
| 46800 | 348.9 | 16.3M | 3,225 |
| 46790 | 77.1 | 3.61M | 2,877 |
| 46780 | 134.9 | 6.31M | 2,799 |
| 46770 | 441.6 | 20.7M | 2,665 |
| 46760 | 156.1 | 7.3M | 2,223 |
| 46750 | 313.8 | 14.7M | 2,067 |
| 46740 | 212.8 | 9.95M | 1,753 |
| 46730 | 181.2 | 8.47M | 1,540 |
| 46720 | 303.3 | 14.2M | 1,359 |
| 46710 | 216.2 | 10.1M | 1,056 |
| 46700 | 202.7 | 9.47M | 840 |
| 46690 | 207.9 | 9.71M | 637 |
| 46680 | 202.6 | 9.46M | 429 |
| 46670 | 133.2 | 6.22M | 226 |
| 46660 | 70.9 | 3.31M | 93 |
| 46650 | 24.9 | 1.16M | 22 |
| **46644.7 — Bid 125.4 / Ask 10.7** | | | |
| 46630 | 185.6 | 8.66M | 304 |
| 46620 | 163.5 | 7.62M | 465 |
| 46610 | 180.8 | 8.43M | 646 |
| 46600 | 291.1 | 13.6M | 937 |
| 46590 | 172.5 | 8.04M | 1,110 |
| 46580 | 268.6 | 12.5M | 1,378 |
| 46570 | 162.3 | 7.56M | 1,540 |
| 46560 | 186.9 | 8.7M | 1,727 |
| 46550 | 309.2 | 14.4M | 2,037 |
| 46540 | 280.6 | 13.1M | 2,317 |
| 46530 | 394.5 | 18.4M | 2,712 |
| 46520 | 459.5 | 21.4M | 3,171 |
| 46510 | 138.1 | 6.42M | 3,309 |
| 46500 | 172.6 | 8.03M | 3,482 |
| 46490 | 119.7 | 5.57M | 3,602 |
| 46480 | 107.0 | 4.97M | 3,709 |
| 46470 | 192.9 | 8.96M | 3,902 |
| 46460 | 131.3 | 6.1M | 4,033 |
| 46450 | 137.9 | 6.41M | 4,171 |
| 46440 | 208.8 | 9.7M | 4,380 |

▲ Within +0,5%: 4.240,99 BTC · $197,82M · ▼ Within −0,5%: 5.455,58 BTC · $254,47M · Depth Bid 56%

Mercados del matrix: Binance Futures USDT, OKX Futures USDT, Bybit Futures USDT, Hyperliquid Futures USD, Binance Futures USDC, Bybit Futures USDC.

## B5 · Large Orders
`https://www.coinglass.com/large-orderbook-statistics/BTC` · capturas 21:43:30 y 21:43:50 UTC
**BTC · Timeframe 15m · Exchanges 5/14 · Size threshold ≥$1M**

- Last price: 46.652,8 (24h −1,37%)
- **Wall imbalance bid : ask = 56 : 44** · $965M · $772M
- Nearest ask wall: 46.714,9 (+0,13% · $1,24M)
- Nearest bid wall: 46.600,0 (−0,11% · $2,77M)
- **Largest wall: $29,6M** — Bid walls 45.000,0 · antigüedad **7h 06m**
- **Open walls: 537 órdenes** · 1h placed **146** · Cancelled **0**
- Wall structure · last 12: **Balanced · net buying** ("No imbalance yet — wait for walls to build on one side")
- Imbalance window ±2% · Order book 537 · New walls 100%
- Pie de panel: ≥$1M · 10 venues · Remaining wall size Bid $965M · Ask $772M

> La lista de muros **no se transcribe**: la página solo renderiza ~35 de ~1.000 filas, todas del lado ask, y los muros viven segundos.

### By exchange — dos lecturas y verificación

Lectura 1 (21:43:30 UTC):

| Venue | Net walls | Bid walls | Ask walls | bids − asks | Cierra ≤2%? |
|---|---|---|---|---|---|
| Binance Perp | +$153M | $439M | $286M | +$153M | ✓ |
| Binance Spot | −$6.87M | $298M | $305M | −$7M | ✓ (1.9%) |
| OKX Perp | +$13.1M | $57.9M | $44.8M | +$13.1M | ✓ |
| OKX Spot | +$28.5M | $31.7M | $3.19M | +$28.51M | ✓ |
| Bybit Perp | −$2.39M | $127M | $129M | −$2M | ✗ |
| Bybit Spot | +$7.21M | $10.8M | $3.56M | +$7.24M | ✓ (0.4%) |

Lectura 2 (21:43:50 UTC, reintento tras el fallo de identidad en Bybit Perp) — **esta es la que va al frontmatter**:

| Venue | Net walls | Bid walls | Ask walls | bids − asks | Cierra ≤2%? |
|---|---|---|---|---|---|
| Binance Perp | +$143M | $435M | $292M | +$143M | ✓ |
| Binance Spot | −$6.96M | $298M | $305M | −$7M | ✓ (0.6%) |
| OKX Perp | +$12.8M | $57.5M | $44.7M | +$12.8M | ✓ |
| OKX Spot | +$28.5M | $31.7M | $3.19M | +$28.51M | ✓ |
| Bybit Perp | +$6.38M | $134M | $128M | +$6M | ✗ (6.3%) |
| Bybit Spot | +$7.21M | $10.8M | $3.56M | +$7.24M | ✓ |

**Verificación del defecto de ceros finales de CoinGlass:** en Bybit Perp ninguna multiplicación por 10 o por 100 de los tres valores cierra la identidad; el desvío es compatible con el redondeo a tres cifras significativas del display (127, 129, 134 y 128 traen ±0,5M de incertidumbre, que supera al neto). Por regla, el venue va **null** en `muros_neto_por_venue`; ambas lecturas quedan registradas acá para no perder el dato.

**Verificación de totales (lectura 1):** suma de bid walls = $964,4M vs declarado $965M ✓; suma de ask walls = $771,6M vs declarado $772M ✓.
