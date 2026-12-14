---
schema: 3
doc: orderflow
fecha: 2026-12-14
captura_utc_inicio: 2026-12-14T21:38:21Z
captura_utc_fin: 2026-12-14T21:42:06Z
btc_precio: 46428.7
viewport: 1600x1200
cvd_15m_ventana: 2026-12-13T00:15/2026-12-14T21:30
cvd_15m_futuros: -716600000
cvd_15m_spot: -79330000
cvd_15m_taker_buy_pct: 49.1
cvd_15m_lectura: "Both selling"
cvd_15m_coinbase_spot_delta: -55010000
cvd_1h_ventana: 2026-12-07T08:00/2026-12-14T21:00
cvd_1h_futuros: 1190000000
cvd_1h_spot: -618700000
cvd_1h_taker_buy_pct: 50.1
cvd_1h_lectura: "Perp-driven"
cvd_1h_coinbase_spot_delta: -184400000
cvd_4h_ventana: 2026-11-14T16:00/2026-12-14T20:00
cvd_4h_futuros: -12030000000
cvd_4h_spot: -1540000000
cvd_4h_taker_buy_pct: 49.5
cvd_4h_lectura: "Both selling"
cvd_4h_coinbase_spot_delta: -1180000000
cvd_mercados_seleccionados: "8"
footprint_15m_delta_barra: 11.9
footprint_15m_poc: 46420
footprint_4h_delta_in_view: -6300
footprint_4h_ventana: 2026-12-13T16:00/2026-12-14T20:00
footprint_senal: "Bull div"
libro_futagg_bid_depth_1pct: 449200000
libro_futagg_ask_depth_1pct: 442500000
libro_futagg_imbalance_1pct: 0.8
libro_futagg_imbalance_5min_antes: -5.0
libro_futagg_muro_bid_precio: 46000
libro_futagg_muro_bid_usd: 36990000
libro_futagg_muro_ask_precio: 47000
libro_futagg_muro_ask_usd: 22160000
libro_futagg_mercados: "5/5"
libro_spotagg_bid_depth_1pct: 95590000
libro_spotagg_ask_depth_1pct: 52190000
libro_spotagg_imbalance_1pct: 29.4
libro_spotagg_imbalance_5min_antes: 20.2
libro_spotagg_muro_bid_precio: 46240
libro_spotagg_muro_bid_usd: 14830000
libro_spotagg_muro_ask_precio: null
libro_spotagg_muro_ask_usd: null
libro_spotagg_mercados: "7/7"
libro_coinbase_bid_depth_1pct: 14590000
libro_coinbase_ask_depth_1pct: 3700000
libro_coinbase_imbalance_1pct: 59.6
libro_coinbase_imbalance_5min_antes: 49.4
libro_coinbase_muro_bid_precio: 45000
libro_coinbase_muro_bid_usd: 9000000
libro_coinbase_muro_ask_precio: 47120
libro_coinbase_muro_ask_usd: 1700000
libro_binance_bid_depth_1pct: 162900000
libro_binance_ask_depth_1pct: 102700000
libro_binance_imbalance_1pct: 22.7
libro_binance_imbalance_5min_antes: 20.6
libro_binance_muro_bid_precio: 46000
libro_binance_muro_bid_usd: 32960000
libro_binance_muro_ask_precio: 46900
libro_binance_muro_ask_usd: 10330000
libro_agregado_mercados: "6/27"
libro_agregado_bids_05pct: 275630000
libro_agregado_asks_05pct: 220170000
libro_agregado_imbalance_05pct: 11.2
muro_bid_mayor_precio: null
muro_bid_mayor_usd: null
muro_ask_mayor_precio: 744000
muro_ask_mayor_usd: 44600000
muro_mayor_edad: "18d 3h"
muros_bid_ask_ratio: 0.92
muros_abiertos: 837
muros_colocados_1h: 470
muros_cancelados_1h: 9
muros_exchanges_seleccionados: "5/14"
muros_neto_por_venue:
  "Binance Perp": 146000000
  "Binance Spot": -16100000
  "OKX Perp": 3610000
  "OKX Spot": 1090000
  "Bybit Perp": null
  "Bybit Spot": 9620000
  "Coinbase Spot": -383000000
  "Hyperliquid Perp": 84900000
