---
schema: 4
doc: orderflow
fecha: 2026-12-17
captura_utc_inicio: 2026-12-17T22:12:58
captura_utc_fin: 2026-12-17T22:16:30
btc_precio: 45830.4
viewport: 1600x1200
cvd_15m_ventana: "2026-12-16T00:45/2026-12-17T22:00"
cvd_15m_futuros: 565300000
cvd_15m_spot: 171100000
cvd_15m_taker_buy_pct: 50.5
cvd_15m_lectura: "Both buying"
cvd_15m_coinbase_spot_delta: -33690000
cvd_1h_ventana: "2026-12-10T09:00/2026-12-17T22:00"
cvd_1h_futuros: -61210000
cvd_1h_spot: -441300000
cvd_1h_taker_buy_pct: 49.9
cvd_1h_lectura: "Both selling"
cvd_1h_coinbase_spot_delta: -442300000
cvd_4h_ventana: "2026-11-17T16:00/2026-12-17T20:00"
cvd_4h_futuros: -10450000000
cvd_4h_spot: -1550000000
cvd_4h_taker_buy_pct: 49.6
cvd_4h_lectura: "Both selling"
cvd_4h_coinbase_spot_delta: -1260000000
cvd_mercados_seleccionados: "8/21"
footprint_15m_delta_barra: -273
footprint_15m_poc: 45800
footprint_4h_delta_in_view: 4600
footprint_4h_ventana: "2026-12-16T16:00/2026-12-17T20:00"
footprint_senal: "Bull div"
libro_futagg_bid_depth_1pct: 475900000
libro_futagg_ask_depth_1pct: 378200000
libro_futagg_imbalance_1pct: +11.4
libro_futagg_imbalance_5min_antes: +11.6
libro_futagg_muro_bid_precio: 45700
libro_futagg_muro_bid_usd: 24500000
libro_futagg_muro_ask_precio: 46500
libro_futagg_muro_ask_usd: 27230000
libro_futagg_mercados: "5/5"
libro_spotagg_bid_depth_1pct: 69070000
libro_spotagg_ask_depth_1pct: 70540000
libro_spotagg_imbalance_1pct: -1.1
libro_spotagg_imbalance_5min_antes: -8.9
libro_spotagg_muro_bid_precio: 44780
libro_spotagg_muro_bid_usd: 4590000
libro_spotagg_muro_ask_precio: 45870
libro_spotagg_muro_ask_usd: 6120000
libro_spotagg_mercados: "7/7"
libro_coinbase_bid_depth_1pct: 11650000
libro_coinbase_ask_depth_1pct: 11690000
libro_coinbase_imbalance_1pct: -0.2
libro_coinbase_imbalance_5min_antes: +2.0
libro_coinbase_muro_bid_precio: 45360
libro_coinbase_muro_bid_usd: 4710000
libro_coinbase_muro_ask_precio: 46190
libro_coinbase_muro_ask_usd: 4660000
libro_binance_bid_depth_1pct: 108600000
libro_binance_ask_depth_1pct: 104200000
libro_binance_imbalance_1pct: +2.1
libro_binance_imbalance_5min_antes: +18.6
libro_binance_muro_bid_precio: 45260
libro_binance_muro_bid_usd: 11580000
libro_binance_muro_ask_precio: 46500
libro_binance_muro_ask_usd: 12880000
libro_agregado_mercados: "6/27"
libro_agregado_bids_05pct: 210330000
libro_agregado_asks_05pct: 196420000
libro_agregado_imbalance_05pct: +3.4
muro_bid_mayor_precio: null
muro_bid_mayor_usd: null
muro_ask_mayor_precio: null
muro_ask_mayor_usd: 44600000
muro_mayor_edad: "2d 2h"
muro_cercano_bid_precio: 45860.0
muro_cercano_bid_usd: 1080000
muro_cercano_bid_dist_pct: -0.01
muro_cercano_ask_precio: 45866.3
muro_cercano_ask_usd: 1100000
muro_cercano_ask_dist_pct: +0.00
muros_bid_ask_ratio: "49:51"
muros_abiertos: 859
muros_colocados_1h: 400
muros_cancelados_1h: 2
muros_exchanges_seleccionados: "5/14"
muros_neto_por_venue:
  Binance Perp: 178000000
  Binance Spot: -28800000
  OKX Perp: -6600000
  OKX Spot: 5410000
  Bybit Perp: 53200000
  Bybit Spot: 15800000
  Coinbase Spot: -368000000
  Hyperliquid Perp: 83300000
