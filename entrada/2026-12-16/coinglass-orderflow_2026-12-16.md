---
schema: 3
doc: orderflow
fecha: 2026-12-16
captura_utc_inicio: 2026-12-16T21:38:49Z
captura_utc_fin: 2026-12-16T21:42:00Z
btc_precio: 44018.9
viewport: 1600x1200
cvd_15m_ventana: 2026-12-15T00:15/2026-12-16T21:30
cvd_15m_futuros: -48190000
cvd_15m_spot: -226000000
cvd_15m_taker_buy_pct: 49.8
cvd_15m_lectura: "Both selling"
cvd_15m_coinbase_spot_delta: -189200000
cvd_1h_ventana: 2026-12-09T08:00/2026-12-16T21:00
cvd_1h_futuros: 22410000
cvd_1h_spot: -683900000
cvd_1h_taker_buy_pct: 49.9
cvd_1h_lectura: "Perp-driven"
cvd_1h_coinbase_spot_delta: -423700000
cvd_4h_ventana: 2026-11-16T16:00/2026-12-16T20:00
cvd_4h_futuros: -11160000000
cvd_4h_spot: -1510000000
cvd_4h_taker_buy_pct: 49.6
cvd_4h_lectura: "Both selling"
cvd_4h_coinbase_spot_delta: -1280000000
cvd_mercados_seleccionados: "8"
footprint_15m_delta_barra: 141
footprint_15m_poc: 44000
footprint_4h_delta_in_view: 3200
footprint_4h_ventana: 2026-12-15T16:00/2026-12-16T20:00
footprint_senal: "Trapped shorts · Bullish · Failed breakdown · 3h ago"
libro_futagg_bid_depth_1pct: 512100000
libro_futagg_ask_depth_1pct: 487300000
libro_futagg_imbalance_1pct: +2.5
libro_futagg_imbalance_5min_antes: +3.1
libro_futagg_muro_bid_precio: 43370
libro_futagg_muro_bid_usd: 25730000
libro_futagg_muro_ask_precio: 44270
libro_futagg_muro_ask_usd: 19610000
libro_futagg_mercados: "5/5"
libro_spotagg_bid_depth_1pct: 66740000
libro_spotagg_ask_depth_1pct: 66600000
libro_spotagg_imbalance_1pct: +0.1
libro_spotagg_imbalance_5min_antes: -14.5
libro_spotagg_muro_bid_precio: 43960
libro_spotagg_muro_bid_usd: 6820000
libro_spotagg_muro_ask_precio: 44040
libro_spotagg_muro_ask_usd: 6170000
libro_spotagg_mercados: "7/7"
libro_coinbase_bid_depth_1pct: 4870000
libro_coinbase_ask_depth_1pct: 4030000
libro_coinbase_imbalance_1pct: +9.4
libro_coinbase_imbalance_5min_antes: +11.2
libro_coinbase_muro_bid_precio: null
libro_coinbase_muro_bid_usd: null
libro_coinbase_muro_ask_precio: null
libro_coinbase_muro_ask_usd: null
libro_binance_bid_depth_1pct: 109000000
libro_binance_ask_depth_1pct: 134200000
libro_binance_imbalance_1pct: -10.3
libro_binance_imbalance_5min_antes: +13.8
libro_binance_muro_bid_precio: 43430
libro_binance_muro_bid_usd: 15420000
libro_binance_muro_ask_precio: 44390
libro_binance_muro_ask_usd: 11340000
libro_agregado_mercados: "6/27"
libro_agregado_bids_05pct: 258430000
libro_agregado_asks_05pct: 228950000
libro_agregado_imbalance_05pct: +6.0
muro_bid_mayor_precio: null
muro_bid_mayor_usd: null
muro_ask_mayor_precio: 744000
muro_ask_mayor_usd: 44600000
muro_mayor_edad: "1d 2h"
muros_bid_ask_ratio: "51:49"
muros_abiertos: 888
muros_colocados_1h: 614
muros_cancelados_1h: 0
muros_exchanges_seleccionados: "5/14"
muros_neto_por_venue:
  Binance Perp: 208000000
  Binance Spot: -14200000
  OKX Perp: 18400000
  OKX Spot: -4180000
  Bybit Perp: 72400000
  Bybit Spot: 15800000
  Coinbase Spot: -368000000
  Hyperliquid Perp: 131000000