anomalias:
  - "B4: las dos primeras lecturas devolvieron 'Waiting for order book data...' en los tres paneles; hizo falta recargar la pagina. Dato final leido a las 21:41:46Z, 4 min despues del resto del bloque B."
  - "B4: el selector de mercados ahora dice '6/27 markets' (corridas previas: 6/26). No se cambio el filtro."
  - "B5 Coinbase Spot: la identidad neto = bids - asks no cerraba con los valores mostrados ($14M - $523M = -$509M vs neto -$383M). La correccion x10 sobre Bid walls ($140M) cierra la identidad de forma exacta y es la unica que lo hace: se usan los tres valores corregidos (bids $140M, asks $523M, neto -$383M). Defecto de ceros finales de CoinGlass."
  - "B5 Bybit Perp: $166M - $134M = $32M vs neto declarado $32.8M, desvio 2.4% (sobre la tolerancia de 2%). Ninguna correccion x10 o x100 cierra la identidad; relectura a los 3 s devolvio los mismos valores. muros_neto_por_venue['Bybit Perp'] = null."
  - "B5: 'Largest wall $44.6M' esta en el lado ask a precio 744,000 (+1505% del spot) con 18d 3h de edad: orden en reposo muy fuera de mercado, no es liquidez cercana ni muro operativo. Se transcribe pero no se cita."
  - "B5: la cabecera declara '5/14' exchanges mientras la lista de muros dice '10 venues' y el panel por venue muestra 8 venues. Etiqueta de filtro y lista no coinciden."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Order Flow — 2026-12-14

- **Hora local de captura (UTC-3):** 18:38 – 18:42
- **Ventana UTC:** 2026-12-14T21:38:21Z / 2026-12-14T21:42:06Z
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200. Todas las horas del frontmatter están convertidas a UTC (sitio UTC-3 + 3 h).
- **Anomalías:** 6 (ver frontmatter).
- **Verificación de hora obligatoria:** barra en formación del footprint 15m = 12-14 18:30 (hora del sitio, UTC-3) → 21:30 UTC; `captura_utc` de la sección 21:38:21Z. La barra cae dentro de los 15 minutos previos ✓.

## Síntesis de order flow

- Las tres ventanas de CVD apuntan abajo, pero no todas: **4H (−12,03B futuros, 30 días) y 15m (−716,6M, ~45 h) dicen "Both selling"; 1H (+1,19B futuros, ~7,5 días) dice "Perp-driven"** — perpetuos comprando contra spot vendiendo (−618,7M).
- **Coinbase Spot vende en las tres ventanas** (−55,01M en 15m, −184,4M en 1H, −1,18B en 4H) y es el único venue spot con delta negativo persistente. Se cruza con el Coinbase Premium en −0,10% y 82 días negativos: es el mismo hecho medido dos veces.
- Binance Spot es el contrapeso: +24,44M en la ventana de 15m y +92,24M en OKX Spot en 1H, pero −469,5M en 1H y −744,5M en 4H. La compra spot de corto plazo no revierte el mes.
- **Los cuatro libros están inclinados al bid**, y fuerte: futuros agregados +0,8%, Binance Perp +22,7%, spot agregado +29,4% y **Coinbase Spot +59,6%**. Los cuatro se movieron hacia el bid en los últimos 5 minutos salvo futuros agregados (de −5,0% a +0,8%).
- El libro agregado de B4 (±0,5%, 6/27 mercados) confirma: bids $275,63M contra asks $220,17M, desbalance +11,2%. Las tres medidas de libro coinciden en dirección hoy, cosa que no es la norma.
- **Delta positivo en la barra de 15m (+11,9 BTC) contra un libro inclinado al bid** no es la contradicción habitual: hoy la agresión inmediata y la profundidad pasiva apuntan al mismo lado. La contradicción está entre esto y el CVD de 4H.
- La estructura de muros dice lo contrario que la profundidad: **imbalance de muros 48:52 a favor del ask** ($1,34B bid contra $1,46B ask) y el sitio lo rotula "Bid support · net selling". Son medidas distintas (profundidad total ±1% contra órdenes ≥$1M) y es normal que difieran.
- **870 muros vivos con 470 colocados y 9 cancelados en 1 h**: casi nada se cancela, se llena o se queda. El muro ask más cercano está a +0,04% ($1,63M) y el bid a −0,03% ($1,85M): el libro está pegado al precio por los dos lados.
- La señal del footprint es **"Bull div" en ambas temporalidades** (15m hace 4 h, 4H hace 3 días): mínimo más bajo con delta acumulado más alto.