anomalias:
  - "B5, defecto de ceros finales de CoinGlass: TRES venues necesitaron correccion x10 para cerrar la identidad neto = bids - asks. Binance Perp: ask walls de $23M a $230M (408-230=178, exacto). Binance Spot: bid walls de $31M a $310M (310-339=-29 contra -28.8, 0.7%). Bybit Perp: bid walls de $17M a $170M (170-117=53 contra +53.2, 0.4%). En los tres cerro exactamente una correccion."
  - "B5, panel 'Largest wall': muestra $44.6M rotulado 'Ask walls 744,000 - 2d 2h'. Es una orden real parada dos dias a un precio absurdo (744.000 USD, a 1.522% del precio). muro_ask_mayor_precio va null por la regla de mas de 10% de distancia. No citable como nivel relevante; para eso sirven los muros cercanos."
# schema 3 -> 4: entra el documento nuevo `doc: institucional` con todos sus campos `etf_*` ampliados, `cot_*`, `bal_*`, `opt_*` y `eq_*`; en orderflow entran `muro_cercano_bid_*` y `muro_cercano_ask_*` y `muro_ask_mayor_precio` pasa a `null` cuando el muro está a más de 10% del precio; los campos `etf_*` que ya estaban en `doc: mercado` se mantienen sin cambios para no romper la serie, y los nuevos viven solo en `doc: institucional`. Los cambios de schema 2 -> 3 siguen siendo válidos y se mantienen documentados en el historial del proyecto.
---

# CoinGlass · Order Flow · 2026-12-17

- Fecha (America/New_York al inicio de la captura): 2026-12-17
- Hora local del sitio (UTC-3): 19:12 – 19:16
- Ventana UTC: 2026-12-17T22:12:58 / 2026-12-17T22:16:30
- Método: extracción por JavaScript sobre el DOM, viewport 1600x1200, sesión verificada activa, **regla de panel cargado aplicada a las tres vistas del CVD y al footprint** (schema 4). Las métricas "in view" dependen del ancho del gráfico.
- Anomalías: 2 (ver frontmatter). Ambas son defectos conocidos de formato de CoinGlass, no de carga.

## Síntesis de order flow

- Las tres ventanas del CVD cuentan tres historias distintas y hay que leerlas por su rango, no por su nombre: en las **últimas ~45 h** (vista 15m) los futuros compraron **+565,3 M** y el spot **+171,1 M** ("Both buying"); en los **últimos 7,5 días** (vista 1H) vendieron, futuros **−61,21 M** y spot **−441,3 M**; en los **últimos 30 días** (vista 4H) la venta es masiva, futuros **−10,45 B** y spot **−1,55 B**.
- Coinbase Spot es el vendedor persistente en todas las escalas: **−33,69 M** en 45 h, **−442,3 M** en 7,5 días (el mayor delta negativo de la tabla) y **−1,26 B** en 30 días. El flujo estadounidense vende contra el rebote.
- La barra de 15m en formación muestra **delta −273 BTC** (896 compra contra 1,2 K venta) con POC en 45.800, pero el **delta in view de 4H es +4,6 K BTC**: la agresión del día fue compradora y la de los últimos minutos, vendedora.
- La profundidad pasiva está casi plana en todos los libros, un cambio respecto de horas antes: futuros agregados **+11,4%** (contra +11,6% cinco minutos antes), Binance Perp **+2,1%** (venía de +18,6%), spot agregado **−1,1%** y Coinbase **−0,2%**. El sesgo comprador del libro de perpetuos se está vaciando.
- El libro agregado de ±0,5% (B4) queda casi simétrico: bids **$210,33 M** contra asks **$196,42 M**, desbalance **+3,4%**.
- En órdenes grandes el desbalance es casi par (**49:51**, $1,37 B contra $1,43 B) pero la composición por venue vuelve a ser extrema: **Coinbase Spot neto −$368 M** (asks $524 M contra bids $156 M) contra **Binance Perp +$178 M**, **Hyperliquid +$83,3 M** y **Bybit Perp +$53,2 M**. Otra vez, el muro vendedor está en el venue estadounidense.
- Actividad de muros alta y casi sin cancelaciones: 859 abiertos, 400 colocados en 1 h y **2 cancelados**. El sitio califica la estructura de las últimas 12 como "Balanced · net buying" y agrega "No imbalance yet — wait for walls to build on one side".
- Los muros cercanos están pegados al precio por los dos lados: ask a 45.866,3 (+0,00%, $1,1 M) y bid a 45.860,0 (−0,01%, $1,08 M). No hay pared cerca de ninguno de los dos lados.
- Advertencia de dato: tres venues de B5 necesitaron la corrección de ceros finales, y el panel "Largest wall" está dominado por una orden a 744.000 USD: ninguno de esos dos se cita.

