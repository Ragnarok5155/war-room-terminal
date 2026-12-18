---
schema: 4
doc: orderflow
fecha: 2026-12-18
captura_utc_inicio: 2026-12-18T21:39:10Z
captura_utc_fin: 2026-12-18T21:43:00Z
btc_precio: 45586.7
viewport: 1600x1200
cvd_15m_ventana: 2026-12-17T00:15/2026-12-18T21:30
cvd_15m_futuros: 539100000
cvd_15m_spot: 103100000
cvd_15m_taker_buy_pct: 50.4
cvd_15m_lectura: "Both buying"
cvd_15m_coinbase_spot_delta: -8490000
cvd_1h_ventana: 2026-12-11T08:00/2026-12-18T21:00
cvd_1h_futuros: -115700000
cvd_1h_spot: -396800000
cvd_1h_taker_buy_pct: 49.9
cvd_1h_lectura: "Both selling"
cvd_1h_coinbase_spot_delta: -340200000
cvd_4h_ventana: 2026-11-18T16:00/2026-12-18T20:00
cvd_4h_futuros: -10530000000
cvd_4h_spot: -1600000000
cvd_4h_taker_buy_pct: 49.6
cvd_4h_lectura: "Both selling"
cvd_4h_coinbase_spot_delta: -1180000000
cvd_mercados_seleccionados: "8"
footprint_15m_delta_barra: 58.6
footprint_15m_poc: 45590
footprint_4h_delta_in_view: 57.2
footprint_4h_ventana: 2026-12-17T16:00/2026-12-18T20:00
footprint_senal: "Absorption / Bearish / Buying absorbed at the high (4h ago)"
libro_futagg_bid_depth_1pct: 471700000
libro_futagg_ask_depth_1pct: 460000000
libro_futagg_imbalance_1pct: 1.3
libro_futagg_imbalance_5min_antes: 3.0
libro_futagg_muro_bid_precio: 45510
libro_futagg_muro_bid_usd: 18380000
libro_futagg_muro_ask_precio: 46190
libro_futagg_muro_ask_usd: 24810000
libro_futagg_mercados: "5/5"
libro_spotagg_bid_depth_1pct: 73330000
libro_spotagg_ask_depth_1pct: 76770000
libro_spotagg_imbalance_1pct: -2.3
libro_spotagg_imbalance_5min_antes: -6.7
libro_spotagg_muro_bid_precio: 45190
libro_spotagg_muro_bid_usd: 5590000
libro_spotagg_muro_ask_precio: 46160
libro_spotagg_muro_ask_usd: 9350000
libro_spotagg_mercados: "7/7"
libro_coinbase_bid_depth_1pct: 12580000
libro_coinbase_ask_depth_1pct: 12070000
libro_coinbase_imbalance_1pct: 2.1
libro_coinbase_imbalance_5min_antes: 24.4
libro_coinbase_muro_bid_precio: 45150
libro_coinbase_muro_bid_usd: 5250000
libro_coinbase_muro_ask_precio: 45940
libro_coinbase_muro_ask_usd: 4830000
libro_binance_bid_depth_1pct: 117300000
libro_binance_ask_depth_1pct: 93730000
libro_binance_imbalance_1pct: 11.2
libro_binance_imbalance_5min_antes: 16.9
libro_binance_muro_bid_precio: 45130
libro_binance_muro_bid_usd: 15840000
libro_binance_muro_ask_precio: 46190
libro_binance_muro_ask_usd: 15580000
libro_agregado_mercados: "6/27"
libro_agregado_bids_05pct: 234070000
libro_agregado_asks_05pct: 233750000
libro_agregado_imbalance_05pct: 0.1
muro_bid_mayor_precio: null
muro_bid_mayor_usd: null
muro_ask_mayor_precio: null
muro_ask_mayor_usd: 44600000
muro_mayor_edad: "3d 2h"
muro_cercano_bid_precio: 45544.0
muro_cercano_bid_usd: 1090000
muro_cercano_bid_dist_pct: -0.17
muro_cercano_ask_precio: 45624.2
muro_cercano_ask_usd: 6980000
muro_cercano_ask_dist_pct: 0.01
muros_bid_ask_ratio: 0.923
muros_abiertos: 861
muros_colocados_1h: 428
muros_cancelados_1h: 0
muros_exchanges_seleccionados: "5/14"
muros_neto_por_venue:
  Binance Perp: 131000000
  Binance Spot: -19000000
  OKX Perp: -18800000
  OKX Spot: 14000000
  Bybit Perp: null
  Bybit Spot: 19100000
  Coinbase Spot: -364000000
  Hyperliquid Perp: 86900000
