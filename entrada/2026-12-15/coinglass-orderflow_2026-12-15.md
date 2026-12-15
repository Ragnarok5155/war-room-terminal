---
schema: 3
doc: orderflow
fecha: 2026-12-15
captura_utc_inicio: 2026-12-15T21:38
captura_utc_fin: 2026-12-15T21:42
btc_precio: 45232.0
viewport: 1600x1200
cvd_15m_ventana: 2026-12-14T00:15/2026-12-15T21:30
cvd_15m_futuros: -828500000
cvd_15m_spot: -231000000
cvd_15m_taker_buy_pct: 49.3
cvd_15m_lectura: "Both selling"
cvd_15m_coinbase_spot_delta: -197900000
cvd_1h_ventana: 2026-12-08T08:00/2026-12-15T21:00
cvd_1h_futuros: 858000000
cvd_1h_spot: -734300000
cvd_1h_taker_buy_pct: 50.0
cvd_1h_lectura: "Perp-driven"
cvd_1h_coinbase_spot_delta: -416700000
cvd_4h_ventana: 2026-11-15T16:00/2026-12-15T20:00
cvd_4h_futuros: -10990000000
cvd_4h_spot: -1550000000
cvd_4h_taker_buy_pct: 49.6
cvd_4h_lectura: "Both selling"
cvd_4h_coinbase_spot_delta: -1210000000
cvd_mercados_seleccionados: "8/21"
footprint_15m_delta_barra: -35.6
footprint_15m_poc: 45260
footprint_4h_delta_in_view: 655
footprint_4h_ventana: 2026-12-14T16:00/2026-12-15T20:00
footprint_senal: "Divergence Bullish · Drop without taker selling · 20h ago"
libro_futagg_bid_depth_1pct: 446100000
libro_futagg_ask_depth_1pct: 425100000
libro_futagg_imbalance_1pct: 2.4
libro_futagg_imbalance_5min_antes: 3.4
libro_futagg_muro_bid_precio: 44670
libro_futagg_muro_bid_usd: 22570000
libro_futagg_muro_ask_precio: 45420
libro_futagg_muro_ask_usd: 21320000
libro_futagg_mercados: "5/5"
libro_spotagg_bid_depth_1pct: 73060000
libro_spotagg_ask_depth_1pct: 74530000
libro_spotagg_imbalance_1pct: -1.0
libro_spotagg_imbalance_5min_antes: -14.0
libro_spotagg_muro_bid_precio: 45140
libro_spotagg_muro_bid_usd: 5870000
libro_spotagg_muro_ask_precio: 45600
libro_spotagg_muro_ask_usd: 5870000
libro_spotagg_mercados: "7/7"
libro_coinbase_bid_depth_1pct: 10700000
libro_coinbase_ask_depth_1pct: 11680000
libro_coinbase_imbalance_1pct: -4.4
libro_coinbase_imbalance_5min_antes: -17.5
libro_coinbase_muro_bid_precio: 44770
libro_coinbase_muro_bid_usd: 4220000
libro_coinbase_muro_ask_precio: 45530
libro_coinbase_muro_ask_usd: 4450000
libro_binance_bid_depth_1pct: 124200000
libro_binance_ask_depth_1pct: 88640000
libro_binance_imbalance_1pct: 16.7
libro_binance_imbalance_5min_antes: -2.3
libro_binance_muro_bid_precio: 44670
libro_binance_muro_bid_usd: 17270000
libro_binance_muro_ask_precio: 45810
libro_binance_muro_ask_usd: 15100000
libro_agregado_mercados: "6/27"
libro_agregado_bids_05pct: 236540000
libro_agregado_asks_05pct: 213580000
libro_agregado_imbalance_05pct: 5.1
muro_bid_mayor_precio: 45165.5
muro_bid_mayor_usd: 1200000
muro_ask_mayor_precio: null
muro_ask_mayor_usd: 44600000
muro_mayor_edad: "2h 12m"
muros_bid_ask_ratio: 1.0
muros_abiertos: 839
muros_colocados_1h: 466
muros_cancelados_1h: 0
muros_exchanges_seleccionados: "5/14"
muros_neto_por_venue:
  binance_perp: 155000000
  binance_spot: -28400000
  okx_perp: 29100000
  okx_spot: 5500000
  bybit_perp: 62300000
  bybit_spot: 13500000
  coinbase_spot: -367000000
  hyperliquid_perp: 130000000