## B1 · Footprint BTC

- URL: https://www.coinglass.com/footprint/BTC
- Captura (15m): 2026-12-17T22:12:58 UTC · Captura (4H): 2026-12-17T22:13:15 UTC
- Instrumento: **BTCUSDT Perp · Binance**

### Vista 15m (por defecto) — barra EN FORMACIÓN

Barra `12-17 19:00 · 15m` (hora del sitio, UTC-3) = **2026-12-17T22:00 UTC**. Verificación obligatoria: 22:00 UTC cae dentro de los 15 minutos previos a la captura (22:12:58) ✓.

- Last price · Binance Perp: 45.811,0 (+3,92% 24h)
- Current bar Delta: **−273** · Buy 896 · Sell 1,2K
- Current bar volume: 2,1K · 32K trades · avg 0,064
- Current bar imbalances: 1 Buy · 4 Sell · Large cells 0 · ratio 300%
- Delta in view: +2,11 · ventana del sitio 12-17 17:15 – 12-17 19:00 (UTC: 2026-12-17T20:15 – 2026-12-17T22:00)
- Latest signal: Bull div (Bullish) · "Lower low, higher Cumulative Delta · 6h ago" — estadística del sitio, muestra chica, no citable

**Bar details (barra en formación):** O 45.971,4 · H 45.976,3 · L 45.762,6 · C 45.811,0 (−0,35%) · Volume 2,1K · Delta −273 (−13%) · Taker buys 896 · Taker sells 1,2K · Max Delta ≈0 · Min Delta ≈−475 · Trades 32K · Avg size 0,064 · **POC 45.800** · Value area 45.780 – 45.880 · Imbalances buy·sell 1·4 · Large-trade cells 0 · **OI change −299** · Unfinished auction: Top · Bottom

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 45,960 | 59.4 | 14.2 | -45.1 |
| 45,940 | 41.6 | 23.7 | -17.9 |
| 45,920 | 67.3 | 39.8 | -27.5 |
| 45,900 | 111 | 51.9 | -58.7 |
| 45,880 | 68.9 | 24.6 | -44.3 |
| 45,860 | 97.3 | 13.3 | -84.0 |
| 45,840 | 62.6 | 30.2 | -32.3 |
| 45,820 | 168 | 66.9 | -101 |
| 45,800 | 253 | 375 | +122 |
| 45,780 | 170 | 235 | +65.8 |
| 45,760 | 70.6 | 21.1 | -49.5 |

### Vista 4H

Barra `12-17 17:00 · 4H` (hora del sitio) = 2026-12-17T20:00 UTC, **en formación**.

- Last price: 45.809,1 (+4,06% 24h)
- Current bar Delta: −86,1 · Buy 8,4K · Sell 8,5K · volumen 17K · 369K trades · avg 0,046
- **Delta in view: +4,6K** · ventana del sitio 12-16 13:00 – 12-17 17:00 → **UTC 2026-12-16T16:00 – 2026-12-17T20:00** (~28 h, el delta del día)
- Latest signal: Bull div · "6d ago" — no citable

**Bar details 4H:** O 45.868,0 · H 46.217,7 · L 45.758,5 · C 45.809,1 (−0,13%) · Delta −86,1 (−1%) · Max Delta ≈+285 · Min Delta ≈−229 · POC 46.000 · Value area 45.800 – 46.100 · OI change −687

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 46,200 | 12.5 | 37.2 | +24.7 |
| 46,100 | 1.5K | 1.7K | +220 |
| 46,000 | 2.6K | 2.6K | -16.6 |
| 45,900 | 2.3K | 2.2K | -92.9 |
| 45,800 | 1.7K | 1.6K | -133 |
| 45,700 | 432 | 343 | -88.7 |

Temporalidad restaurada a **15m** y verificada en la cabecera.

## B2 · CVD BTC