anomalias:
  - "B5 Bybit Perp: la identidad neto = bids - asks no cerro en dos lecturas. 1a lectura: neto +27,8 M contra 169 - 142 = 27 M (3,0%, fuera de la tolerancia de 2%). 2a lectura a los 3,5 s: neto +22,3 M contra 16 - 137 = -121 M. Ninguna correccion de ceros finales (x10, x100 sobre cada uno de los tres valores) cierra la identidad. muros_neto_por_venue[Bybit Perp] = null."
  - "B1 footprint: la cabecera declaro '+1,72% 24h' en la vista 4H contra '-0,70% 24h' en 15m sobre el mismo instrumento, con menos de un minuto de diferencia. La variacion 24h del footprint no se cita en esta corrida."
  - "B5 panel 'Largest wall': $44,6 M a 744.000 (mas de 1.500% del precio). muro_ask_mayor_precio = null por la regla de 10%."
  - "B5 muro_bid_mayor_*: el panel de esta corrida solo publica 'Largest wall' del lado ask y no expone un mayor del lado bid. Ambos campos = null (no es dato faltante por carga, el panel no lo trae)."
# schema 3 -> 4: entra el documento nuevo `doc: institucional` con todos sus campos
# `etf_*` ampliados, `cot_*`, `bal_*`, `opt_*` y `eq_*`; en orderflow entran
# `muro_cercano_bid_*` y `muro_cercano_ask_*` y `muro_ask_mayor_precio` pasa a
# `null` cuando el muro esta a mas de 10% del precio; los campos `etf_*` que ya
# estaban en `doc: mercado` se mantienen sin cambios para no romper la serie, y
# los nuevos viven solo en `doc: institucional`.
---

# CoinGlass — Order Flow (Bloque B) · 2026-12-18

- **Fecha:** 2026-12-18 · **Hora local del sitio:** 18:39–18:43 (UTC-3) · **Ventana UTC:** 2026-12-18T21:39:10Z / 2026-12-18T21:43:00Z
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200. Regla de panel cargado verificada en las tres vistas del CVD y en el footprint (inicio ≠ fin, totales distintos de 0, tabla por exchange con filas). Sesión activa en todas las páginas.
- **Anomalías:** 4 (ver frontmatter).
- **Temporalidades restauradas:** footprint en 15m ✓, CVD en 15m ✓, B3 en Binance Perp ✓.

## Síntesis de order flow

1. **El horizonte decide el signo, y los tres horizontes no coinciden.** El CVD de 45 h (vista 15m) está en **+642,2 M neto** ("Both buying"); el de 7,5 días (vista 1H) en **−512,5 M** ("Both selling"); el de 30 días (vista 4H) en **−12,13 B** ("Both selling"). La compra agresiva es un fenómeno de las últimas 45 horas dentro de un mes de venta agresiva sostenida.
2. **Coinbase es el vendedor estructural.** En la ventana de 30 días su delta spot es **−1,18 B** (buy % 48,2, el más bajo de los ocho mercados) y en 7,5 días es el mayor vendedor absoluto del panel con **−340,2 M**. En las últimas 45 h se modera a −8,49 M: deja de vender, pero no compra.
3. **El footprint confirma la compra de corto plazo y la pone en duda.** La barra de 15m en formación marca delta **+58,6** (POC 45.590) y el delta de 28 h de la vista 4H es **+57,2** — casi plano. La señal del sitio es **Absorption / Bearish: "Buying absorbed at the high", hace 4 h**: compra agresiva absorbida por oferta pasiva en el techo.
4. **Los cuatro libros apuntan en direcciones distintas, y eso es lo esperado.** Perpetuos agregados **+1,3%** (bids pesados, se enfriando desde +3,0% hace 5 min), spot agregado **−2,3%** (asks pesados), Coinbase Spot **+2,1%** (cayendo fuerte desde +24,4%), Binance Perp **+11,2%** (desde +16,9%). El libro agregado de B4 a ±0,5% está prácticamente balanceado: **+0,1%**.
5. **La profundidad de EE. UU. es una fracción del resto.** Coinbase Spot ofrece 12,58 M bid / 12,07 M ask a ±1% contra 471,7 M / 460,0 M en perpetuos agregados: el libro que se cruza con los ETF es ~38 veces más chico que el de perpetuos.
6. **Los muros no sostienen nada cerca.** El muro cercano del lado ask está a **+0,01% con 6,98 M** y el del lado bid a **−0,17% con apenas 1,09 M**: siete veces más oferta inmediata que demanda inmediata entre las órdenes ≥$1 M. El desbalance global de muros es 48:52 ($1,36 B bid contra $1,48 B ask).
7. **Coinbase concentra la oferta grande:** neto de muros **−364 M** (158 M bid contra 522 M ask), el único venue con desbalance masivo del lado vendedor. Binance Perp (+131 M) e Hyperliquid (+86,9 M) compensan parcialmente.
8. **Nada de esto es citable en el War Room de Elías**: es microestructura de perpetuos y de libro de órdenes, no instrumento que su audiencia opere. Sirve para la serie histórica y para contextualizar el comportamiento de Coinbase, que sí se cruza con el flujo ETF.