anomalias:
  - "B5 Binance Spot: la identidad neto = bids − asks no cerraba con los valores mostrados (−28,4 vs 312 − 34 = 278). Corrigiendo el defecto de ceros finales de CoinGlass, ask walls $34M → $340M, la identidad cierra (312 − 340 = −28, 1,4% de desvío). Se usan los valores corregidos."
  - "B5 Bybit Perp: no cerraba (+62,3 vs 16 − 97,4 = −81,4). Corrigiendo bid walls $16M → $160M cierra (160 − 97,4 = 62,6, 0,5% de desvío). Se usan los valores corregidos."
  - "B5 Hyperliquid Perp: no cerraba (+13 vs 282 − 152 = 130). Corrigiendo el neto $13M → $130M cierra exacto. Se usa el valor corregido."
  - "B5: la configuración declara 5/14 exchanges pero el pie de la tabla dice '10 venues' y el panel por exchange lista 8. Discrepancia del propio sitio; se transcriben los 8 venues con cifras."
  - "B4: el sitio muestra '6/27 markets'; en la corrida anterior era 6/26. El filtro de mercados SELECCIONADOS no cambió (6); cambió el universo disponible (26 → 27)."
  - "B5: no se transcribe la lista de muros (la página renderiza ~35 de 839 filas y los muros viven segundos). Se transcriben el resumen y la tabla por venue, según el método."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);
# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*,
# libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h,
# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra
# oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las
# vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están
# en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Order Flow · 2026-12-15

- **Hora local de captura:** 18:38 – 18:42 (UTC-3)
- **Ventana UTC:** 2026-12-15T21:38 / 2026-12-15T21:42
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200.
- **Anomalías:** 6 (ver frontmatter). Tres son correcciones del defecto de ceros finales de CoinGlass, verificadas contra la identidad aritmética.

## Síntesis de order flow

- Los tres libros apuntan en direcciones distintas, lo cual es esperable porque miden cosas distintas: perpetuos agregados +2,4% (bids pesados), spot agregado −1,0% (asks pesados), Coinbase Spot −4,4% (asks pesados) y Binance Perp +16,7% (bids pesados). El libro de EE. UU. (Coinbase) es el único de los cuatro que empeoró para los compradores en los últimos 5 minutos de lectura (de −17,5% a −4,4% es una mejora; el nivel sigue del lado de la oferta).
- **El CVD es consistentemente vendedor en las tres ventanas salvo la de 1H.** En 4H (30 días de ventana, 11-15 16:00 – 12-15 20:00 UTC) futuros −10,99B y spot −1,55B: un mes entero de venta agresiva neta. En 15m (37 h) también ambos vendiendo. Solo en 1H (7,5 días) los futuros muestran +858M contra spot −734,3M: "Perp-driven", perpetuos comprando contra spot vendiendo.
- **Coinbase Spot es el vendedor más persistente de todos los venues y en todas las ventanas:** −197,9M en 15m, −416,7M en 1H, −1,21B en 4H, siempre con el buy% más bajo del panel (43,1% / 46,1% / 48,1%). Esto cruza directamente con los 83 días de Coinbase Premium negativo de A7.
- El footprint de 4H muestra Delta in view **+655** (ventana 12-14 16:00 – 12-15 20:00 UTC, ~28 h) con la señal del sitio "Divergence Bullish · Drop without taker selling". La barra de 15m en formación tiene delta −35,6 con POC en 45.260: agresión mínima, nada decisivo.
- Delta positivo en el footprint de 4H mientras el CVD de 4H está profundamente negativo no es contradicción: son ventanas distintas (28 h vs 30 días).
- **Los muros grandes están perfectamente balanceados: 50:50, $1,40B de cada lado.** El sitio lo describe como "Balanced · net selling". 839 muros abiertos, 466 colocados en la última hora y **0 cancelados**, lo cual es inusual y vale seguir.
- El muro mayor es de ask, $44,6M, con 2h 12m de edad. Los muros cercanos están casi pegados al precio: ask a +0,04% ($1,45M) y bid a −0,15% ($1,2M).
- Coinbase Spot vuelve a destacar en B5 con **−$367M de muros netos** (bids $157M contra asks $524M): el único venue con una inclinación vendedora masiva en el libro de órdenes grandes.
- El libro agregado de B4 (±0,5%, 6 mercados) da bids $236,54M contra asks $213,58M, imbalance **+5,1%**: ligeramente a favor del comprador en la banda estrecha, en contra de lo que dice Coinbase en la banda ±1%.