- URL: https://www.coinglass.com/cvd/BTC
- Capturas: 15m 2026-12-17T22:13:47 UTC · 1H 2026-12-17T22:14:04 UTC · 4H 2026-12-17T22:14:20 UTC
- Mercados seleccionados en el filtro: **8/21** (igual que la corrida anterior)
- **Las tres vistas pasaron la regla de panel cargado**: ventana con inicio distinto de fin, totales distintos de cero y tabla por exchange con filas.

### Vista 15m — `In view · 12-15 21:45 – 12-17 19:00` (hora del sitio, UTC-3) = **2026-12-16T00:45 – 2026-12-17T22:00 UTC** (~45 h)

- Futures CVD · in view: **+565,3M** · Buy 37,23B · Sell 36,67B
- Spot CVD · in view: **+171,1M** · Buy 3,64B · Sell 3,47B
- Taker buy % · in view: 50,5% (Futures 50,4% · Spot 51,2%)
- Lectura del sitio: **"Both buying"**
- Latest divergence · Combined: Bear div, 8h ago, confirmado 12-17 10:45 · 45.533,1 (hora del sitio) — no citable

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Vol share |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 37.23B | 36.67B | +565.3M | 50.4% | 91.2% |
| Σ Spot total | Spot | 3.64B | 3.47B | +171.1M | 51.2% | 8.8% |
| Binance | Spot | 1.45B | 1.23B | +213.9M | 54.0% | 3.3% |
| OKX | Perp | 8.89B | 8.70B | +191.6M | 50.5% | 21.7% |
| Binance | Perp | 18.33B | 18.20B | +130.4M | 50.2% | 45.1% |
| Hyperliquid | Perp | 3.74B | 3.61B | +125.9M | 50.9% | 9.1% |
| Bybit | Perp | 6.28B | 6.16B | +117.4M | 50.5% | 15.4% |
| Coinbase | Spot | 744.3M | 778.0M | -33.69M | 48.9% | 1.9% |
| OKX | Spot | 550.0M | 565.3M | -15.26M | 49.3% | 1.4% |
| Bybit | Spot | 898.0M | 891.9M | +6.17M | 50.2% | 2.2% |

**Verificación:** futuros 191,6 + 130,4 + 125,9 + 117,4 = +565,3M = total ✓. Spot 213,9 − 33,69 − 15,26 + 6,17 = +171,1M = total ✓.

### Vista 1H — `In view · 12-10 06:00 – 12-17 19:00` = **2026-12-10T09:00 – 2026-12-17T22:00 UTC** (~7,5 días)

- Futures CVD · in view: **−61,21M** · Buy 117,1B · Sell 117,2B
- Spot CVD · in view: **−441,3M** · Buy 11,37B · Sell 11,81B
- Taker buy % · in view: 49,9% (Futures 50,0% · Spot 49,0%)
- Lectura del sitio: **"Both selling"**
- Latest divergence · Combined: Bull div, 3d ago, confirmado 12-14 04:00 — no citable

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Vol share |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 117.1B | 117.2B | -61.21M | 50.0% | 91.0% |
| Σ Spot total | Spot | 11.37B | 11.81B | -441.3M | 49.0% | 9.0% |
| Coinbase | Spot | 2.18B | 2.62B | -442.3M | 45.4% | 1.9% |
| Binance | Perp | 59.21B | 58.90B | +308.7M | 50.1% | 45.9% |
| Hyperliquid | Perp | 11.50B | 11.77B | -270.6M | 49.4% | 9.0% |
| OKX | Perp | 27.79B | 27.96B | -167.7M | 49.8% | 21.7% |
| Binance | Spot | 4.76B | 4.67B | +95.66M | 50.5% | 3.7% |
| Bybit | Spot | 2.62B | 2.71B | -85.81M | 49.2% | 2.1% |
| Bybit | Perp | 18.61B | 18.54B | +68.35M | 50.1% | 14.4% |
| OKX | Spot | 1.81B | 1.82B | -8.85M | 49.9% | 1.4% |

**Verificación:** futuros 308,7 − 270,6 − 167,7 + 68,35 = −61,25M vs −61,21M (0,07% ✓). Spot −442,3 + 95,66 − 85,81 − 8,85 = −441,3M ✓.

### Vista 4H — `In view · 11-17 13:00 – 12-17 17:00` = **2026-11-17T16:00 – 2026-12-17T20:00 UTC** (~30 días)