## B1 · Footprint

- **URL:** https://www.coinglass.com/footprint/BTC
- **Captura 15m:** 2026-12-14T21:38:21Z · **Captura 4H:** 2026-12-14T21:38:37Z
- **Instrumento:** BTCUSDT · Perp · Binance
- Temporalidad devuelta a **15m** al terminar y verificada en la cabecera ✓

### Vista 15m (por defecto)

Last price · Binance Perp 46.428,7 (−3,08% 24h)

- **Current bar Delta +11,9** · Buy 308 · Sell 296 — **barra EN FORMACIÓN**
- Current bar volume 604 · 19K trades · avg 0,032
- Current bar imbalances: 1 Buy · 0 Sell · Large cells 0 · ratio 300%
- **Delta in view −1,8K** · 12-14 16:45 – 12-14 18:30 (hora del sitio, UTC-3) = **2026-12-14T19:45Z – 21:30Z**
- Latest signal: **Bull div / Bullish** — "Lower low, higher Cumulative Delta · 4h ago"

**Detalle de la barra 12-14 18:30 · 15m (hora del sitio, UTC-3) — EN FORMACIÓN:**
O 46.404,8 · H 46.489,1 · L 46.382,7 · C 46.428,7 (+0,05%) · Volume 604 · Delta +11,9 (+2%) · Taker buys 308 · Taker sells 296 · Max Delta ≈+28,9 · Min Delta ≈−21,4 · Trades 19K · Avg size 0,032 · **POC 46.420** · Value area 46.400 – 46.460 · Imbalances buy·sell 1·0 · Large-trade cells 0 · **OI change +14,1** · Unfinished auction: Top · Bottom

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 46.480 | 12,1 | 21,1 | +8,96 |
| 46.460 | 32,1 | 35,0 | +2,90 |
| 46.440 | 62,0 | 92,3 | +30,3 |
| 46.420 | 117 | 92,6 | −24,2 |
| 46.400 | 70,5 | 60,2 | −10,3 |
| 46.380 | 2,46 | 6,66 | +4,20 |

### Vista 4H

Last price · Binance Perp 46.408,1 (−2,45% 24h)

- **Current bar Delta −1,7K** · Buy 7,1K · Sell 8,8K — barra EN FORMACIÓN
- Current bar volume 16K · 351K trades · avg 0,045
- Current bar imbalances: 1 Buy · 2 Sell
- **Delta in view −6,3K** · 12-13 13:00 – 12-14 17:00 (hora del sitio, UTC-3) = **2026-12-13T16:00Z – 2026-12-14T20:00Z** (~28 h: el delta del día y algo más)
- Latest signal: **Bull div / Bullish** — "Lower low, higher Cumulative Delta · 3d ago"

**Detalle de la barra 12-14 17:00 · 4H (hora del sitio, UTC-3) — EN FORMACIÓN:**
O 46.789,6 · H 46.868,0 · L 46.123,6 · C 46.408,1 (−0,81%) · Volume 16K · Delta −1,7K (−11%) · Taker buys 7,1K · Taker sells 8,8K · Max Delta ≈+14,8 · Min Delta ≈−1,7K · Trades 351K · Avg size 0,045 · **POC 46.550** · Value area 46.300 – 46.650 · Imbalances buy·sell 1·2 · Large-trade cells 0 · **OI change +520** · Unfinished auction: Top · Bottom

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 46.850 | 13,0 | 50,8 | +37,8 |
| 46.800 | 112 | 90,5 | −21,9 |
| 46.750 | 201 | 109 | −92,6 |
| 46.700 | 166 | 79,9 | −86,1 |
| 46.650 | 78,5 | 92,0 | +13,5 |
| 46.600 | 446 | 486 | +39,2 |
| 46.550 | 1,4K | 1,2K | −248 |
| 46.500 | 896 | 792 | −104 |
| 46.450 | 292 | 255 | −36,9 |

## B2 · CVD BTC

- **URL:** https://www.coinglass.com/cvd/BTC
- **Capturas:** 15m 21:39:05Z · 1H 21:39:20Z · 4H 21:39:32Z
- Temporalidad devuelta a **15m** al terminar y verificada en la cabecera ✓
- Cada vista mide su **rango visible (~150 barras)**, no una barra. La vista 1D no se lee.
- `cvd_mercados_seleccionados` = **8 mercados** (el panel dice "Per exchange · 8 markets"; en esta corrida no muestra el formato "8/21").