## B1 · Footprint BTC

`https://www.coinglass.com/footprint/BTC` · captura 2026-12-15T21:38Z

**Instrumento:** BTCUSDT Perp · Binance · 15m (vista por defecto, restaurada al terminar)

### Barra en formación (15m)

**12-15 18:30 (hora del sitio, UTC-3) = 2026-12-15T21:30 UTC** — verificación horaria: 21:30 cae dentro de los 15 minutos previos a la captura (21:38). ✓

- Último precio · Binance Perp: 45.184,8 (−2,69% 24h)
- O 45.270,0 · H 45.367,5 · L 45.168,2 · C 45.184,8 (−0,19%)
- **Delta de la barra: −35,6 (−2%)** · Taker buys 761 · Taker sells 797
- Volumen 1,6K · 40K trades · tamaño medio 0,039
- Max Delta ≈ +6,97 · Min Delta ≈ −104
- **POC: 45.260** · Value area 45.180 – 45.320
- Imbalances buy·sell: 0 · 2 · Large-trade cells: 0 · ratio 300%
- OI change: −162
- Unfinished auction: Top · Bottom
- Delta in view: −540 · ventana 12-15 16:45 – 12-15 18:30 (sitio, UTC-3) = 2026-12-15T19:45 / 2026-12-15T21:30 UTC
- Latest signal: **Divergence · Bullish · "Drop without taker selling" · 20h ago**

**Perfil de la barra en formación:**

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 45,360 | 4.05 | 29.9 | +25.9 |
| 45,340 | 135 | 91.2 | −43.6 |
| 45,320 | 43.1 | 47.5 | +4.37 |
| 45,300 | 34.5 | 30.0 | −4.46 |
| 45,280 | 109 | 75.9 | −33.5 |
| **45,260** | 156 | 127 | −28.5 |
| 45,240 | 80.2 | 71.2 | −9.00 |
| 45,220 | 97.3 | 145 | +48.0 |
| 45,200 | 66.1 | 68.1 | +2.04 |
| 45,180 | 44.8 | 48.9 | +4.17 |
| 45,160 | 26.8 | 25.8 | −1.01 |

### Vista 4H

**Delta in view: +655** · ventana 12-14 13:00 – 12-15 17:00 (sitio, UTC-3) = **2026-12-14T16:00 / 2026-12-15T20:00 UTC** (~28 h, el delta del día y algo más)

Barra en formación 4H (12-15 17:00 sitio = 20:00 UTC):
- O 45.459,5 · H 45.557,3 · L 45.127,5 · C 45.192,6 (−0,59%)
- Delta −317 (−3%) · Taker buys 6,0K · Taker sells 6,3K
- Volumen 12K · 307K trades · tamaño medio 0,04
- Max Delta ≈ +459 · Min Delta ≈ −321
- POC 45.400 · Value area 45.200 – 45.500
- Imbalances buy·sell 0 · 1 · Large-trade cells 0
- OI change: +205
- Latest signal: Bull div · "Lower low, higher Cumulative Delta" · 4d ago

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 45,500 | 231 | 405 | +174 |
| 45,400 | 1.9K | 2.2K | +285 |
| 45,300 | 2.1K | 1.7K | −378 |
| 45,200 | 1.6K | 1.3K | −329 |
| 45,100 | 433 | 363 | −69.6 |

**Restauración verificada:** la cabecera volvió a decir `15m`.

## B2 · CVD BTC

`https://www.coinglass.com/cvd/BTC` · captura 2026-12-15T21:39Z–21:41Z