- Futures CVD · in view: **−10,45B** · Buy 653,0B · Sell 663,5B
- Spot CVD · in view: **−1,55B** · Buy 70,47B · Sell 72,02B
- Taker buy % · in view: 49,6% (Futures 49,6% · Spot 49,5%)
- Lectura del sitio: **"Both selling"**
- Latest divergence · Combined: Bull div, 6h ago, confirmado 12-17 09:00 — no citable

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Vol share |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 653.0B | 663.5B | -10.45B | 49.6% | 90.2% |
| Σ Spot total | Spot | 70.47B | 72.02B | -1.55B | 49.5% | 9.8% |
| Binance | Perp | 329.7B | 335.0B | -5.29B | 49.6% | 45.6% |
| Hyperliquid | Perp | 68.00B | 70.17B | -2.17B | 49.2% | 9.5% |
| OKX | Perp | 152.3B | 154.2B | -1.96B | 49.7% | 21.0% |
| Coinbase | Spot | 15.40B | 16.65B | -1.26B | 48.0% | 2.2% |
| Bybit | Perp | 103.1B | 104.1B | -1.04B | 49.7% | 14.2% |
| Binance | Spot | 28.68B | 29.15B | -471.1M | 49.6% | 4.0% |
| Bybit | Spot | 15.05B | 14.84B | +215.1M | 50.4% | 2.0% |
| OKX | Spot | 11.34B | 11.37B | -31.52M | 49.9% | 1.6% |

**Verificación:** futuros −5,29 − 2,17 − 1,96 − 1,04 = −10,46B vs −10,45B (0,1% ✓). Spot −1,26 − 0,4711 + 0,2151 − 0,03152 = −1,548B vs −1,55B ✓.

La vista 1D (~150 días) no se lee. Temporalidad restaurada a **15m** y verificada.

## B3 · Orderbook Heatmap — 4 vistas

### B3a · Futures aggregate (5/5 venues)

- URL: https://www.coinglass.com/LiquidityHeatmap/BTC?exName=agg&type=Futures
- Captura: 2026-12-17T22:14:52 UTC · BTC Perp · Futures aggregate · 1m

Last price 45.830,4 · Bid 45.810,0 · Ask 45.820,0
Bid depth 1% below **$475,9M** (10K BTC) · Ask depth 1% above **$378,2M** (8,2K BTC)
Imbalance ±1% **+11,4%** (bids heavier) · 5 min ago **+11,6%**
Largest bid wall 45.700 · $24,50M · −0,24% from price · up 2m
Largest ask wall 46.500 · $27,23M · +1,51% from price · up 5,2h
Colour range 0 – $23,77M · Price grid 10 · Depth band ±1%

**Escalera completa (`Latest book`, Grid 10 · Bid 45.810,0 · Ask 45.820,0 · Spread 10,0):**

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 46,040 | 251 | 11.54M | 211.2M |
| 46,030 | 155 | 7.15M | 199.7M |
| 46,020 | 197 | 9.06M | 192.5M |
| 46,010 | 85.5 | 3.93M | 183.5M |
| 46,000 | 275 | 12.67M | 179.5M |
| 45,990 | 132 | 6.09M | 166.9M |
| 45,980 | 171 | 7.85M | 160.8M |
| 45,970 | 204 | 9.36M | 152.9M |
| 45,960 | 201 | 9.22M | 143.6M |
| 45,950 | 117 | 5.36M | 134.4M |
| 45,940 | 342 | 15.70M | 129.0M |
| 45,930 | 65.1 | 2.99M | 113.3M |
| 45,920 | 268 | 12.29M | 110.3M |
| 45,910 | 236 | 10.84M | 98.03M |
| 45,900 | 335 | 15.38M | 87.18M |
| 45,890 | 215 | 9.87M | 71.80M |
| 45,880 | 257 | 11.81M | 61.92M |
| 45,870 | 276 | 12.64M | 50.11M |
| 45,860 | 286 | 13.12M | 37.47M |
| 45,850 | 217 | 9.95M | 24.35M |
| 45,840 | 125 | 5.74M | 14.40M |
| 45,830 | 67.8 | 3.11M | 8.66M |
| 45,820 | 38.4 | 1.76M | 5.55M |
| 45,810 | 82.8 | 3.79M | 3.79M |
| *45,815.0 · Spread 10.0* | | | |
| 45,800 | 250 | 11.47M | 11.47M |
| 45,790 | 253 | 11.60M | 23.07M |
| 45,780 | 416 | 19.06M | 42.13M |
| 45,770 | 224 | 10.27M | 52.41M |
| 45,760 | 268 | 12.26M | 64.67M |
| 45,750 | 349 | 15.98M | 80.65M |
| 45,740 **Wall** | 313 | 14.33M | 94.99M |
| 45,730 **Wall** | 464 | 21.21M | 116.2M |
| 45,720 **Wall** | 337 | 15.40M | 131.6M |
| 45,710 | 214 | 9.79M | 141.4M |
| 45,700 **Wall** | 536 | 24.50M | 165.9M |
| 45,690 | 240 | 10.96M | 176.8M |
| 45,680 | 233 | 10.65M | 187.5M |
| 45,670 | 206 | 9.43M | 196.9M |
| 45,660 | 186 | 8.48M | 205.4M |
| 45,650 | 212 | 9.66M | 215.1M |
| 45,640 | 114 | 5.19M | 220.3M |
| 45,630 | 284 | 12.98M | 233.2M |
| 45,620 | 227 | 10.37M | 243.6M |
| 45,610 | 333 | 15.20M | 258.8M |
| 45,600 | 181 | 8.26M | 267.1M |
| 45,590 **Wall** | 368 | 16.80M | 283.9M |
| 45,580 | 239 | 10.88M | 294.7M |
| 45,570 | 79.3 | 3.62M | 298.4M |