## B1 · Footprint BTC

**URL:** `https://www.coinglass.com/footprint/BTC` · **Captura:** 2026-12-18T21:39:10Z (15m) y 2026-12-18T21:39:27Z (4H)

**Instrumento:** BTCUSDT · Perp · Binance.

### Vista 15m (por defecto)

| Campo | Valor |
|---|---|
| Last price | 45.586,7 |
| Barra | **12-18 18:30 · 15m — en formación** (hora del sitio, UTC-3) → 2026-12-18T21:30Z |
| Current bar Delta | **+58,6** (Buy 323 · Sell 265) |
| Current bar volume | 588 (18K trades · avg 0,033) |
| Imbalances | 4 buy · 1 sell · Large cells 1 · ratio 300% |
| Delta in view | **−746** · 12-18 16:45 – 12-18 18:30 (sitio) → **2026-12-18T19:45Z / 21:30Z** |
| OHLC | O 45.539,3 · H 45.660,9 · L 45.526,3 · C 45.586,7 (+0,10%) |
| Max / Min Delta | ≈+67,0 / ≈−5,95 |
| POC | **45.590** |
| Value area | 45.570 – 45.640 |
| Large-trade cells | 1 |
| OI change | +41,7 |
| Unfinished auction | Bottom |
| Latest signal | **Absorption · Bearish · "Buying absorbed at the high" · 4h ago** |

**Verificación de hora obligatoria:** barra en formación 18:30 (sitio) + 3 h = 21:30 UTC; `captura_utc` de la sección 21:39:10Z. La barra de 15m cubre 21:30–21:45 y la captura cae dentro ✓.

**Perfil de la barra en formación (Precio · Sells · Buys · Delta):**

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 45.660 | 0 | 2,30 | +2,30 |
| 45.650 | 4,14 | 10,6 | +6,45 |
| 45.640 | 21,4 | 24,8 | +3,36 |
| 45.630 | 16,2 | 16,2 | +0,02 |
| 45.620 | 26,3 | 27,5 | +1,13 |
| 45.610 | 22,5 | 18,0 | −4,51 |
| 45.600 | 29,3 | 32,5 | +3,24 |
| 45.590 | 57,1 | 52,9 | −4,18 |
| 45.580 | 48,3 | 58,1 | +9,82 |
| 45.570 | 15,8 | 21,9 | +6,09 |
| 45.560 | 0,60 | 10,0 | +9,40 |
| 45.550 | 0 | 31,4 | +31,4 |
| 45.540 | 5,37 | 5,40 | +0,03 |
| 45.530 | 16,3 | 8,94 | −7,34 |
| 45.520 | 1,19 | 2,58 | +1,38 |

### Vista 4H

| Campo | Valor |
|---|---|
| Barra | **12-18 17:00 · 4H — en formación** (sitio) → 2026-12-18T20:00Z |
| Current bar Delta | −591 (Buy 4,1K · Sell 4,7K) |
| Current bar volume | 8,9K (244K trades · avg 0,036) |
| **Delta in view** | **+57,2** · 12-17 13:00 – 12-18 17:00 (sitio) → **2026-12-17T16:00Z / 2026-12-18T20:00Z** (≈28 h: el delta del día) |
| OHLC | O 45.764,0 · H 45.778,1 · L 45.449,0 · C 45.589,9 (−0,38%) |
| POC | 45.500 · Value area 45.500 – 45.700 |
| Imbalances | 1 buy · 1 sell · Large cells 0 |
| OI change | +6,28 |
| Unfinished auction | Top · Bottom |
| Latest signal | Bull div · Bullish · "Lower low, higher Cumulative Delta" · 7d ago |

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 45.700 | 460 | 188 | −272 |
| 45.600 | 1,9K | 1,7K | −177 |
| 45.500 | 2,0K | 1,9K | −52,6 |
| 45.400 | 462 | 372 | −89,7 |

> El campo del panel tipo "X% al alza tras N h, muestra M" no aparece en el footprint de esta corrida; sí aparece en B5 y allí va con su nota.

**Restauración:** la cabecera volvió a declarar `15m` tras el regreso ✓ (last price 45.576,5, delta de barra +69,0).

## B2 · CVD BTC