Mercados seleccionados en el filtro: **8/21** (sin cambios; no tocar, la comparabilidad entre días depende de ello). Cada vista mide su **rango visible**, no una barra.

### Vista 15m · in view 12-13 21:15 – 12-15 18:30 (sitio, UTC-3) = 2026-12-14T00:15 / 2026-12-15T21:30 UTC (~45 h)

- Futures CVD: **−828,5M** (Buy 34,39B · Sell 35,22B)
- Spot CVD: **−231,0M** (Buy 3,40B · Sell 3,63B)
- Taker buy %: 49,3% (Futures 49,4% · Spot 48,4%)
- Lectura: **Both selling** — "Spot and futures both net selling"
- Última divergencia (Combined): Bull div, 1d ago, confirmada 12-14 16:15 · 46.709,4

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 34.39B | 35.22B | −828.5M | 49.4% | 90.8% |
| Σ Spot total | Spot | 3.40B | 3.63B | −231.0M | 48.4% | 9.2% |
| OKX | Perp | 8.30B | 8.65B | −347.5M | 49.0% | 22.1% |
| Binance | Perp | 17.31B | 17.51B | −202.5M | 49.7% | 45.4% |
| Coinbase | Spot | 619.8M | 817.8M | −197.9M | 43.1% | 1.9% |
| Hyperliquid | Perp | 3.40B | 3.56B | −163.4M | 48.8% | 9.1% |
| Bybit | Perp | 5.38B | 5.50B | −115.1M | 49.5% | 14.2% |
| Binance | Spot | 1.51B | 1.42B | +83.71M | 51.4% | 3.8% |
| OKX | Spot | 526.2M | 589.9M | −63.75M | 47.1% | 1.5% |
| Bybit | Spot | 749.5M | 802.6M | −53.05M | 48.3% | 2.0% |

**Verificación:** suma de deltas por exchange = −1.059,49M vs total (futuros + spot) = −1.059,5M. ✓

### Vista 1H · in view 12-08 05:00 – 12-15 18:00 (sitio, UTC-3) = 2026-12-08T08:00 / 2026-12-15T21:00 UTC (~7,5 días)

- Futures CVD: **+858,0M** (Buy 121,9B · Sell 121,0B)
- Spot CVD: **−734,3M** (Buy 11,69B · Sell 12,43B)
- Taker buy %: 50,0% (Futures 50,2% · Spot 48,5%)
- Lectura: **Perp-driven** — "Futures net buying · spot net selling"
- Última divergencia: Bull div, 1d ago, confirmada 12-14 04:00 · 47.317,2

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 121.9B | 121.0B | +858.0M | 50.2% | 91.0% |
| Σ Spot total | Spot | 11.69B | 12.43B | −734.3M | 48.5% | 9.0% |
| Binance | Perp | 62.60B | 61.47B | +1.13B | 50.5% | 46.5% |
| Coinbase | Spot | 2.49B | 2.91B | −416.7M | 46.1% | 2.0% |
| Hyperliquid | Perp | 11.44B | 11.74B | −304.2M | 49.3% | 8.7% |
| Binance | Spot | 4.88B | 5.17B | −286.1M | 48.6% | 3.8% |
| Bybit | Spot | 2.40B | 2.48B | −82.90M | 49.2% | 1.8% |
| Bybit | Perp | 18.95B | 18.88B | +64.78M | 50.1% | 14.2% |
| OKX | Spot | 1.92B | 1.87B | +51.43M | 50.7% | 1.4% |
| OKX | Perp | 28.87B | 28.90B | −31.55M | 50.0% | 21.6% |

**Verificación:** suma de deltas = +124,76M vs total +123,7M → 0,86% sobre el total. Dentro de tolerancia (1%).

### Vista 4H · in view 11-15 13:00 – 12-15 17:00 (sitio, UTC-3) = 2026-11-15T16:00 / 2026-12-15T20:00 UTC (~30 días)