anomalias:
  - "Sesion de CoinGlass cerrada (la barra muestra 'Login'). No afecta a ningun campo de este archivo, pero si al de liquidaciones."
  - "B5 defecto de ceros finales de CoinGlass, corregido: Binance Perp 'Bid walls $41M' -> $410M (x10); con ese valor la identidad neto = bids - asks cierra exacto (410 - 202 = 208)."
  - "B5 defecto de ceros finales, corregido: Coinbase Spot 'Bid walls $15M' -> $150M (x10); identidad exacta (150 - 518 = -368)."
  - "B5 defecto de ceros finales, corregido: Hyperliquid Perp 'Bid walls $36M' -> $360M (x10); identidad 360 - 228 = 132 vs neto declarado 131 (0.76%, dentro de 2%)."
  - "Validacion cruzada de las tres correcciones: la suma de bid walls corregidos da 1498.16M, y el pie del panel declara 'Remaining wall size Bid $1.50B'. La suma de ask walls da 1438.15M vs 'Ask $1.44B'. Las correcciones cierran contra el total independiente del panel."
  - "B5: el pie de la lista declara '10 venues' mientras que el panel 'By exchange' lista 8 y la configuracion declara '5/14 exchanges'. Los tres numeros no coinciden entre si. Se transcribe lo que se ve; muros_neto_por_venue cubre los 8 venues listados."
  - "B5: el panel 'Largest wall' muestra '$44.6M / Ask walls 744,000 / 1d 2h'. El precio 744,000 esta muy lejos del precio actual (44.019) y no hay lado bid equivalente declarado. Se transcribe tal cual; muro_bid_mayor_precio y _usd van null porque el panel no declara el mayor muro bid por separado."
  - "B5: muros_colocados_1h se movio de 616 a 614 entre dos lecturas separadas por ~20 s (panel en vivo). Se registra la ultima lectura."
  - "B4: el panel declara '6/27 markets'; en la serie de schema 2 el denominador era 26. El denominador del sitio cambio de 26 a 27."
  - "B3c Coinbase Spot: 'Largest bid wall' y 'Largest ask wall' dicen 'None' con umbral $1.50M. Van null sin anomalia de dato (no hay muro sobre el umbral); se registra aqui solo para trazabilidad."
  - "B1: el 'Delta in view' de la vista 15m cubre 12-16 19:45-21:30 UTC (~1.75 h), bastante menos que las ~37 h medidas el 22-nov con otro ancho de pane. La ventana se transcribe tal cual: es parte del dato."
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

# CoinGlass · Order Flow — 2026-12-16

- **Fecha:** 2026-12-16 (America/New_York al inicio de la captura)
- **Hora local de captura:** 18:38–18:42 (UTC-3)
- **Ventana UTC:** 2026-12-16T21:38:49Z / 2026-12-16T21:42:00Z
- **Método:** extracción por JavaScript sobre el DOM. Las tablas de CVD por exchange y de Large Orders por exchange no son `<table>`: se leyeron con `__txt`.
- **Viewport:** 1600×1200
- **Anomalías:** 11 (ver frontmatter). Las tres correcciones del defecto de ceros finales de B5 quedaron validadas contra el total independiente del panel.

## Síntesis de order flow

- **El vendedor manda en todas las ventanas largas.** CVD 4H (in view 11-16 16:00 – 12-16 20:00 UTC, ~30 días): futuros −11,16B y spot −1,51B, ambos vendiendo. CVD 15m (in view 12-15 00:15 – 12-16 21:30 UTC): futuros −48,19M y spot −226,0M, ambos vendiendo.
- **El spot estadounidense es el peor de la foto.** Coinbase Spot aporta −1,28B de delta en la ventana de 30 días, −423,7M en la de 7,5 días y −189,2M en la de ~45 h. Es, por lejos, el mayor delta negativo individual del panel y es consistente con la racha de 84 días de Coinbase Premium negativo.
- **La ventana intermedia contradice a las otras dos.** CVD 1H (in view 12-09 08:00 – 12-16 21:00 UTC) tiene futuros en **+22,41M** y lo rotula "Perp-driven": perpetuos comprando, spot vendiendo. En esa semana Binance Perp aportó +695,6M solo.
- **Agresión inmediata al alza contra libro inclinado a la venta.** El footprint de 15m muestra delta +141 en la barra en formación, POC 44.000, y la señal "Trapped shorts / Bullish / Failed breakdown" de hace 3 h; el footprint de 4H acumula +3,2K de delta in view. Mientras tanto Binance Perp tiene el libro ±1% inclinado a la venta (−10,3%).
- **Los cuatro libros no coinciden y eso es lo normal.** Futuros agregados +2,5% (bids más pesados), spot agregado +0,1% (plano), Coinbase Spot +9,4% (bids más pesados), Binance Perp −10,3% (asks más pesados). El agregado de B4, con otra selección de venues y banda ±0,5%, da +6,0%.
- **El libro se está moviendo rápido.** Binance Perp pasó de +13,8% hace 5 minutos a −10,3% ahora: 24 puntos de giro. Spot agregado pasó de −14,5% a +0,1%: 14,6 puntos en el otro sentido. La profundidad pasiva no está asentada.
- **Los muros grandes están arriba, no abajo.** Con los montos corregidos, los asks ≥$1M suman $1,44B frente a $1,50B de bids, pero la concentración por venue es asimétrica: Coinbase Spot tiene −$368M de neto (bids $150M contra asks $518M) y Hyperliquid Perp +$131M. Coinbase es el venue que pone oferta pasiva arriba del precio.
- **Nada de esto fue cancelado.** 888 muros abiertos, 614 colocados en la última hora y **0 cancelados**: los muros se están sosteniendo, no retirando. El sitio rotula la estructura de los últimos 12 como "Balanced · net buying".
- Advertencia de dato: el panel de B5 declara tres cantidades de venues distintas entre sí (5/14 en configuración, 8 en la tabla por venue, 10 en el pie). No se puede afirmar qué venues están fuera.
- Lo que NO se puede afirmar: que el spot esté capitulando. El spot agregado tiene bids y asks ±1% casi exactamente iguales ($66,74M contra $66,60M) — el libro spot está plano, lo que cae es el flujo agresivo, no la profundidad.