**URL:** `https://www.coinglass.com/cvd/BTC` · **Capturas:** 15m 2026-12-18T21:39:58Z · 1H 2026-12-18T21:40:16Z · 4H 2026-12-18T21:40:32Z

**Cada vista mide su RANGO VISIBLE, no una barra.** Mercados seleccionados en el filtro: **8** (sin denominador declarado en esta corrida; no se tocó el filtro).

### Vista 15m — In view 12-16 21:15 – 12-18 18:30 (sitio) → 2026-12-17T00:15Z / 2026-12-18T21:30Z (≈45 h)

| Panel | Valor |
|---|---|
| Futures CVD · in view | **+539,1M** (Buy 34,89B · Sell 34,35B) |
| Spot CVD · in view | **+103,1M** (Buy 3,29B · Sell 3,18B) |
| Taker buy % · in view | 50,4% (Futuros 50,4% · Spot 50,8%) |
| Spot vs futures | **Both buying** |
| Latest divergence | Bear div · 1h ago · confirmada 12-18 16:45 · 45.763,9 (sitio) → 2026-12-18T19:45Z |
| Taker flow, últimos 60 s | Net −252K (Buys 146K · Sells 399K) |

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 34,89B | 34,35B | **+539,1M** | 50,4% | 91,5% |
| Σ Spot total | Spot | 3,29B | 3,18B | **+103,1M** | 50,8% | 8,5% |
| Binance | Perp | 17,16B | 16,97B | +194,2M | 50,3% | 45,1% |
| OKX | Perp | 8,45B | 8,28B | +170,4M | 50,5% | 22,1% |
| Binance | Spot | 1,25B | 1,12B | +129,9M | 52,7% | 3,1% |
| Bybit | Perp | 5,78B | 5,65B | +128,6M | 50,6% | 15,1% |
| Hyperliquid | Perp | 3,50B | 3,45B | +45,95M | 50,3% | 9,2% |
| Bybit | Spot | 918,6M | 943,2M | −24,60M | 49,3% | 2,5% |
| Coinbase | Spot | 635,1M | 643,6M | **−8,49M** | 49,7% | 1,7% |
| OKX | Spot | 484,4M | 478,2M | +6,23M | 50,3% | 1,3% |

**Verificación:** suma de deltas por exchange = +642,19 M contra futuros + spot = +642,2 M (0,002%) ✓.

### Vista 1H — In view 12-11 05:00 – 12-18 18:00 (sitio) → 2026-12-11T08:00Z / 2026-12-18T21:00Z (≈7,5 días)

| Panel | Valor |
|---|---|
| Futures CVD · in view | **−115,7M** (Buy 119,0B · Sell 119,1B) |
| Spot CVD · in view | **−396,8M** (Buy 11,36B · Sell 11,76B) |
| Taker buy % · in view | 49,9% (Futuros 50,0% · Spot 49,1%) |
| Spot vs futures | **Both selling** |
| Latest divergence | Bull div · 13h ago · confirmada 12-18 04:00 · 44.806,7 (sitio) → 2026-12-18T07:00Z |

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 119,0B | 119,1B | **−115,7M** | 50,0% | 91,1% |
| Σ Spot total | Spot | 11,36B | 11,76B | **−396,8M** | 49,1% | 8,9% |
| Coinbase | Spot | 2,16B | 2,50B | **−340,2M** | 46,4% | 1,8% |
| Binance | Perp | 59,69B | 59,42B | +267,6M | 50,1% | 45,6% |
| Hyperliquid | Perp | 11,84B | 12,05B | −205,5M | 49,6% | 9,1% |
| OKX | Perp | 28,41B | 28,53B | −118,3M | 49,9% | 21,8% |
| Binance | Spot | 4,68B | 4,60B | +79,28M | 50,4% | 3,6% |
| Bybit | Spot | 2,75B | 2,83B | −78,97M | 49,3% | 2,1% |
| Bybit | Perp | 19,02B | 19,08B | −59,37M | 49,9% | 14,6% |
| OKX | Spot | 1,77B | 1,82B | −56,93M | 49,2% | 1,4% |

**Verificación:** suma por exchange = −512,39 M contra totales −512,5 M (0,02%) ✓.

### Vista 4H — In view 11-18 13:00 – 12-18 17:00 (sitio) → 2026-11-18T16:00Z / 2026-12-18T20:00Z (≈30 días)