### B3b · Spot aggregate (7/7 venues)

- URL: https://www.coinglass.com/LiquidityHeatmap/BTC?exName=agg&type=SPOT
- Captura: 2026-12-17T22:15:11 UTC · BTC Spot · Spot aggregate · 1m

Last price 45.845,7 · Bid 45.850,0 · Ask 45.860,0
Bid depth 1% below **$69,07M** (1,5K BTC) · Ask depth 1% above **$70,54M** (1,5K BTC)
Imbalance ±1% **−1,1%** (asks heavier) · 5 min ago **−8,9%**
Largest bid wall 44.780 · $4,59M · −2,33% from price · up 2,9h
Largest ask wall 45.870 · $6,12M · +0,04% from price · up 1m
Colour range 0 – $4,57M

### B3c · Coinbase Spot BTC-USD — el libro de EE. UU.

- URL: https://www.coinglass.com/LiquidityHeatmap/BTC?exName=Coinbase&type=SPOT
- Captura: 2026-12-17T22:15:30 UTC · BTC-USD Spot · Coinbase · 1m

Last price 45.796,4 · Bid 45.790,0 · Ask 45.810,0
Bid depth 1% below **$11,65M** (256 BTC) · Ask depth 1% above **$11,69M** (254 BTC)
Imbalance ±1% **−0,2%** (asks heavier) · 5 min ago **+2,0%**
Largest bid wall 45.360 · $4,71M · −0,95% from price · up 7m
Largest ask wall 46.190 · $4,66M · +0,86% from price · up 9m
Colour range 0 – $2,90M