- Futures CVD: **−10,99B** (Buy 645,0B · Sell 655,9B)
- Spot CVD: **−1,55B** (Buy 70,40B · Sell 71,95B)
- Taker buy %: 49,6% (Futures 49,6% · Spot 49,5%)
- Lectura: **Both selling**
- Última divergencia: Bull div, 3d ago, confirmada 12-12 05:00 · 47.646,7

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 645.0B | 655.9B | −10.99B | 49.6% | 90.1% |
| Σ Spot total | Spot | 70.40B | 71.95B | −1.55B | 49.5% | 9.9% |
| Binance | Perp | 325.6B | 331.4B | −5.87B | 49.6% | 45.5% |
| Hyperliquid | Perp | 67.52B | 69.70B | −2.18B | 49.2% | 9.5% |
| OKX | Perp | 150.0B | 152.1B | −2.07B | 49.7% | 20.9% |
| Coinbase | Spot | 15.37B | 16.58B | −1.21B | 48.1% | 2.2% |
| Bybit | Perp | 101.8B | 102.7B | −864.0M | 49.8% | 14.2% |
| Binance | Spot | 28.76B | 29.38B | −622.0M | 49.5% | 4.0% |
| Bybit | Spot | 14.89B | 14.64B | +247.3M | 50.4% | 2.0% |
| OKX | Spot | 11.38B | 11.34B | +33.40M | 50.1% | 1.6% |

**Verificación:** suma de deltas = −12,5353B vs total −12,54B. ✓

**Restauración verificada:** la vista volvió a `15m` con la misma ventana inicial (12-13 21:15 – 12-15 18:30).

## B3 · Orderbook Heatmap (4 vistas)

### B3a · Futures aggregate (5/5 venues)

`…/LiquidityHeatmap/BTC?exName=agg&type=Futures` · captura 2026-12-15T21:40Z · BTC Perp · 1m

- Último precio: 45.212,7 · Bid 45.200,0 · Ask 45.220,0
- **Bid depth ±1% abajo: $446,1M (9,9K BTC)**
- **Ask depth ±1% arriba: $425,1M (9,4K BTC)**
- **Imbalance ±1%: +2,4% (bids heavier)** · 5 min antes: +3,4%
- Mayor muro bid: 44.670 · $22,57M · −1,18% del precio · 20m de antigüedad
- Mayor muro ask: 45.420 · $21,32M · +0,48% del precio · 12m de antigüedad

**Escalera completa** (Grid 10 · Bid 45.200,0 · Ask 45.220,0 · Spread 20,0):

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 45,440 Wall | 354 | 16.08M | 258.8M |
| 45,430 Wall | 176 | 8.00M | 242.7M |
| 45,420 Wall | 469 | 21.32M | 234.7M |
| 45,410 | 101 | 4.58M | 213.4M |
| 45,400 | 235 | 10.65M | 208.8M |
| 45,390 | 223 | 10.10M | 198.2M |
| 45,380 | 328 | 14.89M | 188.1M |
| 45,370 | 43.2 | 1.96M | 173.2M |
| 45,360 | 235 | 10.66M | 171.2M |
| 45,350 | 151 | 6.86M | 160.6M |
| 45,340 | 187 | 8.50M | 153.7M |
| 45,330 Wall | 394 | 17.86M | 145.2M |
| 45,320 | 289 | 13.12M | 127.3M |
| 45,310 | 231 | 10.46M | 114.2M |
| 45,300 | 173 | 7.86M | 103.8M |
| 45,290 | 226 | 10.23M | 95.90M |
| 45,280 | 322 | 14.60M | 85.67M |
| 45,270 | 291 | 13.17M | 71.07M |
| 45,260 | 327 | 14.82M | 57.90M |
| 45,250 | 247 | 11.18M | 43.08M |
| 45,240 | 290 | 13.10M | 31.90M |
| 45,230 | 272 | 12.30M | 18.80M |
| 45,220 | 117 | 5.28M | 6.50M |
| 45,210 | 27.1 | 1.22M | 1.22M |
| — 45,210.0 · Spread 20.0 — | | | |
| 45,200 | 34.5 | 1.56M | 1.56M |
| 45,190 | 125 | 5.65M | 7.21M |
| 45,180 | 232 | 10.49M | 17.70M |
| 45,170 Wall | 263 | 11.90M | 29.60M |
| 45,160 | 325 | 14.70M | 44.30M |
| 45,150 | 238 | 10.75M | 55.04M |
| 45,140 | 262 | 11.85M | 66.89M |
| 45,130 Wall | 344 | 15.53M | 82.43M |
| 45,120 | 232 | 10.46M | 92.88M |
| 45,110 | 345 | 15.58M | 108.5M |
| 45,100 Wall | 203 | 9.16M | 117.6M |
| 45,090 Wall | 330 | 14.89M | 132.5M |
| 45,080 Wall | 357 | 16.09M | 148.6M |
| 45,070 | 306 | 13.79M | 162.4M |
| 45,060 | 124 | 5.58M | 168.0M |
| 45,050 | 281 | 12.68M | 180.7M |
| 45,040 Wall | 313 | 14.08M | 194.7M |
| 45,030 Wall | 408 | 18.37M | 213.1M |
| 45,020 | 202 | 9.09M | 222.2M |
| 45,010 | 187 | 8.44M | 230.6M |
| 45,000 | 244 | 10.97M | 241.6M |
| 44,990 | 98.1 | 4.41M | 246.0M |
| 44,980 Wall | 231 | 10.41M | 256.4M |
| 44,970 Wall | 318 | 14.32M | 270.7M |