### Vista 15m — In view 12-12 21:15 – 12-14 18:30 (hora del sitio, UTC-3) = 2026-12-13T00:15Z – 2026-12-14T21:30Z (~45 h)

Futures CVD −716,6M (Buy 20,32B · Sell 21,03B) · Spot CVD −79,33M (Buy 1,94B · Sell 2,02B) · **Taker buy % 49,1%** (Futuros 49,1% · Spot 49,0%) · Lectura: **"Both selling"** — Spot and futures both net selling · Última divergencia (Combined): Bull div, 2h ago, confirmada 12-14 16:15 · 46.709,4

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 20,32B | 21,03B | −716,6M | 49,1% | 91,3% |
| Σ Spot total | Spot | 1,94B | 2,02B | −79,33M | 49,0% | 8,7% |
| Binance | Perp | 10,35B | 10,65B | −298,5M | 49,3% | 46,3% |
| OKX | Perp | 4,99B | 5,17B | −186,3M | 49,1% | 22,4% |
| Hyperliquid | Perp | 2,11B | 2,22B | −117,3M | 48,6% | 9,6% |
| Bybit | Perp | 2,87B | 2,99B | −114,5M | 49,0% | 12,9% |
| **Coinbase** | **Spot** | **328,2M** | **383,2M** | **−55,01M** | **46,1%** | **1,6%** |
| Bybit | Spot | 459,9M | 487,3M | −27,36M | 48,6% | 2,1% |
| Binance | Spot | 849,7M | 825,2M | +24,44M | 50,7% | 3,7% |
| OKX | Spot | 299,1M | 320,5M | −21,41M | 48,3% | 1,4% |

**Verificación:** futuros −298,5 −186,3 −117,3 −114,5 = **−716,6M** = total ✓ · spot −55,01 −27,36 +24,44 −21,41 = **−79,34M** vs −79,33M ✓ (<1%)

### Vista 1H — In view 12-07 05:00 – 12-14 18:00 (hora del sitio, UTC-3) = 2026-12-07T08:00Z – 2026-12-14T21:00Z (~7,5 días)

Futures CVD +1,19B (Buy 120,7B · Sell 119,5B) · Spot CVD −618,7M (Buy 11,88B · Sell 12,50B) · **Taker buy % 50,1%** (Futuros 50,2% · Spot 48,7%) · Lectura: **"Perp-driven"** — Futures net buying · spot net selling · Última divergencia: Bull div, 13h ago, confirmada 12-14 04:00 · 47.317,2

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 120,7B | 119,5B | +1,19B | 50,2% | 90,8% |
| Σ Spot total | Spot | 11,88B | 12,50B | −618,7M | 48,7% | 9,2% |
| Binance | Perp | 62,69B | 61,34B | +1,36B | 50,5% | 46,9% |
| Binance | Spot | 4,78B | 5,25B | −469,5M | 47,7% | 3,8% |
| Hyperliquid | Perp | 11,30B | 11,54B | −245,5M | 49,5% | 8,6% |
| **Coinbase** | **Spot** | **2,77B** | **2,95B** | **−184,4M** | **48,4%** | **2,2%** |
| OKX | Perp | 28,51B | 28,37B | +141,8M | 50,1% | 21,5% |
| OKX | Spot | 2,00B | 1,90B | +92,24M | 51,2% | 1,5% |
| Bybit | Perp | 18,15B | 18,22B | −65,14M | 49,9% | 13,8% |
| Bybit | Spot | 2,34B | 2,39B | −57,06M | 49,4% | 1,8% |

**Verificación:** futuros +1,36 −0,2455 +0,1418 −0,0651 = **+1,1912B** vs +1,19B ✓ · spot −469,5 −184,4 +92,24 −57,06 = **−618,72M** vs −618,7M ✓

### Vista 4H — In view 11-14 13:00 – 12-14 17:00 (hora del sitio, UTC-3) = 2026-11-14T16:00Z – 2026-12-14T20:00Z (~30 días)