## B1 · Footprint BTC

`https://www.coinglass.com/footprint/BTC` · captura 2026-12-16T21:38:49Z (15m) y 21:39:06Z (4H)

**Instrumento: BTCUSDT Perp · Binance**

### Vista 15m (por defecto)

Last price 44.027,8 (−2,79% 24 h) · Bid/Ask del momento de lectura.

| Campo | Valor |
|---|---|
| Current bar Delta | +141 (Buy 893 · Sell 752) |
| Current bar volume | 1.6K (36K trades · avg 0.046) |
| Current bar imbalances | 1 Buy · 0 Sell (Large cells 0 · ratio 300%) |
| Delta in view | +1.6K |
| Ventana in view | 12-16 16:45 – 12-16 18:30 (hora del sitio, UTC-3) = 2026-12-16T19:45Z – 21:30Z |
| Latest signal | Trapped shorts · Bullish · Failed breakdown · 3h ago |

**Barra de cabecera — 12-16 18:30 · 15m (hora del sitio, UTC-3) = 21:30Z — EN FORMACIÓN**

| Campo | Valor |
|---|---|
| OHLC | O 43,936.1 · H 44,095.4 · L 43,927.7 · C 44,027.8 (+0.21%) |
| Volume | 1.6K |
| Delta | +141 (+9%) |
| Taker buys / sells | 893 / 752 |
| Max Delta / Min Delta | ≈+150 / ≈−9.43 |
| Trades / Avg size | 36K / 0.046 |
| POC | 44,000 |
| Value area | 43,940 – 44,040 |
| Imbalances buy·sell | 1 · 0 |
| Large-trade cells | 0 |
| OI change | +141 |
| Unfinished auction | Top · Bottom |

**Perfil de la barra en formación**

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 44,080 | 43.2 | 15.6 | −27.6 |
| 44,060 | 35.3 | 66.9 | +31.5 |
| 44,040 | 53.7 | 57.3 | +3.60 |
| 44,020 | 125 | 140 | +15.2 |
| 44,000 | 154 | 140 | −14.4 |
| 43,980 | 89.6 | 146 | +56.3 |
| 43,960 | 118 | 148 | +29.5 |
| 43,940 | 105 | 154 | +48.9 |
| 43,920 | 27.6 | 25.8 | −1.89 |

> **Verificación de hora obligatoria:** la barra de 15m en formación es 12-16 18:30 hora del sitio (UTC-3). +3 h = 2026-12-16T21:30Z. `captura_utc` de esta sección es 21:38:49Z, por lo que la barra cae dentro de los 15 minutos previos ✓ La conversión UTC-3 → UTC queda validada para esta corrida.

### Vista 4H

| Campo | Valor |
|---|---|
| Current bar Delta | +42.2 (Buy 12K · Sell 12K) |
| Current bar volume | 24K (519K trades · avg 0.046) |
| Delta in view | **+3.2K** |
| Ventana in view | 12-15 13:00 – 12-16 17:00 (hora del sitio, UTC-3) = 2026-12-15T16:00Z – 2026-12-16T20:00Z (~28 h) |
| Latest signal | Bull div · Bullish · Lower low, higher Cumulative Delta · 5d ago |

**Barra 12-16 17:00 · 4H (sitio, UTC-3) = 20:00Z — EN FORMACIÓN**: O 43,775.5 · H 44,164.7 · L 43,694.1 · C 44,031.9 (+0.59%) · Volume 24K · Delta +42.2 (+0%) · Taker buys 12K · Taker sells 12K · Max Delta ≈+46.4 · Min Delta ≈−1.5K · Trades 519K · POC **43,700** · Value area 43,700 – 44,000 · Imbalances 1·0 · Large-trade cells 0 · **OI change −959** · Unfinished auction Top · Bottom

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 44,100 | 222 | 385 | +163 |
| 44,000 | 1.0K | 1.4K | +373 |
| 43,900 | 1.9K | 2.7K | +812 |
| 43,800 | 3.9K | 3.9K | +12.2 |
| 43,700 | 4.8K | 3.5K | −1.3K |
| 43,600 | 54.2 | 22.0 | −32.2 |