### B3b · Spot aggregate (7/7 venues)

`…/LiquidityHeatmap/BTC?exName=agg&type=SPOT` · captura 2026-12-15T21:40Z · BTC Spot · 1m

- Último precio: 45.225,5 · Bid 45.220,0 · Ask 45.230,0
- **Bid depth ±1% abajo: $73,06M (1,6K BTC)**
- **Ask depth ±1% arriba: $74,53M (1,6K BTC)**
- **Imbalance ±1%: −1,0% (asks heavier)** · 5 min antes: −14,0%
- Mayor muro bid: 45.140 · $5,87M · −0,18% del precio · 12s de antigüedad
- Mayor muro ask: 45.600 · $5,87M · +0,84% del precio · 12s de antigüedad

Escalera no transcrita (según el método, solo Futures aggregate y Coinbase Spot).

### B3c · Coinbase Spot BTC-USD — el libro de EE. UU.

`…/LiquidityHeatmap/BTC?exName=Coinbase&type=SPOT` · captura 2026-12-15T21:40Z · 1m

- Último precio: 45.179,5 · Bid 45.160,0 · Ask 45.190,0
- **Bid depth ±1% abajo: $10,70M (238 BTC)**
- **Ask depth ±1% arriba: $11,68M (257 BTC)**
- **Imbalance ±1%: −4,4% (asks heavier)** · 5 min antes: −17,5%
- Mayor muro bid: 44.770 · $4,22M · −0,89% del precio · 2m de antigüedad
- Mayor muro ask: 45.530 · $4,45M · +0,80% del precio · 2m de antigüedad