Futures CVD −12,03B (Buy 650,4B · Sell 662,5B) · Spot CVD −1,54B (Buy 71,18B · Sell 72,72B) · **Taker buy % 49,5%** (Futuros 49,5% · Spot 49,5%) · Lectura: **"Both selling"** · Última divergencia: Bull div, 2d ago, confirmada 12-12 05:00 · 47.646,7

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 650,4B | 662,5B | −12,03B | 49,5% | 90,1% |
| Σ Spot total | Spot | 71,18B | 72,72B | −1,54B | 49,5% | 9,9% |
| Binance | Perp | 327,7B | 334,2B | −6,48B | 49,5% | 45,4% |
| Hyperliquid | Perp | 68,83B | 71,09B | −2,26B | 49,2% | 9,6% |
| OKX | Perp | 150,9B | 153,1B | −2,16B | 49,6% | 20,9% |
| **Coinbase** | **Spot** | **15,58B** | **16,75B** | **−1,18B** | **48,2%** | **2,2%** |
| Bybit | Perp | 103,0B | 104,2B | −1,13B | 49,7% | 14,2% |
| Binance | Spot | 28,93B | 29,68B | −744,5M | 49,4% | 4,0% |
| Bybit | Spot | 15,01B | 14,74B | +265,9M | 50,4% | 2,0% |
| OKX | Spot | 11,66B | 11,55B | +112,4M | 50,2% | 1,6% |

**Verificación:** futuros −6,48 −2,26 −2,16 −1,13 = **−12,03B** ✓ · spot −1,18 −0,7445 +0,2659 +0,1124 = **−1,5462B** vs −1,54B ✓

## B3 · Orderbook Heatmap — 4 vistas

- **URL base:** https://www.coinglass.com/LiquidityHeatmap/BTC
- Al terminar se abrió la URL de Binance Perp para dejar la página en su vista por defecto ✓

### B3a · Futures aggregate (5 venues) — captura 21:40:00Z
`?exName=agg&type=Futures` · BTC · Perp · **Futures aggregate 5/5** · 1m · Live

Last price 46.382,4 · Bid 46.380,0 · Ask 46.390,0
**Bid depth 1% abajo 449,2M (9,7K BTC)** · **Ask depth 1% arriba 442,5M (9,5K BTC)** · **Imbalance ±1% +0,8% (bids heavier)** · **5 min ago −5,0%**
Largest bid wall **46.000 · $36,99M** (−0,82% del precio · up 11h) · Largest ask wall **47.000 · $22,16M** (+1,34% · up 4m)
Colour range 0 – $16,41M · Price grid 10 · Depth band ±1%

**Escalera completa (Latest book · Grid 10 · Bid 46.380,0 · Ask 46.390,0 · Spread 10,0):**

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 46.610 | 132 | 6,13M | 257,9M |
| 46.600 | 302 | 14,10M | 251,7M |
| 46.590 | 243 | 11,31M | 237,7M |
| 46.580 | 194 | 9,02M | 226,3M |
| 46.570 | 442 | 20,58M | 217,3M |
| 46.560 **Wall** | 181 | 8,44M | 196,7M |
| 46.550 | 358 | 16,66M | 188,3M |
| 46.540 | 223 | 10,37M | 171,7M |
| 46.530 | 150 | 6,98M | 161,3M |
| 46.520 | 460 | 21,40M | 154,3M |
| 46.510 | 191 | 8,87M | 132,9M |
| 46.500 | 252 | 11,72M | 124,0M |
| 46.490 | 203 | 9,42M | 112,3M |
| 46.480 | 280 | 13,00M | 102,9M |
| 46.470 | 167 | 7,78M | 89,89M |
| 46.460 | 288 | 13,38M | 82,11M |
| 46.450 | 227 | 10,55M | 68,73M |
| 46.440 | 229 | 10,62M | 58,18M |
| 46.430 | 213 | 9,90M | 47,56M |
| 46.420 | 298 | 13,86M | 37,66M |
| 46.410 | 248 | 11,49M | 23,80M |
| 46.400 | 135 | 6,25M | 12,31M |
| 46.390 | 82,3 | 3,82M | 6,06M |
| 46.380 | 48,2 | 2,24M | 2,24M |
| **46.385,0 · Spread 10,0** | | | |
| 46.370 | 138 | 6,38M | 6,38M |
| 46.360 | 238 | 11,05M | 17,43M |
| 46.350 | 301 | 13,94M | 31,36M |
| 46.340 | 260 | 12,04M | 43,40M |
| 46.330 | 391 | 18,10M | 61,50M |
| 46.320 | 285 | 13,22M | 74,72M |
| 46.310 | 264 | 12,21M | 86,93M |
| 46.300 | 137 | 6,35M | 93,28M |
| 46.290 | 225 | 10,40M | 103,7M |
| 46.280 **Wall** | 555 | 25,67M | 129,4M |
| 46.270 | 123 | 5,68M | 135,0M |
| 46.260 | 245 | 11,33M | 146,4M |
| 46.250 | 186 | 8,59M | 155,0M |
| 46.240 | 99,9 | 4,62M | 159,6M |
| 46.230 | 112 | 5,20M | 164,8M |
| 46.220 | 173 | 8,01M | 172,8M |
| 46.210 | 262 | 12,12M | 184,9M |
| 46.200 | 302 | 13,94M | 198,9M |
| 46.190 | 172 | 7,93M | 206,8M |
| 46.180 | 53,3 | 2,46M | 209,2M |
| 46.170 | 115 | 5,33M | 214,6M |
| 46.160 | 135 | 6,22M | 220,8M |
| 46.150 | 33,9 | 1,57M | 222,4M |
| 46.140 | 265 | 12,23M | 234,6M |