Restaurado a 15m al terminar: cabecera verificada en `15m` ✓

## B2 · CVD BTC

`https://www.coinglass.com/cvd/BTC` · captura 2026-12-16T21:39:33Z (15m), 21:39:50Z (1H), 21:40:05Z (4H)

**Cada vista mide su RANGO VISIBLE, no una barra.** La línea `In view` es parte del dato.

### Vista 15m — in view 12-14 21:15 – 12-16 18:30 (sitio) = 2026-12-15T00:15Z – 2026-12-16T21:30Z

| Panel | Valor |
|---|---|
| Futures CVD · in view | **−48.19M** (Buy 40.97B · Sell 41.02B) |
| Spot CVD · in view | **−226.0M** (Buy 4.00B · Sell 4.23B) |
| Taker buy % · in view | 49.8% (Futures 50.0% · Spot 48.6%) |
| Spot vs futures | **Both selling** — Spot and futures both net selling |
| Latest divergence · Combined | Bull div · 1h ago · Confirmed 12-16 16:30 (sitio) = 19:30Z · 43,628.2 |
| Taker flow, last 60s | Net +265K (Buys 475K · Sells 210K) |

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 40.97B | 41.02B | −48.19M | 50.0% | 90.9% |
| Σ Spot total | Spot | 4.00B | 4.23B | −226.0M | 48.6% | 9.1% |
| Binance | Perp | 20.44B | 20.16B | +274.4M | 50.3% | 45.0% |
| Coinbase | Spot | 796.5M | 985.7M | −189.2M | 44.7% | 2.0% |
| Hyperliquid | Perp | 3.94B | 4.07B | −130.1M | 49.2% | 8.9% |
| Bybit | Perp | 6.87B | 6.98B | −101.6M | 49.6% | 15.4% |
| OKX | Perp | 9.72B | 9.81B | −90.92M | 49.8% | 21.6% |
| OKX | Spot | 617.6M | 703.2M | −85.59M | 46.8% | 1.5% |
| Binance | Spot | 1.71B | 1.65B | +63.28M | 50.9% | 3.7% |
| Bybit | Spot | 877.7M | 892.3M | −14.53M | 49.6% | 2.0% |

**Verificación:** suma de deltas por exchange = −274,26M vs futuros + spot = −274,19M → 0,03% ✓

### Vista 1H — in view 12-09 05:00 – 12-16 18:00 (sitio) = 2026-12-09T08:00Z – 2026-12-16T21:00Z

| Panel | Valor |
|---|---|
| Futures CVD · in view | **+22.39M** (Buy 125.6B · Sell 125.6B) |
| Spot CVD · in view | **−683.8M** (Buy 12.11B · Sell 12.79B) |
| Taker buy % · in view | 49.9% (Futures 50.0% · Spot 48.6%) |
| Spot vs futures | **Perp-driven** — Futures net buying · spot net selling |
| Latest divergence · Combined | Bull div · 2d ago · Confirmed 12-14 04:00 (sitio) = 07:00Z · 47,317.2 |

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 125.6B | 125.6B | +22.41M | 50.0% | 91.0% |
| Σ Spot total | Spot | 12.11B | 12.79B | −683.9M | 48.6% | 9.0% |
| Binance | Perp | 63.74B | 63.04B | +695.6M | 50.3% | 45.9% |
| Coinbase | Spot | 2.49B | 2.91B | −423.7M | 46.1% | 2.0% |
| Hyperliquid | Perp | 12.23B | 12.60B | −368.5M | 49.3% | 9.0% |
| OKX | Perp | 29.88B | 30.10B | −218.7M | 49.8% | 21.7% |
| Binance | Spot | 5.11B | 5.32B | −207.3M | 49.0% | 3.8% |
| Bybit | Perp | 19.75B | 19.83B | −86.10M | 49.9% | 14.3% |
| Bybit | Spot | 2.53B | 2.60B | −67.91M | 49.3% | 1.9% |
| OKX | Spot | 1.97B | 1.96B | +15.02M | 50.2% | 1.4% |

**Verificación:** suma de deltas = −661,59M vs totales −661,49M → 0,015% ✓

### Vista 4H — in view 11-16 13:00 – 12-16 17:00 (sitio) = 2026-11-16T16:00Z – 2026-12-16T20:00Z