**Escalera completa** (Grid 10 · Bid 45.160,0 · Ask 45.190,0 · Spread 30,0):

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 45,400 | | | 6.24M |
| 45,390 | 12.5 | 568K | 6.24M |
| 45,380 | | | 5.67M |
| 45,370 | | | 5.67M |
| 45,360 | | | 5.67M |
| 45,350 | 2.34 | 106K | 5.67M |
| 45,340 | 2.26 | 102K | 5.56M |
| 45,330 | 14.3 | 647K | 5.46M |
| 45,320 | 4.58 | 208K | 4.82M |
| 45,310 | 14.2 | 646K | 4.61M |
| 45,300 | 2.58 | 117K | 3.96M |
| 45,290 | 2.80 | 127K | 3.84M |
| 45,280 | 12.7 | 577K | 3.72M |
| 45,270 | 8.05 | 364K | 3.14M |
| 45,260 | 5.42 | 246K | 2.78M |
| 45,250 | 5.63 | 255K | 2.53M |
| 45,240 | 4.77 | 216K | 2.28M |
| 45,230 | 5.62 | 254K | 2.06M |
| 45,220 | 8.38 | 379K | 1.81M |
| 45,210 | 11.4 | 514K | 1.43M |
| 45,200 | 10.4 | 468K | 913K |
| 45,190 | 9.85 | 445K | 445K |
| 45,180 | 0 | | |
| 45,170 | 0 | | |
| — 45,175.0 · Spread 30.0 — | | | |
| 45,160 | 5.14 | 232K | 232K |
| 45,150 | 3.77 | 170K | 403K |
| 45,140 | 6.59 | 297K | 700K |
| 45,130 | 5.62 | 254K | 954K |
| 45,120 | 4.52 | 204K | 1.16M |
| 45,110 | 3.52 | 159K | 1.32M |
| 45,100 | 5.56 | 251K | 1.57M |
| 45,090 | 2.22 | 100K | 1.67M |
| 45,080 | 7.91 | 357K | 2.02M |
| 45,070 | 13.2 | 593K | 2.62M |
| 45,060 | 3.05 | 137K | 2.75M |
| 45,050 | 4.61 | 208K | 2.96M |
| 45,040 | 13.7 | 617K | 3.58M |
| 45,030 | 2.25 | 101K | 3.68M |
| 45,020 | 2.59 | 117K | 3.80M |
| 45,010 | 4.81 | 217K | 4.01M |
| 45,000 | 6.60 | 297K | 4.31M |
| 44,990 | | | 4.31M |
| 44,980 | | | 4.31M |
| 44,970 | 2.29 | 103K | 4.41M |
| 44,960 | | | 4.41M |
| 44,950 | | | 4.41M |
| 44,940 | | | 4.41M |
| 44,930 | 12.4 | 559K | 4.97M |

### B3d · Binance Perp BTCUSDT

`…/LiquidityHeatmap/BTC?exName=Binance&type=Futures` · captura 2026-12-15T21:41Z · 1m

- Último precio: 45.205,2 · Bid 45.200,0 · Ask 45.210,0
- **Bid depth ±1% abajo: $124,2M (2,8K BTC)**
- **Ask depth ±1% arriba: $88,64M (2,0K BTC)**
- **Imbalance ±1%: +16,7% (bids heavier)** · 5 min antes: −2,3%
- Mayor muro bid: 44.670 · $17,27M · −1,17% del precio · 6,4h de antigüedad
- Mayor muro ask: 45.810 · $15,10M · +1,35% del precio · 1m de antigüedad

Esta fue la última vista abierta, con lo que la página queda en su vista por defecto.

## B4 · Orderbook agregado

`https://www.coinglass.com/orderbook/BTC` · captura 2026-12-15T21:41Z

- BTC 45.213,7 (−2,45%) · **6/27 markets** · Step $10
- Merged order book: 39 niveles · mid ±0,42% · 6 mercados
- **Within +0,5%: 4.724,12 BTC · $213,58M** (asks)
- **Within −0,5%: 5.232,01 BTC · $236,54M** (bids)
- **Imbalance ±0,5%: +5,1%** · Narrowest book ±0,000% · 18:41:22 (sitio, UTC-3) = 21:41:22 UTC

**Ladder fusionado completo:**