| Panel | Valor |
|---|---|
| Futures CVD · in view | **−10,53B** (Buy 654,9B · Sell 665,4B) |
| Spot CVD · in view | **−1,60B** (Buy 70,53B · Sell 72,13B) |
| Taker buy % · in view | 49,6% (Futuros 49,6% · Spot 49,4%) |
| Spot vs futures | **Both selling** |
| Latest divergence | Bull div · 1d ago · confirmada 12-17 09:00 · 45.515,0 (sitio) → 2026-12-17T12:00Z |

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 654,9B | 665,4B | **−10,53B** | 49,6% | 90,2% |
| Σ Spot total | Spot | 70,53B | 72,13B | **−1,60B** | 49,4% | 9,8% |
| Binance | Perp | 330,3B | 335,6B | −5,23B | 49,6% | 45,5% |
| Hyperliquid | Perp | 68,01B | 70,11B | −2,10B | 49,2% | 9,4% |
| OKX | Perp | 153,0B | 155,1B | −2,07B | 49,7% | 21,1% |
| Coinbase | Spot | 15,43B | 16,61B | **−1,18B** | 48,2% | 2,2% |
| Bybit | Perp | 103,5B | 104,6B | −1,12B | 49,7% | 14,2% |
| Binance | Spot | 28,63B | 29,19B | −559,8M | 49,5% | 4,0% |
| Bybit | Spot | 15,10B | 14,91B | +181,5M | 50,3% | 2,1% |
| OKX | Spot | 11,37B | 11,41B | −42,14M | 49,9% | 1,6% |

**Verificación:** suma por exchange = −12,12 B contra totales −12,13 B (0,08%) ✓.

**Restauración:** la cabecera volvió a `BTC · 15m` ✓.

## B3 · Orderbook Heatmap — 4 vistas

**Capturas:** B3a 2026-12-18T21:41:06Z · B3b 21:41:28Z · B3c 21:41:47Z · B3d 21:42:07Z

### B3a · Futures aggregate (5/5) — `?exName=agg&type=Futures`

| Campo | Valor |
|---|---|
| Par / venue | BTC · Perp · Futures aggregate · **5/5 mercados** · 1m · Live |
| Last price | 45.600,4 (Bid 45.590,0 · Ask 45.600,0) |
| Bid depth · 1% abajo | **471,7M** (10K BTC) |
| Ask depth · 1% arriba | **460,0M** (10K BTC) |
| Imbalance ±1% | **+1,3%** (bids heavier) · 5 min antes **+3,0%** |
| Largest bid wall | 45.510 · 18,38M · −0,18% del precio · up 3m |
| Largest ask wall | 46.190 · 24,81M · +1,32% del precio · up 4m |
| Colour range | 0 – $23,74M · Price grid 10 · Depth band ±1% |

**Escalera completa (Latest book · Grid 10 · Bid 45.590,0 · Ask 45.600,0 · Spread 10,0):**

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 45.820 | 282 | 12,91M | 263,3M |
| 45.810 | 163 | 7,49M | 250,4M |
| 45.800 | 217 | 9,96M | 242,9M |
| 45.790 | 99,6 | 4,56M | 232,9M |
| 45.780 | 149 | 6,81M | 228,4M |
| 45.770 | 181 | 8,28M | 221,6M |
| 45.760 | 279 | 12,75M | 213,3M |
| 45.750 | 240 | 10,99M | 200,5M |
| 45.740 **Wall** | 282 | 12,91M | 189,5M |
| 45.730 | 319 | 14,58M | 176,6M |
| 45.720 | 351 | 16,04M | 162,1M |
| 45.710 **Wall** | 293 | 13,38M | 146,0M |
| 45.700 **Wall** | 246 | 11,23M | 132,6M |
| 45.690 **Wall** | 407 | 18,59M | 121,4M |
| 45.680 **Wall** | 224 | 10,23M | 102,8M |
| 45.670 | 246 | 11,23M | 92,58M |
| 45.660 | 379 | 17,33M | 81,35M |
| 45.650 **Wall** | 209 | 9,55M | 64,02M |
| 45.640 **Wall** | 273 | 12,47M | 54,47M |
| 45.630 **Wall** | 434 | 19,79M | 42,01M |
| 45.620 | 227 | 10,36M | 22,22M |
| 45.610 | 154 | 7,00M | 11,86M |
| 45.600 | 63,1 | 2,88M | 4,86M |
| 45.590 | 43,6 | 1,99M | 1,99M |
| **45.595,0 · Spread 10,0** | | | |
| 45.580 | 156 | 7,11M | 7,11M |
| 45.570 | 303 | 13,81M | 20,92M |
| 45.560 | 309 | 14,09M | 35,01M |
| 45.550 | 268 | 12,19M | 47,20M |
| 45.540 | 225 | 10,25M | 57,44M |
| 45.530 | 186 | 8,45M | 65,89M |
| 45.520 | 245 | 11,17M | 77,07M |
| 45.510 **Wall** | 404 | 18,38M | 95,45M |
| 45.500 | 379 | 17,25M | 112,7M |
| 45.490 **Wall** | 264 | 12,01M | 124,7M |
| 45.480 | 326 | 14,82M | 139,5M |
| 45.470 | 300 | 13,64M | 153,2M |
| 45.460 | 100 | 4,56M | 157,7M |
| 45.450 | 244 | 11,08M | 168,8M |
| 45.440 | 331 | 15,02M | 183,8M |
| 45.430 **Wall** | 376 | 17,10M | 200,9M |
| 45.420 | 156 | 7,07M | 208,0M |
| 45.410 | 242 | 10,98M | 219,0M |
| 45.400 | 291 | 13,22M | 232,2M |
| 45.390 | 125 | 5,69M | 237,9M |
| 45.380 | 155 | 7,02M | 244,9M |
| 45.370 | 261 | 11,85M | 256,8M |
| 45.360 | 287 | 13,01M | 269,8M |
| 45.350 | 297 | 13,45M | 283,2M |