| Panel | Valor |
|---|---|
| Futures CVD · in view | **−11.16B** (Buy 650.0B · Sell 661.2B) |
| Spot CVD · in view | **−1.51B** (Buy 70.70B · Sell 72.21B) |
| Taker buy % · in view | 49.6% (Futures 49.6% · Spot 49.5%) |
| Spot vs futures | **Both selling** — Spot and futures both net selling |
| Latest divergence · Combined | Bull div · 4d ago · Confirmed 12-12 05:00 (sitio) = 08:00Z · 47,646.7 |

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 650.0B | 661.2B | −11.16B | 49.6% | 90.2% |
| Σ Spot total | Spot | 70.70B | 72.21B | −1.51B | 49.5% | 9.8% |
| Binance | Perp | 328.1B | 333.8B | −5.72B | 49.6% | 45.5% |
| Hyperliquid | Perp | 67.83B | 70.05B | −2.22B | 49.2% | 9.5% |
| OKX | Perp | 151.3B | 153.5B | −2.11B | 49.7% | 21.0% |
| Coinbase | Spot | 15.42B | 16.70B | −1.28B | 48.0% | 2.2% |
| Bybit | Perp | 102.8B | 103.9B | −1.12B | 49.7% | 14.2% |
| Binance | Spot | 28.94B | 29.41B | −468.0M | 49.6% | 4.0% |
| Bybit | Spot | 14.97B | 14.71B | +260.0M | 50.4% | 2.0% |
| OKX | Spot | 11.36B | 11.39B | −24.15M | 49.9% | 1.6% |

**Verificación:** suma de deltas = −12,682B vs totales −12,67B → 0,09% ✓

Mercados seleccionados en el filtro: **8** (`Per exchange · 8 markets`). Mismo filtro que la corrida anterior. Restaurado a 15m: `CVD · BTC · 15m` y `In view · 12-14 21:15 – 12-16 18:30` ✓

## B3 · Orderbook Heatmap — 4 vistas

`https://www.coinglass.com/LiquidityHeatmap/BTC`

### B3a · Futures aggregate (5 venues) — `?exName=agg&type=Futures` · captura 2026-12-16T21:40:34Z

| Campo | Valor |
|---|---|
| Par / venue | BTC Perp · Futures aggregate · **5/5 mercados** · grid 1m |
| Last price | 43,980.4 (Bid 43,970.0 · Ask 43,980.0) |
| Bid depth · 1% below | **$512.1M** (12K BTC) |
| Ask depth · 1% above | **$487.3M** (11K BTC) |
| Imbalance · ±1% | **+2.5%** (bids heavier) |
| 5 min ago | +3.1% |
| Largest bid wall | 43,370 · $25.73M · −1.36% from price · up 10s |
| Largest ask wall | 44,270 · $19.61M · +0.68% from price · up 4m |
| Colour range | 0 – $18.42M · depth band ±1% |

**Escalera completa (Latest book · Grid 10 · Bid 43,970.0 · Ask 43,980.0 · Spread 10.0)**

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 44,200 | 334 | 14.78M | 268.6M |
| 44,190 | 112 | 4.95M | 253.8M |
| 44,180 | 330 | 14.57M | 248.8M |
| 44,170 | 243 | 10.73M | 234.3M |
| 44,160 | 314 | 13.87M | 223.5M |
| 44,150 **Wall** | 356 | 15.73M | 209.7M |
| 44,140 | 251 | 11.09M | 193.9M |
| 44,130 | 295 | 13.04M | 182.8M |
| 44,120 | 180 | 7.93M | 169.8M |
| 44,110 | 278 | 12.27M | 161.9M |
| 44,100 | 301 | 13.28M | 149.6M |
| 44,090 | 391 | 17.26M | 136.3M |
| 44,080 | 374 | 16.47M | 119.1M |
| 44,070 | 208 | 9.17M | 102.6M |
| 44,060 | 386 | 17.02M | 93.42M |
| 44,050 | 271 | 11.95M | 76.40M |
| 44,040 | 249 | 10.96M | 64.45M |
| 44,030 | 196 | 8.63M | 53.49M |
| 44,020 | 233 | 10.28M | 44.86M |
| 44,010 | 303 | 13.35M | 34.58M |
| 44,000 | 276 | 12.16M | 21.23M |
| 43,990 | 120 | 5.27M | 9.08M |
| 43,980 | 36.7 | 1.61M | 3.81M |
| 43,970 | 50.0 | 2.20M | 2.20M |
| **43,975.0 · Spread 10.0** | | | |
| 43,960 | 251 | 11.02M | 11.02M |
| 43,950 | 297 | 13.04M | 24.06M |
| 43,940 | 391 | 17.18M | 41.24M |
| 43,930 **Wall** | 324 | 14.22M | 55.46M |
| 43,920 | 321 | 14.12M | 69.58M |
| 43,910 | 394 | 17.31M | 86.89M |
| 43,900 **Wall** | 337 | 14.79M | 101.7M |
| 43,890 **Wall** | 499 | 21.89M | 123.6M |
| 43,880 **Wall** | 347 | 15.22M | 138.8M |
| 43,870 | 323 | 14.16M | 153.0M |
| 43,860 | 398 | 17.46M | 170.4M |
| 43,850 | 247 | 10.81M | 181.2M |
| 43,840 | 283 | 12.43M | 193.6M |
| 43,830 | 270 | 11.83M | 205.5M |
| 43,820 | 350 | 15.33M | 220.8M |
| 43,810 | 245 | 10.72M | 231.5M |
| 43,800 **Wall** | 333 | 14.60M | 246.1M |
| 43,790 | 257 | 11.25M | 257.4M |
| 43,780 | 929 | 40.67M | 298.1M |
| 43,770 **Wall** | 328 | 14.36M | 312.4M |
| 43,760 | 156 | 6.81M | 319.2M |
| 43,750 | 62.8 | 2.75M | 322.0M |
| 43,740 | 268 | 11.71M | 333.7M |
| 43,730 | 262 | 11.45M | 345.1M |