| Precio | Size | Value | Total |
|---|---|---|---|
| 45390 | 276.9 | 12.6M | 3,762 |
| 45380 | 82.3 | 3.73M | 3,485 |
| 45370 | 215.7 | 9.79M | 3,403 |
| 45360 | 156.5 | 7.1M | 3,187 |
| 45350 | 205.6 | 9.32M | 3,031 |
| 45340 | 79.5 | 3.6M | 2,825 |
| 45330 | 408.8 | 18.5M | 2,746 |
| 45320 | 277.7 | 12.6M | 2,337 |
| 45310 | 195.3 | 8.85M | 2,059 |
| 45300 | 203.0 | 9.2M | 1,864 |
| 45290 | 220.9 | 10M | 1,661 |
| 45280 | 308.7 | 14M | 1,440 |
| 45270 | 199.7 | 9.04M | 1,131 |
| 45260 | 228.0 | 10.3M | 932 |
| 45250 | 221.6 | 10M | 704 |
| 45240 | 246.4 | 11.1M | 482 |
| 45230 | 151.1 | 6.84M | 235 |
| 45220 | 46.2 | 2.09M | 84 |
| 45210 | 51.4 | 2.33M | 38 |
| — 45210.8 · Bid 93.0 · Ask 13.2 — | | | |
| 45190 | 191.4 | 8.65M | 271 |
| 45180 | 257.1 | 11.6M | 519 |
| 45170 | 184.8 | 8.35M | 700 |
| 45160 | 157.5 | 7.11M | 858 |
| 45150 | 242.8 | 11M | 1,100 |
| 45140 | 180.1 | 8.13M | 1,281 |
| 45130 | 244.6 | 11M | 1,525 |
| 45120 | 150.9 | 6.81M | 1,676 |
| 45110 | 440.1 | 19.9M | 2,116 |
| 45100 | 233.7 | 10.5M | 2,350 |
| 45090 | 376.0 | 17M | 2,726 |
| 45080 | 293.2 | 13.2M | 3,019 |
| 45070 | 154.6 | 6.97M | 3,174 |
| 45060 | 125.4 | 5.65M | 3,299 |
| 45050 | 144.8 | 6.52M | 3,444 |
| 45040 | 168.7 | 7.6M | 3,613 |
| 45030 | 183.8 | 8.27M | 3,796 |
| 45020 | 143.5 | 6.46M | 3,940 |
| 45010 | 318.0 | 14.3M | 4,258 |
| 45000 | 196.3 | 8.83M | 4,454 |

Mercados que componen la vista: Binance Futures USDT, OKX Futures USDT, Bybit Futures USDT, Hyperliquid Futures USD, Binance Futures USDC, Bybit Futures USDC.

## B5 · Large Orders

`https://www.coinglass.com/large-orderbook-statistics/BTC` · captura 2026-12-15T21:41Z

**Configuración:** Symbol BTC · Timeframe 15m · Exchanges **5/14** · Size threshold **≥$1M**

- Último precio: 45.232,0 (−2,59% 24h)
- **Wall imbalance bid : ask = 50 : 50** · $1,40B · $1,40B
- Nearest ask wall: 45.249,7 · +0,04% · $1,45M
- Nearest bid wall: 45.165,5 · −0,15% · $1,2M
- **Largest wall: $44,6M** — ask walls 744.000 · **2h 12m** de antigüedad
- **Open walls: 839 órdenes** · 1h placed 466 · **Cancelled 0**
- Wall structure (últimos 12): **"Balanced · net selling"** — "No imbalance yet — wait for walls to build on one side"
- Imbalance window ±2%

No se transcribe la lista de muros (la página renderiza ~35 de 839 filas y los muros viven segundos).

### Por exchange · muros abiertos

| Venue | Net walls (mostrado) | Bid walls | Ask walls | Identidad bids − asks | Resultado |
|---|---|---|---|---|---|
| Binance Perp | +$155M | $396M | $241M | +155 | ✓ cierra |
| Binance Spot | −$28,4M | $312M | $34M → **$340M** | −28 | ✓ cierra tras corregir asks ×10 (desvío 1,4%) |
| OKX Perp | +$29,1M | $69,1M | $40,1M | +29,0 | ✓ cierra |
| OKX Spot | +$5,5M | $7,89M | $2,4M | +5,49 | ✓ cierra |
| Bybit Perp | +$62,3M | $16M → **$160M** | $97,4M | +62,6 | ✓ cierra tras corregir bids ×10 (desvío 0,5%) |
| Bybit Spot | +$13,5M | $17M | $3,52M | +13,48 | ✓ cierra |
| Coinbase Spot | −$367M | $157M | $524M | −367 | ✓ cierra |
| Hyperliquid Perp | +$13M → **+$130M** | $282M | $152M | +130 | ✓ cierra tras corregir el neto ×10 (exacto) |

En los tres casos corregidos, **exactamente una** de las correcciones (×10 o ×100 sobre cada uno de los tres montos enteros) hizo cerrar la identidad, que es la condición del método. Los ocho venues quedan con valor; ninguno va `null`.

Pie del panel del sitio: "≥ $1M · 10 venues · Remaining wall size Bid $1,40B · Ask $1,40B" — discrepa con el "5/14" de la configuración y con los 8 venues listados (ver anomalías).