### B3b · Spot aggregate (7/7) — `?exName=agg&type=SPOT`

| Campo | Valor |
|---|---|
| Par / venue | BTC · Spot · Spot aggregate · **7/7 mercados** (Binance, Coinbase, OKX, Bitget, Gate, Kraken, Bitfinex) · 1m |
| Last price | 45.593,9 (Bid 45.590,0 · Ask 45.600,0) |
| Bid depth · 1% abajo | **73,33M** (1,6K BTC) |
| Ask depth · 1% arriba | **76,77M** (1,7K BTC) |
| Imbalance ±1% | **−2,3%** (asks heavier) · 5 min antes **−6,7%** |
| Largest bid wall | 45.190 · 5,59M · −0,88% · up 16s |
| Largest ask wall | 46.160 · 9,35M · +1,25% · up 5,7h |
| Colour range | 0 – $6,44M |

*(Escalera no transcripta: por método, solo Futures aggregate y Coinbase Spot.)*

### B3c · Coinbase Spot BTC-USD — `?exName=Coinbase&type=SPOT`

| Campo | Valor |
|---|---|
| Par / venue | BTC-USD · Spot · Coinbase · 1m |
| Last price | 45.539,0 (Bid 45.530,0 · Ask 45.550,0) |
| Bid depth · 1% abajo | **12,58M** (278 BTC) |
| Ask depth · 1% arriba | **12,07M** (264 BTC) |
| Imbalance ±1% | **+2,1%** (bids heavier) · 5 min antes **+24,4%** |
| Largest bid wall | 45.150 · 5,25M · −0,85% · up 2m |
| Largest ask wall | 45.940 · 4,83M · +0,89% · up 5m |
| Colour range | 0 – $3,25M |

**Escalera completa (Latest book · Grid 10 · Bid 45.530,0 · Ask 45.550,0 · Spread 20,0):**

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 45.770 | — | — | 5,11M |
| 45.760 | — | — | 5,11M |
| 45.750 | — | — | 5,11M |
| 45.740 | — | — | 5,11M |
| 45.730 | — | — | 5,11M |
| 45.720 | 2,32 | 106K | 5,11M |
| 45.710 | 3,11 | 142K | 5,00M |
| 45.700 | 2,98 | 136K | 4,86M |
| 45.690 | 2,22 | 101K | 4,73M |
| 45.680 | 14,2 | 651K | 4,62M |
| 45.670 | 4,72 | 216K | 3,97M |
| 45.660 | 3,00 | 137K | 3,76M |
| 45.650 | 12,4 | 566K | 3,62M |
| 45.640 | 8,70 | 397K | 3,06M |
| 45.630 | 3,37 | 154K | 2,66M |
| 45.620 | 5,83 | 266K | 2,50M |
| 45.610 | 6,36 | 290K | 2,24M |
| 45.600 | 3,91 | 178K | 1,95M |
| 45.590 | 6,32 | 288K | 1,77M |
| 45.580 | 9,86 | 450K | 1,48M |
| 45.570 | 10,4 | 475K | 1,03M |
| 45.560 | 9,11 | 415K | 556K |
| 45.550 | 3,10 | 141K | 141K |
| 45.540 | 0 | — | — |
| **45.540,0 · Spread 20,0** | | | |
| 45.530 | 2,47 | 112K | 112K |
| 45.520 | 10,1 | 459K | 572K |
| 45.510 | 7,88 | 359K | 930K |
| 45.500 | 6,39 | 291K | 1,22M |
| 45.490 | 6,73 | 306K | 1,53M |
| 45.480 | 3,80 | 173K | 1,70M |
| 45.470 | 7,82 | 356K | 2,06M |
| 45.460 | 5,85 | 266K | 2,32M |
| 45.450 | 10,6 | 481K | 2,80M |
| 45.440 | 4,68 | 212K | 3,02M |
| 45.430 | 2,63 | 120K | 3,13M |
| 45.420 | 13,8 | 627K | 3,76M |
| 45.410 | 2,34 | 106K | 3,87M |
| 45.400 | 3,98 | 181K | 4,05M |
| 45.390 | 14,8 | 673K | 4,72M |
| 45.380 | 3,13 | 142K | 4,86M |
| 45.370 | 2,28 | 104K | 4,97M |
| 45.360 | — | — | 4,97M |
| 45.350 | — | — | 4,97M |
| 45.340 | 1,53 | 69,4K | 5,04M |
| 45.330 | 12,6 | 573K | 5,61M |
| 45.320 | — | — | 5,61M |
| 45.310 | — | — | 5,61M |
| 45.300 | 2,05 | 92,9K | 5,70M |