### B3b · Spot aggregate (7 venues) — captura 21:40:18Z
`?exName=agg&type=SPOT` · BTC · Spot · **Spot aggregate 7/7** · 1m · Live

Last price 46.317,9 · Bid 46.370,0 · Ask 46.380,0
**Bid depth 1% abajo 95,59M (2,1K BTC)** · **Ask depth 1% arriba 52,19M (1,1K BTC)** · **Imbalance ±1% +29,4% (bids heavier)** · **5 min ago +20,2%**
Largest bid wall **46.240 · $14,83M** (−0,28% del precio · up 12s) · Largest ask wall **None** (umbral $1,50M) → campos de muro ask en `null`, sin anomalía
Colour range 0 – $5,01M. Escalera no requerida en esta vista.

### B3c · Coinbase Spot BTC-USD — captura 21:40:36Z
`?exName=Coinbase&type=SPOT` · BTC-USD · Spot · **Coinbase** · 1m · Live

Last price 46.304,1 · Bid 46.300,0 · Ask 46.320,0
**Bid depth 1% abajo 14,59M (317 BTC)** · **Ask depth 1% arriba 3,70M (79,6 BTC)** · **Imbalance ±1% +59,6% (bids heavier)** · **5 min ago +49,4%**
Largest bid wall **45.000 · $9,00M** (−2,82% del precio · up 3m) · Largest ask wall **47.120 · $1,70M** (+1,76% · up 4,3h)
Colour range 0 – $3,10M

**Escalera completa (Latest book · Grid 10 · Bid 46.300,0 · Ask 46.320,0 · Spread 20,0):**

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 46.540 | 1,22 | 56,9K | 3,59M |
| 46.530 | — | — | 3,53M |
| 46.520 | — | — | 3,53M |
| 46.510 | — | — | 3,53M |
| 46.500 | — | — | 3,53M |
| 46.490 | 4,48 | 208K | 3,53M |
| 46.480 | 3,50 | 163K | 3,32M |
| 46.470 | 2,30 | 107K | 3,16M |
| 46.460 | 2,19 | 102K | 3,05M |
| 46.450 | 2,25 | 104K | 2,95M |
| 46.440 | 3,25 | 151K | 2,84M |
| 46.430 | 2,88 | 134K | 2,69M |
| 46.420 | 2,16 | 100K | 2,56M |
| 46.410 | 2,85 | 132K | 2,46M |
| 46.400 | 2,48 | 115K | 2,33M |
| 46.390 | 5,19 | 241K | 2,21M |
| 46.380 | 5,64 | 261K | 1,97M |
| 46.370 | 3,86 | 179K | 1,71M |
| 46.360 | 4,85 | 225K | 1,53M |
| 46.350 | 7,22 | 335K | 1,31M |
| 46.340 | 4,65 | 215K | 971K |
| 46.330 | 9,88 | 458K | 756K |
| 46.320 | 6,43 | 298K | 298K |
| 46.310 | 0 | — | — |
| **46.310,0 · Spread 20,0** | | | |
| 46.300 | 7,36 | 341K | 341K |
| 46.290 | 10,5 | 484K | 825K |
| 46.280 | 5,96 | 276K | 1,10M |
| 46.270 | 6,49 | 300K | 1,40M |
| 46.260 | 7,24 | 335K | 1,74M |
| 46.250 | 5,73 | 265K | 2,00M |
| 46.240 | 4,92 | 228K | 2,23M |
| 46.230 | 4,79 | 221K | 2,45M |
| 46.220 | 5,48 | 253K | 2,70M |
| 46.210 | 7,54 | 349K | 3,05M |
| 46.200 | 12,0 | 556K | 3,61M |
| 46.190 | 2,27 | 105K | 3,71M |
| 46.180 | 12,6 | 581K | 4,29M |
| 46.170 | 2,34 | 108K | 4,40M |
| 46.160 | 2,02 | 93,1K | 4,50M |
| 46.150 | 2,83 | 130K | 4,63M |
| 46.140 | 2,29 | 106K | 4,73M |
| 46.130 | 2,26 | 104K | 4,84M |
| 46.120 | 1,27 | 58,4K | 4,89M |
| 46.110 | — | — | 4,89M |
| 46.100 | 16,6 | 766K | 5,66M |
| 46.090 | 10,3 | 473K | 6,13M |
| 46.080 | 2,53 | 116K | 6,25M |
| 46.070 | — | — | 6,25M |