**Escalera completa (`Latest book`, Grid 10 · Bid 45.790,0 · Ask 45.810,0 · Spread 20,0):**

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 46,030 | - | - | 5.99M |
| 46,020 | 13.0 | 597K | 5.99M |
| 46,010 | - | - | 5.39M |
| 46,000 | - | - | 5.39M |
| 45,990 | 4.58 | 211K | 5.39M |
| 45,980 | - | - | 5.18M |
| 45,970 | 4.62 | 212K | 5.18M |
| 45,960 | 2.38 | 109K | 4.97M |
| 45,950 | 14.4 | 661K | 4.86M |
| 45,940 | 2.54 | 117K | 4.20M |
| 45,930 | 3.98 | 183K | 4.08M |
| 45,920 | 14.9 | 684K | 3.90M |
| 45,910 | 2.36 | 108K | 3.21M |
| 45,900 | 8.60 | 395K | 3.10M |
| 45,890 | 2.88 | 132K | 2.71M |
| 45,880 | 4.56 | 209K | 2.58M |
| 45,870 | 8.57 | 393K | 2.37M |
| 45,860 | 5.03 | 231K | 1.97M |
| 45,850 | 4.80 | 220K | 1.74M |
| 45,840 | 9.06 | 415K | 1.52M |
| 45,830 | 11.8 | 539K | 1.11M |
| 45,820 | 8.62 | 395K | 569K |
| 45,810 | 3.79 | 174K | 174K |
| 45,800 | 0 | - | - |
| *45,800.0 · Spread 20.0* | | | |
| 45,790 | 1.19 | 54.5K | 54.5K |
| 45,780 | 5.03 | 230K | 285K |
| 45,770 | 8.48 | 388K | 673K |
| 45,760 | 6.55 | 300K | 973K |
| 45,750 | 8.51 | 389K | 1.36M |
| 45,740 | 5.12 | 234K | 1.60M |
| 45,730 | 4.22 | 193K | 1.79M |
| 45,720 | 5.20 | 238K | 2.03M |
| 45,710 | - | - | 2.03M |
| 45,700 | 2.72 | 124K | 2.15M |
| 45,690 | 8.00 | 366K | 2.52M |
| 45,680 | 2.77 | 127K | 2.64M |
| 45,670 | 2.41 | 110K | 2.75M |
| 45,660 | 12.0 | 550K | 3.30M |
| 45,650 | 2.58 | 118K | 3.42M |
| 45,640 | 2.40 | 109K | 3.53M |
| 45,630 | 14.0 | 641K | 4.17M |
| 45,620 | 13.1 | 598K | 4.77M |
| 45,610 | - | - | 4.77M |
| 45,600 | - | - | 4.77M |
| 45,590 | 1.47 | 67.1K | 4.84M |
| 45,580 | 2.08 | 94.8K | 4.93M |
| 45,570 | 12.2 | 554K | 5.49M |
| 45,560 | - | - | 5.49M |

### B3d · Binance Perp BTCUSDT (vista por defecto)

- URL: https://www.coinglass.com/LiquidityHeatmap/BTC?exName=Binance&type=Futures
- Captura: 2026-12-17T22:15:50 UTC · BTCUSDT Perp · Binance · 1m

Last price 45.844,6 · Bid 45.840,0 · Ask 45.850,0
Bid depth 1% below **$108,6M** (2,4K BTC) · Ask depth 1% above **$104,2M** (2,3K BTC)
Imbalance ±1% **+2,1%** (bids heavier) · 5 min ago **+18,6%**
Largest bid wall 45.260 · $11,58M · −1,27% from price · up 50s
Largest ask wall 46.500 · $12,88M · +1,44% from price · **up 6,3h**
Colour range 0 – $16,85M

La página queda en esta vista, que es la de por defecto.

## B4 · Orderbook agregado

- URL: https://www.coinglass.com/orderbook/BTC
- Captura: 2026-12-17T22:16:10 UTC

Precio 45.853,0 (+4,03%) · **6/27 markets** · Step $10 · Merged order book: **39 niveles · mid ±0,41% · 6 markets** · Bid 52%

**Within 0.5% of the mid:** Bids **$210,33M** · Asks **$196,42M** · **Imbalance +3,4%** · Narrowest book ±0,000% · 19:16:09 (hora del sitio, UTC-3)
Desde el ladder: ▲ Within +0,5%: 4.283,73 BTC · $196,42M · ▼ Within −0,5%: 4.587,21 BTC · $210,33M

**Ladder fusionado completo** (Bid198,0 / Ask20,4 en el mid 45.852,1):