### B3d · Binance Perp BTCUSDT — `?exName=Binance&type=Futures` (vista por defecto, queda aquí)

| Campo | Valor |
|---|---|
| Par / venue | BTCUSDT · Perp · Binance · 1m |
| Last price | 45.579,8 (Bid 45.570,0 · Ask 45.580,0) |
| Bid depth · 1% abajo | **117,3M** (2,6K BTC) |
| Ask depth · 1% arriba | **93,73M** (2,0K BTC) |
| Imbalance ±1% | **+11,2%** (bids heavier) · 5 min antes **+16,9%** |
| Largest bid wall | 45.130 · 15,84M · −0,97% · up 2m |
| Largest ask wall | 46.190 · 15,58M · +1,36% · up 2,8h |
| Colour range | 0 – $13,24M |

## B4 · Orderbook agregado

**URL:** `https://www.coinglass.com/orderbook/BTC` · **Captura:** 2026-12-18T21:42:27Z

| Campo | Valor |
|---|---|
| Precio | 45.582,7 (−0,57%) |
| Mercados | **6/27** (sin cambio respecto de la corrida del 17-dic) |
| Merged order book | 39 niveles · mid ±0,42% · 6 mercados |
| Step | $10 · Live 320 ms |
| **Within 0,5% of the mid** | **Bids $234,07M · Asks $233,75M · Imbalance +0,1%** |
| Narrowest book | ±0,000% · hora del sitio 18:42:26 (UTC-3) → 2026-12-18T21:42:26Z |
| Dentro de +0,5% | 5.128,28 BTC · $233,75M |
| Dentro de −0,5% | 5.135,19 BTC · $234,07M |

**Ladder fusionado completo (Precio · Size · Value · Total depth):**

| Precio | Size | Value | Total |
|---|---|---|---|
| 45.770 | 142,4 | 6,52M | 4.174 |
| 45.760 | 200,4 | 9,17M | 4.031 |
| 45.750 | 116,7 | 5,34M | 3.831 |
| 45.740 | 100,1 | 4,58M | 3.714 |
| 45.730 | 84,5 | 3,87M | 3.614 |
| 45.720 | 160,3 | 7,33M | 3.530 |
| 45.710 | 338,8 | 15,5M | 3.369 |
| 45.700 | 349,5 | 16M | 3.031 |
| 45.690 | 206,4 | 9,43M | 2.681 |
| 45.680 | 319,8 | 14,6M | 2.475 |
| 45.670 | 240,9 | 11M | 2.155 |
| 45.660 | 304,4 | 13,9M | 1.914 |
| 45.650 | 248,8 | 11,4M | 1.610 |
| 45.640 | 179,0 | 8,17M | 1.361 |
| 45.630 | 500,4 | 22,8M | 1.182 |
| 45.620 | 231,5 | 10,6M | 681 |
| 45.610 | 167,8 | 7,65M | 450 |
| 45.600 | 166,7 | 7,6M | 282 |
| 45.590 | 90,9 | 4,14M | 115 |
| **45.581,5 · Bid 17,3 · Ask 24,6** | | | |
| 45.570 | 106,6 | 4,86M | 110 |
| 45.560 | 155,7 | 7,09M | 258 |
| 45.550 | 176,0 | 8,02M | 433 |
| 45.540 | 178,5 | 8,13M | 612 |
| 45.530 | 230,9 | 10,5M | 843 |
| 45.520 | 190,3 | 8,66M | 1.033 |
| 45.510 | 227,0 | 10,3M | 1.260 |
| 45.500 | 267,1 | 12,2M | 1.527 |
| 45.490 | 268,9 | 12,2M | 1.796 |
| 45.480 | 222,5 | 10,1M | 2.018 |
| 45.470 | 278,9 | 12,7M | 2.297 |
| 45.460 | 337,8 | 15,4M | 2.635 |
| 45.450 | 126,1 | 5,73M | 2.761 |
| 45.440 | 252,5 | 11,5M | 3.014 |
| 45.430 | 278,6 | 12,7M | 3.292 |
| 45.420 | 165,6 | 7,52M | 3.458 |
| 45.410 | 129,7 | 5,89M | 3.588 |
| 45.400 | 145,9 | 6,62M | 3.733 |
| 45.390 | 167,9 | 7,62M | 3.901 |
| 45.380 | 122,7 | 5,57M | 4.024 |