### B3d · Binance Perp BTCUSDT — captura 21:40:53Z
`?exName=Binance&type=Futures` · BTCUSDT · Perp · **Binance** · 1m · Live

Last price 46.342,7 · Bid 46.340,0 · Ask 46.350,0
**Bid depth 1% abajo 162,9M (3,5K BTC)** · **Ask depth 1% arriba 102,7M (2,2K BTC)** · **Imbalance ±1% +22,7% (bids heavier)** · **5 min ago +20,6%**
Largest bid wall **46.000 · $32,96M** (−0,73% del precio · up 11h) · Largest ask wall **46.900 · $10,33M** (+1,21% · up 52s)
Colour range 0 – $9,21M. Escalera no requerida en esta vista.

## B4 · Orderbook agregado

- **URL:** https://www.coinglass.com/orderbook/BTC
- **Captura:** 2026-12-14T21:41:46Z (tras recarga; ver anomalías)
- BTC 46.339,3 (−3,28%) · **6/27 markets** · Step $10 · Merged · Live · 305ms

**Within 0.5% of the mid: Bids $275,63M · Asks $220,17M · Imbalance +11,2% · Narrowest book ±0,000%**
▲ Within +0,5%: 4.751,98 BTC · $220,17M — ▼ Within −0,5%: 5.949,08 BTC · $275,63M

**Ladder fusionado (39 levels · mid ±0,41% · 6 markets · Bid 56%):**

| Precio | Size | Value | Total |
|---|---|---|---|
| 46.520 | 137,1 | 6,38M | 3.910 |
| 46.510 | 183,8 | 8,55M | 3.773 |
| 46.500 | 206,2 | 9,59M | 3.589 |
| 46.490 | 155,0 | 7,21M | 3.383 |
| 46.480 | 286,0 | 13,3M | 3.228 |
| 46.470 | 308,9 | 14,4M | 2.942 |
| 46.460 | 232,2 | 10,8M | 2.633 |
| 46.450 | 266,3 | 12,4M | 2.401 |
| 46.440 | 252,4 | 11,7M | 2.135 |
| 46.430 | 185,3 | 8,6M | 1.882 |
| 46.420 | 184,2 | 8,55M | 1.697 |
| 46.410 | 176,2 | 8,18M | 1.513 |
| 46.400 | 298,4 | 13,8M | 1.337 |
| 46.390 | 231,7 | 10,7M | 1.038 |
| 46.380 | 224,7 | 10,4M | 807 |
| 46.370 | 225,3 | 10,4M | 582 |
| 46.360 | 206,1 | 9,56M | 357 |
| 46.350 | 109,3 | 5,06M | 151 |
| 46.340 | 30,9 | 1,43M | 41 |
| **46.332,3 · Bid 131,3 · Ask 10,4** | | | |
| 46.320 | 148,7 | 6,89M | 271 |
| 46.310 | 228,1 | 10,6M | 499 |
| 46.300 | 205,6 | 9,52M | 705 |
| 46.290 | 158,1 | 7,32M | 863 |
| 46.280 | 219,6 | 10,2M | 1.082 |
| 46.270 | 259,1 | 12M | 1.341 |
| 46.260 | 261,5 | 12,1M | 1.603 |
| 46.250 | 246,4 | 11,4M | 1.849 |
| 46.240 | 213,7 | 9,88M | 2.063 |
| 46.230 | 226,7 | 10,5M | 2.290 |
| 46.220 | 179,1 | 8,28M | 2.469 |
| 46.210 | 256,2 | 11,8M | 2.725 |
| 46.200 | 315,6 | 14,6M | 3.041 |
| 46.190 | 222,3 | 10,3M | 3.263 |
| 46.180 | 202,8 | 9,37M | 3.466 |
| 46.170 | 238,3 | 11M | 3.704 |
| 46.160 | 122,6 | 5,66M | 3.827 |
| 46.150 | 154,6 | 7,13M | 3.981 |
| 46.140 | 75,2 | 3,47M | 4.056 |
| 46.130 | 243,1 | 11,2M | 4.299 |