El nivel 43,780 con $40.67M es el mayor bloque individual de la escalera y no está marcado como Wall.

### B3b · Spot aggregate (7 venues) — `?exName=agg&type=SPOT` · captura 2026-12-16T21:40:51Z

| Campo | Valor |
|---|---|
| Par / venue | BTC Spot · Spot aggregate · **7/7 mercados** (Binance, Coinbase, OKX, Bitget, Gate, Kraken, Bitfinex) · grid 1m |
| Last price | 44,047.0 (Bid 44,000.0 · Ask 44,010.0) |
| Bid depth · 1% below | **$66.74M** (1.5K BTC) |
| Ask depth · 1% above | **$66.60M** (1.5K BTC) |
| Imbalance · ±1% | **+0.1%** (bids heavier) |
| 5 min ago | **−14.5%** |
| Largest bid wall | 43,960 · $6.82M · −0.09% from price · up 2m |
| Largest ask wall | 44,040 · $6.17M · +0.09% from price · up 50s |
| Colour range | 0 – $4.37M |

Escalera no transcrita por método (solo Futures aggregate y Coinbase Spot la llevan).

### B3c · Coinbase Spot BTC-USD — `?exName=Coinbase&type=SPOT` · captura 2026-12-16T21:41:08Z

| Campo | Valor |
|---|---|
| Par / venue | BTC-USD Spot · Coinbase · grid 1m |
| Last price | 43,991.8 (Bid 43,980.0 · Ask 44,000.0) |
| Bid depth · 1% below | **$4.87M** (111 BTC) |
| Ask depth · 1% above | **$4.03M** (91.3 BTC) |
| Imbalance · ±1% | **+9.4%** (bids heavier) |
| 5 min ago | +11.2% |
| Largest bid wall | **None** (umbral $1.50M) |
| Largest ask wall | **None** (umbral $1.50M) |
| Colour range | 0 – $2.49M |

**Escalera completa (Latest book · Grid 10 · Bid 43,980.0 · Ask 44,000.0 · Spread 20.0)**

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 44,220 | 2.05 | 90.7K | 3.33M |
| 44,210 | 1.26 | 55.8K | 3.23M |
| 44,200 | — | — | 3.18M |
| 44,190 | — | — | 3.18M |
| 44,180 | 2.35 | 104K | 3.18M |
| 44,170 | 2.06 | 91.1K | 3.08M |
| 44,160 | 2.55 | 113K | 2.98M |
| 44,150 | 3.21 | 142K | 2.87M |
| 44,140 | 3.20 | 141K | 2.73M |
| 44,130 | 2.66 | 117K | 2.59M |
| 44,120 | 2.87 | 127K | 2.47M |
| 44,110 | 5.09 | 224K | 2.34M |
| 44,100 | 3.61 | 159K | 2.12M |
| 44,090 | 2.75 | 121K | 1.96M |
| 44,080 | 3.30 | 145K | 1.84M |
| 44,070 | 6.22 | 274K | 1.69M |
| 44,060 | 7.60 | 335K | 1.42M |
| 44,050 | 4.38 | 193K | 1.09M |
| 44,040 | 4.34 | 191K | 892K |
| 44,030 | 3.61 | 159K | 701K |
| 44,020 | 5.76 | 254K | 542K |
| 44,010 | 5.23 | 230K | 288K |
| 44,000 | 1.32 | 57.9K | 57.9K |
| 43,990 | 0 | — | — |
| **43,990.0 · Spread 20.0** | | | |
| 43,980 | 2.29 | 101K | 101K |
| 43,970 | 6.81 | 300K | 400K |
| 43,960 | 12.4 | 544K | 944K |
| 43,950 | 8.20 | 360K | 1.30M |
| 43,940 | 6.20 | 273K | 1.58M |
| 43,930 | 7.25 | 318K | 1.90M |
| 43,920 | 6.07 | 267K | 2.16M |
| 43,910 | 4.41 | 194K | 2.36M |
| 43,900 | 3.77 | 165K | 2.52M |
| 43,890 | 5.09 | 223K | 2.74M |
| 43,880 | 3.34 | 147K | 2.89M |
| 43,870 | 2.78 | 122K | 3.01M |
| 43,860 | 3.94 | 173K | 3.19M |
| 43,850 | 2.57 | 113K | 3.30M |
| 43,840 | 2.65 | 116K | 3.42M |
| 43,830 | 4.69 | 205K | 3.62M |
| 43,820 | 2.63 | 115K | 3.74M |
| 43,810 | — | — | 3.74M |
| 43,800 | — | — | 3.74M |
| 43,790 | — | — | 3.74M |
| 43,780 | — | — | 3.74M |
| 43,770 | — | — | 3.74M |
| 43,760 | 1.88 | 82.2K | 3.82M |
| 43,750 | — | — | 3.82M |