| Precio | Size | Value | Total |
|---|---|---|---|
| 46030 | 65.2 | 3M | 3,365 |
| 46020 | 51.3 | 2.36M | 3,299 |
| 46010 | 107.5 | 4.94M | 3,248 |
| 46000 | 179.7 | 8.26M | 3,141 |
| 45990 | 101.8 | 4.68M | 2,961 |
| 45980 | 301.6 | 13.9M | 2,859 |
| 45970 | 266.3 | 12.2M | 2,558 |
| 45960 | 227.7 | 10.5M | 2,291 |
| 45950 | 217.4 | 9.99M | 2,064 |
| 45940 | 218.1 | 10M | 1,846 |
| 45930 | 191.3 | 8.79M | 1,628 |
| 45920 | 367.1 | 16.9M | 1,437 |
| 45910 | 241.8 | 11.1M | 1,070 |
| 45900 | 304.6 | 14M | 828 |
| 45890 | 202.6 | 9.3M | 523 |
| 45880 | 143.7 | 6.6M | 321 |
| 45870 | 112.5 | 5.16M | 177 |
| 45860 | 68.0 | 3.12M | 65 |
| 45850 | 143.3 | 6.57M | 34 |
| *45852.1 · Bid 198.0 / Ask 20.4* | | | |
| 45830 | 189.8 | 8.7M | 374 |
| 45820 | 169.0 | 7.74M | 536 |
| 45810 | 142.3 | 6.52M | 677 |
| 45800 | 181.7 | 8.32M | 859 |
| 45790 | 193.5 | 8.86M | 1,052 |
| 45780 | 189.7 | 8.69M | 1,242 |
| 45770 | 229.3 | 10.5M | 1,471 |
| 45760 | 233.0 | 10.7M | 1,704 |
| 45750 | 396.1 | 18.1M | 2,100 |
| 45740 | 323.7 | 14.8M | 2,424 |
| 45730 | 170.0 | 7.77M | 2,594 |
| 45720 | 99.0 | 4.53M | 2,693 |
| 45710 | 272.6 | 12.5M | 2,965 |
| 45700 | 181.1 | 8.28M | 3,147 |
| 45690 | 142.1 | 6.49M | 3,289 |
| 45680 | 74.8 | 3.42M | 3,363 |
| 45670 | 69.0 | 3.15M | 3,433 |
| 45660 | 96.9 | 4.42M | 3,529 |
| 45650 | 153.9 | 7.03M | 3,683 |
| 45640 | 229.4 | 10.5M | 3,913 |

Mercados del market matrix: Binance Futures USDT, OKX Futures USDT, Bybit Futures USDT, Hyperliquid Futures USD, Binance Futures USDC, Bybit Futures USDC.

## B5 · Large Orders

- URL: https://www.coinglass.com/large-orderbook-statistics/BTC
- Captura: 2026-12-17T22:16:30 UTC

**Configuración:** Symbol BTC · Timeframe 15m · Exchanges **5/14** · Size threshold **≥$1M**

- Last price 45.864,7 (+4,00% 24h)
- **Wall imbalance bid : ask 49 : 51** · $1,37B · $1,43B
- **Nearest ask wall 45.866,3 (+0,00% · $1,1M)** · **Nearest bid wall 45.860,0 (−0,01% · $1,08M)** ← los muros citables
- Largest wall $44,6M, rotulado "Ask walls 744,000 · 2d 2h": **el panel mide el muro mayor sin límite de distancia, así que lo domina una orden lejana (744.000 USD, a +1.522% del precio): no citable como nivel relevante.** Precio en `null` por la regla de >10%.
- **Open walls 859 orders** · 1h placed **400** · Cancelled **2**
- Wall structure · last 12: "Balanced · net buying" — "No imbalance yet — wait for walls to build on one side"
- Imbalance window ±2% · Open 859 / History 475 / Watchlist 0 · "≥ $1M · 10 venues · Remaining wall size Bid $1,37B · Ask $1,43B"

**No se transcribe la lista de muros:** la página sólo renderiza ~35 de ~1.000 filas y los muros viven segundos.

### By exchange · Open walls per exchange (con verificación de identidad)

| Venue | Net walls (sitio) | Bid walls | Ask walls | Bid − Ask | ¿Cierra? |
|---|---|---|---|---|---|
| Binance Perp | +$178M | $408M | $23M → **$230M** | +$178M | ✓ tras corregir asks ×10 (exacto) |
| Binance Spot | −$28.8M | $31M → **$310M** | $339M | −$29M | ✓ tras corregir bids ×10 (0,7%) |
| OKX Perp | −$6.6M | $36.2M | $42.8M | −$6.6M | ✓ |
| OKX Spot | +$5.41M | $5.41M | $0 | +$5.41M | ✓ |
| Bybit Perp | +$53.2M | $17M → **$170M** | $117M | +$53M | ✓ tras corregir bids ×10 (0,4%) |
| Bybit Spot | +$15.8M | $19.3M | $3.53M | +$15.77M | ✓ |
| Coinbase Spot | −$368M | $156M | $524M | −$368M | ✓ |
| Hyperliquid Perp | +$83.3M | $262M | $178M | +$84M | ✓ (0,8%) |

**Los ocho venues cierran la identidad**, tres de ellos tras aplicar la corrección de ceros finales de CoinGlass. En los tres casos cerró exactamente una de las correcciones probadas (×10 y ×100 sobre cada valor entero), así que se usan los valores corregidos según la regla del método.

Ninguna sección de este archivo recomienda operaciones, precios objetivo, entradas ni salidas.