**Mercados del matrix:** Binance Futures USDT · OKX Futures USDT · Bybit Futures USDT · Hyperliquid Futures USD · Binance Futures USDC · Bybit Futures USDC.

## B5 · Large Orders

- **URL:** https://www.coinglass.com/large-orderbook-statistics/BTC
- **Captura:** 2026-12-14T21:42:06Z (relectura de verificación 21:42:35Z)
- **Configuración:** Symbol BTC · Timeframe **15m** · Exchanges **5/14** (+2) · Size threshold **≥$1M**
- No se transcribe la lista de muros: la página renderiza ~35 de 837 filas y los muros viven segundos.

**Resumen:**
- Last price 46.337,5 (−3,27% 24h)
- **Wall imbalance bid : ask = 48 : 52** · $1,34B bid · $1,46B ask (ratio 0,92)
- Nearest ask wall **46.358,0** (+0,04% · $1,63M) · Nearest bid wall **46.322,0** (−0,03% · $1,85M)
- **Largest wall $44,6M** — Ask walls, precio 744.000, edad **18d 3h**. Está a +1.505% del spot: orden en reposo muy fuera de mercado, no liquidez cercana. Anotado como anomalía, no se cita.
- **Open walls 837 orders** · 1h placed **470** · Cancelled **9**
- **Wall structure · last 12: "Bid support · net selling"**
- Estadística del sitio, muestra chica, **no citable**: "Selling absorbed by bid support: 17% up after 16h for the same setup over the last 3 days (sample 41)"
- Lista de muros: "≥ $1M · 10 venues · Remaining wall size Bid $1,34B · Ask $1,46B" — el "10 venues" no coincide con el "5/14" de la cabecera ni con los 8 venues del panel (anomalía).

**Open walls por exchange y verificación de la identidad `neto = bids − asks` (tolerancia 2%):**

| Venue | Net walls (sitio) | Bid walls | Ask walls | bids − asks | Verificación |
|---|---|---|---|---|---|
| Binance Perp | +$146M | $388M | $241M | +$147M | ✓ 0,68% |
| Binance Spot | −$16,1M | $291M | $307M | −$16M | ✓ 0,63% |
| OKX Perp | +$3,61M | $56,6M | $53M | +$3,6M | ✓ 0,28% |
| OKX Spot | +$1,09M | $1,09M | $0 | +$1,09M | ✓ exacta |
| **Bybit Perp** | +$32,8M | $166M | $134M | +$32M | **✗ 2,44%** → `null` |
| Bybit Spot | +$9,62M | $13,1M | $3,53M | +$9,57M | ✓ 0,52% |
| **Coinbase Spot** | −$383M | **$14M → $140M** | $523M | −$383M corregido | **corregido ×10 en bids** |
| Hyperliquid Perp | +$84,9M | $286M | $201M | +$85M | ✓ 0,12% |

Coinbase Spot: con el valor mostrado ($14M) la identidad daba −$509M contra el neto declarado −$383M. Multiplicar Bid walls por 10 ($140M) cierra la identidad de forma exacta y es la **única** de las seis correcciones probadas (×10 y ×100 sobre cada uno de los tres valores) que lo hace: es el defecto de ceros finales de CoinGlass. Se usan los tres valores corregidos.

Bybit Perp: el desvío de 2,44% supera la tolerancia; ninguna corrección ×10 o ×100 cierra la identidad y la relectura a los 3 s devolvió los mismos valores. El venue va `null`.