El libro de EE. UU. tiene **huecos vacíos** entre 43,810 y 43,770: cinco niveles de $10 consecutivos sin una sola orden. Con $4,87M de bids a ±1%, es el libro más delgado de las cuatro vistas por dos órdenes de magnitud frente a los futuros agregados.

### B3d · Binance Perp BTCUSDT — `?exName=Binance&type=Futures` · captura 2026-12-16T21:41:25Z

| Campo | Valor |
|---|---|
| Par / venue | BTCUSDT Perp · Binance · grid 1m |
| Last price | 44,055.9 (Bid 44,050.0 · Ask 44,060.0) |
| Bid depth · 1% below | **$109.0M** (2.5K BTC) |
| Ask depth · 1% above | **$134.2M** (3.0K BTC) |
| Imbalance · ±1% | **−10.3%** (asks heavier) |
| 5 min ago | **+13.8%** |
| Largest bid wall | 43,430 · $15.42M · −1.41% from price · up 6s |
| Largest ask wall | 44,390 · $11.34M · +0.77% from price · up 9m |
| Colour range | 0 – $11.88M |

Página dejada en esta vista (Binance Perp, la vista por defecto) ✓

## B4 · Orderbook agregado

`https://www.coinglass.com/orderbook/BTC` · captura 2026-12-16T21:41:42Z

| Campo | Valor |
|---|---|
| Precio | 44,048.7 (−2.56%) |
| Mercados | **6/27 markets** |
| Step | $10 |
| Libro fusionado | 39 niveles · mid ±0.43% · 6 mercados |
| Bid share | 53% |
| Latencia | Live · 299ms |
| Hora del panel | 18:41:42 (sitio, UTC-3) = 21:41:42Z |

**Within 0.5% of the mid**: Bids **$258.43M** · Asks **$228.95M** · **Imbalance +6.0%** · Narrowest book ±0.000%

Totales del propio libro: ▲ Within +0.5%: 5,198.04 BTC · $228.95M — ▼ Within −0.5%: 5,867.34 BTC · $258.43M ✓ (coinciden con el panel)

**Ladder fusionado completo**

| Precio | Size | Value | Total |
|---|---|---|---|
| 44230 | 114.7 | 5.07M | 4,683 |
| 44220 | 293.8 | 13M | 4,568 |
| 44210 | 105.9 | 4.68M | 4,274 |
| 44200 | 337.5 | 14.9M | 4,168 |
| 44190 | 140.0 | 6.19M | 3,831 |
| 44180 | 229.7 | 10.1M | 3,691 |
| 44170 | 534.6 | 23.6M | 3,461 |
| 44160 | 381.6 | 16.9M | 2,926 |
| 44150 | 348.7 | 15.4M | 2,545 |
| 44140 | 319.7 | 14.1M | 2,196 |
| 44130 | 269.2 | 11.9M | 1,876 |
| 44120 | 195.7 | 8.63M | 1,607 |
| 44110 | 362.7 | 16M | 1,412 |
| 44100 | 282.3 | 12.4M | 1,049 |
| 44090 | 221.0 | 9.74M | 767 |
| 44080 | 180.3 | 7.95M | 546 |
| 44070 | 159.9 | 7.05M | 365 |
| 44060 | 120.9 | 5.33M | 205 |
| 44050 | 60.7 | 2.67M | 85 |
| **44046.1 · Bid 144.1 / Ask 30.7** | | | |
| 44030 | 151.8 | 6.68M | 275 |
| 44020 | 237.3 | 10.4M | 498 |
| 44010 | 196.6 | 8.65M | 684 |
| 44000 | 268.1 | 11.8M | 950 |
| 43990 | 158.2 | 6.96M | 1,108 |
| 43980 | 370.8 | 16.3M | 1,479 |
| 43970 | 205.9 | 9.05M | 1,685 |
| 43960 | 220.4 | 9.69M | 1,905 |
| 43950 | 238.2 | 10.5M | 2,144 |
| 43940 | 222.6 | 9.78M | 2,366 |
| 43930 | 164.5 | 7.23M | 2,531 |
| 43920 | 436.5 | 19.2M | 2,967 |
| 43910 | 250.3 | 11M | 3,218 |
| 43900 | 192.6 | 8.45M | 3,410 |
| 43890 | 192.9 | 8.47M | 3,603 |
| 43880 | 296.3 | 13M | 3,899 |
| 43870 | 156.4 | 6.86M | 4,056 |
| 43860 | 270.8 | 11.9M | 4,326 |
| 43850 | 163.5 | 7.17M | 4,490 |
| 43840 | 777.0 | 34.1M | 5,267 |