**Market matrix (venues del libro fusionado):** Binance Futures USDT · OKX Futures USDT · Bybit Futures USDT · Hyperliquid Futures USD · Binance Futures USDC · Bybit Futures USDC.

## B5 · Large Orders

**URL:** `https://www.coinglass.com/large-orderbook-statistics/BTC` · **Captura:** 2026-12-18T21:42:47Z (relectura de verificación 21:43:00Z)

### Configuración y resumen

| Campo | Valor |
|---|---|
| Symbol / Timeframe | BTC · **15m** |
| Exchanges | **5/14** (filtro del sitio, sin tocar) |
| Size threshold | **≥ $1M** |
| Last price | 45.621,3 (24h −0,62%) |
| **Wall imbalance bid : ask** | **48 : 52** ($1,36B bid · $1,48B ask) |
| Nearest ask wall | **45.624,2 · +0,01% · $6,98M** |
| Nearest bid wall | **45.544,0 · −0,17% · $1,09M** |
| Largest wall | **$44,6M · Ask walls 744.000 · 3d 2h** |
| Open walls | **861 órdenes** · 1h placed **428** · Cancelled **0** |
| Wall structure (últimas 12) | **Ask resistance · net selling** |
| Remaining wall size | Bid $1,36B · Ask $1,48B (10 venues en la lista) |

> **El panel "Largest wall" está contaminado y NO es citable:** el panel mide el muro mayor sin límite de distancia, así que lo domina una orden lejana (744.000, más de 1.500% por encima del precio): **no citable como nivel relevante**. `muro_ask_mayor_precio` va `null` por la regla de 10%. El dato útil son los muros cercanos, arriba.
>
> **Estadística del sitio sobre la estructura:** "Asks overhead and still selling: 36% up after 16h for the same setup over the last 3 days (sample 33)". **Estadística del sitio, muestra chica, no citable.**

### Por exchange (neto, bids y asks) — con verificación de identidad

| Venue | Net walls (sitio) | Bid walls | Ask walls | Bids − Asks | Identidad |
|---|---|---|---|---|---|
| Binance Perp | +$131M | $357M | $226M | +131M | ✓ exacta |
| Binance Spot | −$19M | $335M | $354M | −19M | ✓ exacta |
| OKX Perp | −$18,8M | $37,6M | $56,4M | −18,8M | ✓ exacta |
| OKX Spot | +$14M | $15,2M | $1,18M | +14,02M | ✓ 0,1% |
| **Bybit Perp** | **+$27,8M** | **$169M** | **$142M** | **+27M** | **✗ 3,0% → null** |
| Bybit Spot | +$19,1M | $22,6M | $3,54M | +19,06M | ✓ 0,2% |
| Coinbase Spot | −$364M | $158M | $522M | −364M | ✓ exacta |
| Hyperliquid Perp | +$86,9M | $263M | $176M | +87M | ✓ 0,1% |

**Verificación agregada:** suma de bid walls por venue = $1.357,4M contra Remaining Bid $1,36B ✓ (0,2%); suma de ask walls = $1.481,1M contra Remaining Ask $1,48B ✓ (0,07%). Esto demuestra que los montos enteros de esta corrida **no** sufren el defecto de ceros finales: el desvío de Bybit Perp es redondeo a tres cifras significativas más movimiento entre lecturas.

**Procedimiento aplicado a Bybit Perp:** se probaron ×10 y ×100 sobre cada uno de los tres valores; ninguna corrección cierra la identidad dentro del 2%. Se esperó 3,5 s y se releyó: la segunda lectura devolvió neto +$22,3M con bid $16M y ask $137M (16 − 137 = −121M, peor todavía; ×10 sobre el bid da 160 − 137 = 23 contra 22,3, un 3,1%, tampoco cierra). Por regla, **`muros_neto_por_venue[Bybit Perp] = null`**.

*(Por método no se transcribe la lista de muros: la página solo renderiza ~35 de ~861 filas y los muros viven segundos. Basta el resumen y la tabla por venue.)*