**Market matrix (primeras filas, tamaño por venue)** — Binance Futures USDT · OKX Futures USDT · Bybit Futures USDT · Hyperliquid Futures USD · Binance Futures USDC · Bybit Futures USDC:
62.1 / 29.5 / 8.5 / 9.8 / 4.8 / <.01 — 83.8 / 74.1 / 10.6 / 97.3 / 28.0 / <.01 — 63.5 / 5.3 / 17.4 / 6.8 / 1.7 / 11.2 — 81.3 / 26.7 / 12.7 / 210.8 / 5.8 / .13 — 83.1 / 14.6 / 10.9 / 17.5 / 2.6 / 11.4 — 41.1 / 26.8 / 45.3 / 49.5 / 66.8 / .01 — 151.2 / 30.0 / 146.6 / 101.0 / 66.4 / 39.4 — 80.7 / 32.4 / 62.9 / 196.9 / 8.7 / <.01 — 70.4 / 49.5 / 51.7 / 153.8 / 22.1 / 1.3 — 63.6 / 59.7 / 45.8 / 124.9 / 25.6 / <.01 — 52.2 / 41.2 / 64.9 / 89.9 / 19.9 / 1.2 — 35.8 / 43.5 / 34.4 / 60.2 / 21.7 / <.01 — 87.1 / 41.4 / 44.1 / 71.4 / 103.9 / 14.7

## B5 · Large Orders

`https://www.coinglass.com/large-orderbook-statistics/BTC` · captura 2026-12-16T21:42:00Z

**Configuración**: Symbol BTC · Timeframe **15m** · Exchanges **5/14** (+2) · Size threshold **≥$1M** · Imbalance window ±2%

| Campo | Valor |
|---|---|
| Last price | 44,018.9 (−2.81% 24 h) |
| Wall imbalance bid:ask | **51 : 49** ($1.50B · $1.44B) |
| Nearest ask wall | 44,050.0 · +0.07% · $1.84M |
| Nearest bid wall | 44,011.0 · −0.02% · $1.2M |
| Largest wall | **$44.6M** · Ask walls 744,000 · **1d 2h** |
| Open walls | **888 orders** (1h placed **614** · Cancelled **0**) |
| Wall structure · last 12 | Balanced · net buying ("No imbalance yet — wait for walls to build on one side") |
| Pie de la lista | ≥ $1M · 10 venues · Remaining wall size Bid $1.50B · Ask $1.44B |
| Contadores | Open 888 · History 359 · Watchlist 0 |

**No se transcribe la lista de muros**: la página solo renderiza ~35 de ~888 filas y los muros viven segundos.

### Por venue, con verificación de la identidad `neto = bids − asks`

CoinGlass borra los ceros finales de los montos enteros. Donde la identidad no cerró, se probó ×10 y ×100 sobre cada valor entero sin decimales; en los tres casos **exactamente una** corrección la hizo cerrar.

| Venue | Net walls (declarado) | Bid walls (sitio) | Bid walls (usado) | Ask walls | bids − asks | Cierra |
|---|---|---|---|---|---|---|
| Binance Perp | +$208M | $41M | **$410M** (×10) | $202M | +$208M | ✓ exacto |
| Binance Spot | −$14.2M | $313M | $313M | $327M | −$14M | ✓ (1.4%) |
| OKX Perp | +$18.4M | $55.8M | $55.8M | $37.4M | +$18.4M | ✓ exacto |
| OKX Spot | −$4.18M | $4.06M | $4.06M | $8.23M | −$4.17M | ✓ |
| Bybit Perp | +$72.4M | $186M | $186M | $114M | +$72M | ✓ (0.55%) |
| Bybit Spot | +$15.8M | $19.3M | $19.3M | $3.52M | +$15.78M | ✓ |
| Coinbase Spot | −$368M | $15M | **$150M** (×10) | $518M | −$368M | ✓ exacto |
| Hyperliquid Perp | +$131M | $36M | **$360M** (×10) | $228M | +$132M | ✓ (0.76%) |

**Validación independiente de las tres correcciones:** suma de bid walls corregidos = $1.498,16M contra el pie del panel "Bid $1.50B" ✓ · suma de ask walls = $1.438,15M contra "Ask $1.44B" ✓ Si las correcciones fueran erróneas, la suma de bids daría $759M y no cerraría con el total declarado.

**Lectura:** con los montos corregidos, los muros grandes se concentran del lado ask en Coinbase Spot (−$368M neto, asks $518M) y Binance Perp (asks $202M), mientras Hyperliquid Perp y Bybit Perp los ponen del lado bid. El ratio global 51:49 esconde esa asimetría por venue.
