---
schema: 3
doc: orderflow
fecha: 2026-12-13
captura_utc_inicio: 2026-12-13T22:15:40Z
captura_utc_fin: 2026-12-13T22:18:44Z
btc_precio: 47672.1
viewport: 1600x1200
cvd_15m_ventana: 2026-12-12T01:00/2026-12-13T22:15
cvd_15m_futuros: -243000000
cvd_15m_spot: -136900000
cvd_15m_taker_buy_pct: 49.5
cvd_15m_lectura: "Both selling"
cvd_15m_coinbase_spot_delta: 30270000
cvd_1h_ventana: 2026-12-06T09:00/2026-12-13T22:00
cvd_1h_futuros: 2680000000
cvd_1h_spot: -562800000
cvd_1h_taker_buy_pct: 50.4
cvd_1h_lectura: "Perp-driven"
cvd_1h_coinbase_spot_delta: -47760000
cvd_4h_ventana: 2026-11-13T16:00/2026-12-13T20:00
cvd_4h_futuros: -13160000000
cvd_4h_spot: -1860000000
cvd_4h_taker_buy_pct: 49.5
cvd_4h_lectura: "Both selling"
cvd_4h_coinbase_spot_delta: -1300000000
cvd_mercados_seleccionados: "8 markets"
footprint_15m_delta_barra: -53.7
footprint_15m_poc: 47650
footprint_4h_delta_in_view: -1500
footprint_4h_ventana: 2026-12-12T16:00/2026-12-13T20:00
footprint_senal: "Divergence · Bearish · Rally without taker buying · 1h ago"
libro_futagg_bid_depth_1pct: 415200000
libro_futagg_ask_depth_1pct: 383400000
libro_futagg_imbalance_1pct: 4.0
libro_futagg_imbalance_5min_antes: 7.4
libro_futagg_muro_bid_precio: 47000
libro_futagg_muro_bid_usd: 34520000
libro_futagg_muro_ask_precio: 48000
libro_futagg_muro_ask_usd: 15340000
libro_futagg_mercados: "5/5"
libro_spotagg_bid_depth_1pct: 68320000
libro_spotagg_ask_depth_1pct: 56520000
libro_spotagg_imbalance_1pct: 9.5
libro_spotagg_imbalance_5min_antes: 6.2
libro_spotagg_muro_bid_precio: 47220
libro_spotagg_muro_bid_usd: 4370000
libro_spotagg_muro_ask_precio: 48440
libro_spotagg_muro_ask_usd: 4860000
libro_spotagg_mercados: "7/7"
libro_coinbase_bid_depth_1pct: 8960000
libro_coinbase_ask_depth_1pct: 5330000
libro_coinbase_imbalance_1pct: 25.4
libro_coinbase_imbalance_5min_antes: 40.3
libro_coinbase_muro_bid_precio: 47190
libro_coinbase_muro_bid_usd: 4290000
libro_coinbase_muro_ask_precio: null
libro_coinbase_muro_ask_usd: null
libro_binance_bid_depth_1pct: 100600000
libro_binance_ask_depth_1pct: 86780000
libro_binance_imbalance_1pct: 7.4
libro_binance_imbalance_5min_antes: 21.5
libro_binance_muro_bid_precio: 47000
libro_binance_muro_bid_usd: 25620000
libro_binance_muro_ask_precio: 48340
libro_binance_muro_ask_usd: 9590000
libro_agregado_mercados: "6/27"
libro_agregado_bids_05pct: 229330000
libro_agregado_asks_05pct: 182540000
libro_agregado_imbalance_05pct: 11.4
muro_bid_mayor_precio: null
muro_bid_mayor_usd: null
muro_ask_mayor_precio: 744000
muro_ask_mayor_usd: 44600000
muro_mayor_edad: "17d 4h"
muros_bid_ask_ratio: "50:50"
muros_abiertos: 864
muros_colocados_1h: 309
muros_cancelados_1h: 1
muros_exchanges_seleccionados: "5/14"
muros_neto_por_venue:
  binance_perp: 193000000
  binance_spot: -26100000
  okx_perp: 49400000
  okx_spot: 35300000
  bybit_perp: 32900000
  bybit_spot: 7160000
  coinbase_spot: -378000000
  hyperliquid_perp: 95600000
anomalias:
  - "B5 Binance Spot: la identidad neto = bids − asks no cerraba con los valores mostrados (294 − 32 = +262 vs neto −26.1). Corrección por defecto de ceros finales de CoinGlass: ask walls ×10, de $32M a $320M → 294 − 320 = −26, cierra con 0.4% de desvío. Una sola corrección cerró la identidad; se usan los tres valores corregidos."
  - "B5 Bybit Perp: la identidad no cerraba (16 − 127 = −111 vs neto +32.9). Corrección: bid walls ×10, de $16M a $160M → 160 − 127 = +33, cierra con 0.3% de desvío. Una sola corrección cerró la identidad; se usan los tres valores corregidos. Ambas correcciones quedan confirmadas por el total de la página: tras corregir, la suma de bids por venue da $1.495B contra $1.50B declarado y la de asks $1.485B contra $1.49B declarado."
  - "B5: el panel no publica el mayor muro bid por separado, solo un 'Largest wall' global que hoy está del lado ask. muro_bid_mayor_precio y muro_bid_mayor_usd van null; el muro bid más cercano publicado es 47,651.0 por $1.13M."
  - "B5: el 'Largest wall' del sitio es un ask de $44.6M en el precio 744,000 con 17d 4h de antigüedad, un nivel absurdamente alejado del precio de mercado. Se transcribe tal cual porque es lo que la página muestra, pero no es citable como muro operativo."
  - "B3c Coinbase Spot: 'Largest ask wall: None' con umbral $1.50M. No es anomalía de lectura; se registra null porque no hay muro sobre el umbral."
  - "B2: la ventana 'in view' de 15m midió ~45 h (12-12 01:00 a 12-13 22:15 UTC), más ancha que las ~37 h medidas el 22-nov con el ancho propio del pane. El ancho 1600 cambia la ventana, como estaba previsto."
# --- cambios de schema 2 -> 3 ---
# cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita;
# se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*,
# liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss;
# libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*;
# entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter
# están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Order Flow — 2026-12-13

- Hora local de captura: 19:15–19:18 (UTC-3)
- Ventana UTC: 2026-12-13T22:15:40Z / 2026-12-13T22:18:44Z
- Método: extracción por JavaScript sobre el DOM. Viewport 1600×1200. Footprint y CVD devueltos a 15m al terminar y verificados.
- Anomalías: 6 (ver frontmatter). Los dos netos corregidos de B5 quedan validados contra el total de la página y se usan; ningún otro dato anómalo se cita.

## Síntesis de order flow

- Los tres horizontes de CVD no dicen lo mismo, y esa es la lectura: 4H (30 días) futuros −13,16 B y spot −1,86 B — venta sostenida de mes; 1H (7,5 días) futuros +2,68 B y spot −562,8 M — "Perp-driven", perpetuos comprando contra spot vendiendo; 15m (45 h) de vuelta a "Both selling" con −243,0 M y −136,9 M.
- Traducido: el rebote de la semana lo hicieron los perpetuos, no el contado, y en las últimas 45 h hasta los perpetuos dejaron de comprar. Es exactamente el patrón que el footprint rotula: "Rally without taker buying".
- Coinbase Spot es el dato más limpio del bloque y cambia de signo según el horizonte: −1,30 B en 30 días, −47,76 M en 7 días, pero +30,27 M en las últimas 45 h. El vendedor estadounidense del mes aflojó en el último día y medio.
- Los cuatro libros están inclinados a la compra a la vez, cosa poco habitual: perpetuos agregados +4,0%, spot agregado +9,5%, Coinbase Spot +25,4%, Binance Perp +7,4% en ±1%. El libro agregado de B4 (±0,5%, 6 de 27 mercados) también: +11,4%.
- Pero el desbalance se está deshaciendo en tiempo real: Coinbase pasó de +40,3% a +25,4% y Binance Perp de +21,5% a +7,4% en cinco minutos. Los bids se retiran mientras miramos; es profundidad pasiva que no aguanta.
- El contraste clásico está presente: libro inclinado a la compra con footprint en delta negativo (barra en formación −53,7, delta en vista 15m −669). Agresión inmediata de venta contra profundidad pasiva de compra.
- Los muros grandes dibujan la misma estructura que el mapa de liquidaciones: el mayor muro bid de perpetuos agregados está en 47.000 (−1,43%), levantado hace 13 h, y en Binance Perp en el mismo 47.000, hace 14 h. Es un nivel defendido con tiempo, no un muro de spoofing.
- B5 confirma el sesgo: 864 muros abiertos, 309 colocados en la última hora y solo 1 cancelado — colocación genuina, no retirada. Ratio bid:ask 50:50 en tamaño remanente ($1,50 B contra $1,49 B).
- Por venue, la divergencia es nítida: Coinbase Spot neto −$378 M (asks $521 M contra bids $143 M) mientras Binance Perp está +$193 M y Hyperliquid +$95,6 M. El libro estadounidense vende, el de perpetuos compra.
- El libro de Coinbase no tiene ningún muro ask sobre $1,50 M, pero sí uno bid de $4,29 M a 47.190. Con la prima de Coinbase en −0,08%, la foto del venue estadounidense es de ausencia de oferta grande cercana más un soporte declarado un punto abajo.

## B1 · Footprint

- URL: `https://www.coinglass.com/footprint/BTC`
- Captura 15m: 2026-12-13T22:15:40Z · Captura 4H: 2026-12-13T22:15:56Z
- Instrumento: BTCUSDT · Perp · Binance

### Vista 15m (por defecto)

| Campo | Valor |
|---|---|
| Last price · Binance Perp | 47,670.5 (−0.91% 24h) |
| Current bar Delta | −53.7 (Buy 29.3 · Sell 83.0) |
| Current bar volume | 112 (2.9K trades · avg 0.039) |
| Current bar imbalances | 0 buy · 3 sell (large cells 0 · ratio 300%) |
| Delta in view | −669 |
| Ventana in view | 12-13 17:30 – 12-13 19:15 (hora del sitio, UTC-3) → 2026-12-13T20:30Z – 2026-12-13T22:15Z |
| Latest signal | Divergence · Bearish · "Rally without taker buying" · 1h ago |

**Barra en formación · 12-13 19:15 (hora del sitio, UTC-3) · 15m**

O 47,699.9 · H 47,700.0 · L 47,650.0 · C 47,670.5 (−0.06%) · Volume 112 · Delta −53.7 (−48%) · Taker buys 29.3 · Taker sells 83.0 · Max Delta ≈0 · Min Delta ≈−55.7 · Trades 2.9K · Avg size 0.039 · **POC 47,650** · Value area 47,650–47,680 · Imbalances 0·3 · Large-trade cells 0 · OI change 0 · Unfinished auction: Bottom.

> La barra de la cabecera está **en formación**: no es una barra cerrada.

Verificación horaria obligatoria: 19:15 (hora del sitio) + 3 h = 22:15 UTC, dentro de los 15 minutos previos a la captura de las 22:15:40Z ✔. La conversión UTC-3 → UTC queda validada para esta corrida.

**Perfil de la barra en formación (precio · sells · buys · delta)**

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 47,700 | 0 | 0.13 | +0.13 |
| 47,690 | 8.61 | 0.36 | −8.25 |
| 47,680 | 7.31 | 1.28 | −6.03 |
| 47,670 | 21.4 | 10.3 | −11.1 |
| 47,660 | 21.1 | 9.50 | −11.6 |
| 47,650 | 24.6 | 7.77 | −16.8 |

### Vista 4H (lectura del delta del día)

| Campo | Valor |
|---|---|
| Last price | 47,676.2 (+0.15% 24h) |
| Current bar Delta | −504 (Buy 3.1K · Sell 3.6K) |
| Current bar volume | 6.7K (165K trades · avg 0.041) |
| **Delta in view** | **−1.5K** |
| Ventana in view | 12-12 13:00 – 12-13 17:00 (hora del sitio, UTC-3) → 2026-12-12T16:00Z – 2026-12-13T20:00Z |
| Latest signal | Bull div · Bullish · "Lower low, higher Cumulative Delta" · 2d ago |

**Barra en formación · 12-13 17:00 (hora del sitio) · 4H**: O 47,953.1 · H 48,040.3 · L 47,650.0 · C 47,676.2 (−0.58%) · Volume 6.7K · Delta −504 (−8%) · Max Delta ≈+310 · Min Delta ≈−504 · POC 47,920 · Value area 47,800–48,000 · Imbalances 0·2 · OI change −122 · Unfinished auction: Bottom.

| Precio | Sells | Buys | Delta |
|---|---|---|---|
| 48,040 | 0 | 0.65 | +0.65 |
| 48,000 | 98.8 | 163 | +64.4 |
| 47,960 | 565 | 753 | +188 |
| 47,920 | 789 | 757 | −31.3 |
| 47,880 | 609 | 371 | −238 |
| 47,840 | 451 | 350 | −100 |
| 47,800 | 266 | 208 | −57.8 |
| 47,760 | 307 | 184 | −122 |
| 47,720 | 130 | 98.5 | −31.4 |
| 47,680 | 232 | 150 | −81.7 |

> Campo del panel "Selling absorbed by bid support: 54% up after 16h for the same setup over the last 3 days (sample 35)" (de B5): estadística del sitio, muestra chica, no citable.

Temporalidad restaurada a 15m y verificada en la cabecera al cierre de la sección.

## B2 · CVD

- URL: `https://www.coinglass.com/cvd/BTC`
- Capturas: 15m 2026-12-13T22:16:22Z · 1H 2026-12-13T22:16:38Z · 4H 2026-12-13T22:16:52Z
- Cada vista mide su **rango visible** (~150 barras), no una barra. La línea `In view` es parte del dato. La vista 1D no se lee.

### Vista 15m · in view 2026-12-12T01:00Z – 2026-12-13T22:15Z (≈45 h)

| Campo | Valor |
|---|---|
| Futures CVD · in view | −243.0M (Buy 16.32B · Sell 16.57B) |
| Spot CVD · in view | −136.9M (Buy 1.51B · Sell 1.65B) |
| Taker buy % · in view | 49.5% (Futures 49.6% · Spot 47.8%) |
| Spot vs futures | **Both selling** — "Spot and futures both net selling" |
| Latest divergence · Combined | Bear div · 1d ago · confirmado 12-12 07:15 (hora del sitio) @ 47,670.0 → 2026-12-12T10:15Z |
| Taker flow, last 60s | Net −5.29M (Buys 1.67M · Sells 6.96M) |

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 16.32B | 16.57B | −243.0M | 49.6% | 91.2% |
| Σ Spot total | Spot | 1.51B | 1.65B | −136.9M | 47.8% | 8.8% |
| Binance | Spot | 644.4M | 788.4M | −144.0M | 45.0% | 4.0% |
| Hyperliquid | Perp | 1.53B | 1.63B | −105.2M | 48.3% | 8.8% |
| OKX | Perp | 3.89B | 3.99B | −102.8M | 49.3% | 21.9% |
| Bybit | Perp | 2.39B | 2.44B | −50.75M | 49.5% | 13.4% |
| Coinbase | Spot | 262.6M | 232.3M | **+30.27M** | 53.1% | 1.4% |
| Bybit | Spot | 378.3M | 401.0M | −22.71M | 48.5% | 2.2% |
| Binance | Perp | 8.51B | 8.50B | +15.80M | 50.0% | 47.2% |
| OKX | Spot | 226.4M | 226.9M | −496K | 49.9% | 1.3% |

Verificación: suma de deltas por exchange −379,886 M contra futuros + spot −379,9 M → desvío 0,004% (tolerancia 1%) ✔

### Vista 1H · in view 2026-12-06T09:00Z – 2026-12-13T22:00Z (≈7,5 días)

| Campo | Valor |
|---|---|
| Futures CVD · in view | +2.68B (Buy 133.0B · Sell 130.3B) |
| Spot CVD · in view | −562.8M (Buy 13.51B · Sell 14.07B) |
| Taker buy % · in view | 50.4% (Futures 50.5% · Spot 49.0%) |
| Spot vs futures | **Perp-driven** — "Futures net buying · spot net selling" |
| Latest divergence · Combined | Bull div · 2d ago · confirmado 12-11 17:00 (hora del sitio) @ 46,498.1 → 2026-12-11T20:00Z |

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 133.0B | 130.3B | +2.68B | 50.5% | 90.5% |
| Σ Spot total | Spot | 13.51B | 14.07B | −562.8M | 49.0% | 9.5% |
| Binance | Perp | 69.61B | 67.46B | +2.15B | 50.8% | 47.1% |
| Binance | Spot | 5.31B | 6.00B | −687.6M | 47.0% | 3.9% |
| OKX | Perp | 31.27B | 30.76B | +506.8M | 50.4% | 21.3% |
| Bybit | Perp | 19.77B | 19.58B | +187.4M | 50.2% | 13.5% |
| Hyperliquid | Perp | 12.35B | 12.52B | −165.0M | 49.7% | 8.5% |
| OKX | Spot | 2.36B | 2.21B | +153.2M | 51.7% | 1.6% |
| Coinbase | Spot | 3.33B | 3.38B | **−47.76M** | 49.6% | 2.3% |
| Bybit | Spot | 2.51B | 2.49B | +19.33M | 50.2% | 1.7% |

Verificación: futuros +2,6792 B contra +2,68 B ✔ · spot −562,83 M contra −562,8 M ✔

### Vista 4H · in view 2026-11-13T16:00Z – 2026-12-13T20:00Z (≈30 días)

| Campo | Valor |
|---|---|
| Futures CVD · in view | −13.16B (Buy 655.4B · Sell 668.6B) |
| Spot CVD · in view | −1.86B (Buy 71.82B · Sell 73.68B) |
| Taker buy % · in view | 49.5% (Futures 49.5% · Spot 49.4%) |
| Spot vs futures | **Both selling** |
| Latest divergence · Combined | Bull div · 1d ago · confirmado 12-12 05:00 (hora del sitio) @ 47,646.7 → 2026-12-12T08:00Z |

| Exchange | Tipo | Taker buys | Taker sells | Delta | Buy % | Cuota vol |
|---|---|---|---|---|---|---|
| Σ Futures total | Perp | 655.4B | 668.6B | −13.16B | 49.5% | 90.1% |
| Σ Spot total | Spot | 71.82B | 73.68B | −1.86B | 49.4% | 9.9% |
| Binance | Perp | 330.1B | 337.1B | −7.03B | 49.5% | 45.4% |
| Hyperliquid | Perp | 69.39B | 71.84B | −2.45B | 49.1% | 9.6% |
| OKX | Perp | 151.7B | 154.0B | −2.32B | 49.6% | 20.8% |
| Bybit | Perp | 104.3B | 105.6B | −1.36B | 49.7% | 14.3% |
| Coinbase | Spot | 15.71B | 17.00B | **−1.30B** | 48.0% | 2.2% |
| Binance | Spot | 29.11B | 30.07B | −960.5M | 49.2% | 4.0% |
| Bybit | Spot | 15.15B | 14.88B | +271.1M | 50.5% | 2.0% |
| OKX | Spot | 11.85B | 11.72B | +120.9M | 50.3% | 1.6% |

Verificación: futuros −13,16 B ✔ · spot −1,8685 B contra −1,86 B → 0,46% ✔

Mercados seleccionados en el filtro: **8 markets** (es la cantidad elegida en el filtro del sitio, no un indicador de carga). Temporalidad restaurada a 15m y verificada.

## B3 · Orderbook Heatmap (4 vistas)

- URL base: `https://www.coinglass.com/LiquidityHeatmap/BTC`
- Capturas: futagg 22:17:19Z · spotagg 22:17:36Z · coinbase 22:17:53Z · binance 22:18:10Z

| Campo | B3a Futures aggregate | B3b Spot aggregate | B3c Coinbase Spot | B3d Binance Perp |
|---|---|---|---|---|
| Par · venue | BTC Perp · Futures aggregate | BTC Spot · Spot aggregate | BTC-USD Spot · Coinbase | BTCUSDT Perp · Binance |
| Mercados | 5/5 | 7/7 | — (venue único) | — (venue único) |
| Resolución | 1m | 1m | 1m | 1m |
| Last price | 47,688.0 | 47,708.9 | 47,673.2 | 47,683.4 |
| Bid · Ask | 47,680.0 · 47,690.0 | 47,700.0 · 47,710.0 | 47,670.0 · 47,690.0 | 47,680.0 · 47,690.0 |
| Bid depth 1% abajo | 415.2M (8.7K BTC) | 68.32M (1.4K BTC) | 8.96M (189 BTC) | 100.6M (2.1K BTC) |
| Ask depth 1% arriba | 383.4M (8.0K BTC) | 56.52M (1.2K BTC) | 5.33M (112 BTC) | 86.78M (1.8K BTC) |
| Imbalance ±1% | +4.0% bids heavier | +9.5% bids heavier | +25.4% bids heavier | +7.4% bids heavier |
| Imbalance 5 min antes | +7.4% | +6.2% | +40.3% | +21.5% |
| Mayor muro bid | 47,000 · $34.52M · −1.43% · up 13h | 47,220 · $4.37M · −1.01% · up 8s | 47,190 · $4.29M · −1.02% · up 54s | 47,000 · $25.62M · −1.43% · up 14h |
| Mayor muro ask | 48,000 · $15.34M · +0.67% · up 45m | 48,440 · $4.86M · +1.55% · up 4.4h | **None** (umbral $1.50M) | 48,340 · $9.59M · +1.38% · up 1m |
| Rango de color | 0 – $28.60M | 0 – $4.75M | 0 – $1.17M | 0 – $9.43M |

> El spot agregado cubre 7 venues: Binance, Coinbase, OKX, Bitget, Gate, Kraken, Bitfinex. Los cuatro libros miden cosas distintas: es normal que difieran entre sí.

### Escalera completa · B3a Futures aggregate (Grid 10 · Bid 47,680.0 · Ask 47,690.0 · Spread 10.0)

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 47,910 | 168 | 8.07M | 193.2M |
| 47,900 | 149 | 7.16M | 185.1M |
| 47,890 | 138 | 6.63M | 178.0M |
| 47,880 | 36.7 | 1.76M | 171.3M |
| 47,870 | 164 | 7.84M | 169.6M |
| 47,860 | 137 | 6.57M | 161.7M |
| 47,850 | 285 | 13.63M | 155.2M |
| 47,840 | 154 | 7.38M | 141.5M |
| 47,830 | 339 | 16.21M | 134.2M |
| 47,820 | 79.9 | 3.82M | 118.0M |
| 47,810 | 233 | 11.14M | 114.1M |
| 47,800 | 316 | 15.13M | 103.0M |
| 47,790 | 99.5 | 4.75M | 87.87M |
| 47,780 | 193 | 9.20M | 83.12M |
| 47,770 | 198 | 9.48M | 73.92M |
| 47,760 | 209 | 9.98M | 64.43M |
| 47,750 | 260 | 12.40M | 54.45M |
| 47,740 | 256 | 12.23M | 42.06M |
| 47,730 | 131 | 6.25M | 29.83M |
| 47,720 | 250 | 11.93M | 23.58M |
| 47,710 | 111 | 5.32M | 11.64M |
| 47,700 | 73.9 | 3.52M | 6.33M |
| 47,690 | 27.0 | 1.29M | 2.80M |
| 47,680 | 31.8 | 1.51M | 1.51M |
| **— 47,685.0 · Spread 10.0 —** | | | |
| 47,670 | 96.2 | 4.59M | 4.59M |
| 47,660 | 115 | 5.48M | 10.07M |
| 47,650 | 136 | 6.48M | 16.55M |
| 47,640 | 138 | 6.55M | 23.11M |
| 47,630 | 198 | 9.45M | 32.56M |
| 47,620 | 201 | 9.59M | 42.15M |
| 47,610 | 175 | 8.33M | 50.48M |
| 47,600 | 331 | 15.74M | 66.23M |
| 47,590 | 308 | 14.64M | 80.87M |
| 47,580 (Wall) | 319 | 15.20M | 96.07M |
| 47,570 | 356 | 16.94M | 113.0M |
| 47,560 | 188 | 8.94M | 122.0M |
| 47,550 | 153 | 7.28M | 129.2M |
| 47,540 | 211 | 10.03M | 139.3M |
| 47,530 | 66.4 | 3.16M | 142.4M |
| 47,520 | 187 | 8.88M | 151.3M |
| 47,510 | 143 | 6.80M | 158.1M |
| 47,500 | 556 | 26.40M | 184.5M |
| 47,490 | 130 | 6.20M | 190.7M |
| 47,480 | 192 | 9.11M | 199.8M |
| 47,470 | 104 | 4.95M | 204.8M |
| 47,460 | 183 | 8.68M | 213.4M |
| 47,450 | 191 | 9.07M | 222.5M |
| 47,440 | 147 | 6.96M | 229.5M |

### Escalera completa · B3c Coinbase Spot (Grid 10 · Bid 47,670.0 · Ask 47,690.0 · Spread 20.0)

| Precio | Size | Value | Cumulative |
|---|---|---|---|
| 47,910 | 11.9 | 570K | 5.21M |
| 47,900 | — | — | 4.64M |
| 47,890 | — | — | 4.64M |
| 47,880 | — | — | 4.64M |
| 47,870 | 2.89 | 138K | 4.64M |
| 47,860 | 4.08 | 195K | 4.51M |
| 47,850 | 1.95 | 93.5K | 4.31M |
| 47,840 | 2.37 | 113K | 4.22M |
| 47,830 | 12.0 | 574K | 4.10M |
| 47,820 | 2.09 | 99.9K | 3.53M |
| 47,810 | 12.6 | 603K | 3.43M |
| 47,800 | 3.37 | 161K | 2.83M |
| 47,790 | 2.92 | 140K | 2.67M |
| 47,780 | 7.49 | 358K | 2.53M |
| 47,770 | 3.04 | 145K | 2.17M |
| 47,760 | 4.12 | 197K | 2.02M |
| 47,750 | 5.12 | 245K | 1.83M |
| 47,740 | 4.48 | 214K | 1.58M |
| 47,730 | 5.93 | 283K | 1.37M |
| 47,720 | 4.80 | 229K | 1.09M |
| 47,710 | 8.00 | 382K | 856K |
| 47,700 | 5.77 | 275K | 474K |
| 47,690 | 4.17 | 199K | 199K |
| 47,680 | 0 | — | — |
| **— 47,680.0 · Spread 20.0 —** | | | |
| 47,670 | 3.89 | 186K | 186K |
| 47,660 | 8.90 | 424K | 610K |
| 47,650 | 4.78 | 228K | 838K |
| 47,640 | 3.64 | 174K | 1.01M |
| 47,630 | 5.54 | 264K | 1.27M |
| 47,620 | 6.28 | 299K | 1.57M |
| 47,610 | 9.72 | 463K | 2.04M |
| 47,600 | 5.52 | 263K | 2.30M |
| 47,590 | 2.74 | 130K | 2.43M |
| 47,580 | 3.84 | 183K | 2.61M |
| 47,570 | 4.21 | 200K | 2.81M |
| 47,560 | 7.63 | 363K | 3.18M |
| 47,550 | 3.29 | 156K | 3.33M |
| 47,540 | 12.0 | 573K | 3.91M |
| 47,530 | 2.23 | 106K | 4.01M |
| 47,520 | 13.5 | 643K | 4.65M |
| 47,510 | 2.45 | 116K | 4.77M |
| 47,500 | 16.5 | 783K | 5.55M |
| 47,490 | 9.80 | 465K | 6.02M |
| 47,480 | 2.34 | 111K | 6.13M |
| 47,470 | 1.01 | 47.8K | 6.18M |
| 47,460 | — | — | 6.18M |
| 47,450 | — | — | 6.18M |
| 47,440 | — | — | 6.18M |

La página se dejó en la vista por defecto (Binance Perp) al terminar.

## B4 · Orderbook agregado

- URL: `https://www.coinglass.com/orderbook/BTC`
- Captura: 2026-12-13T22:18:27Z
- Configuración: BTC 47,672.1 (−0.73%) · **6/27 markets** · Step $10 · Merged · Live 295ms · Merged order book 39 niveles · mid ±0.40%
- Mercados de la matriz: Binance Futures USDT, OKX Futures USDT, Bybit Futures USDT, Hyperliquid Futures USD, Binance Futures USDC, Bybit Futures USDC
- Hora mostrada por el sitio: 19:18:26 (hora del sitio, UTC-3) → 2026-12-13T22:18:26Z

| Campo | Valor |
|---|---|
| Within 0.5% of the mid · Bids | $229.33M |
| Within 0.5% of the mid · Asks | $182.54M |
| Imbalance ±0.5% | +11.4% |
| Narrowest book | ±0.000% |
| ▲ Within +0.5% | 3,829.06 BTC · $182.54M |
| ▼ Within −0.5% | 4,810.60 BTC · $229.33M |

Verificación: (229.33 − 182.54) / (229.33 + 182.54) = +11,36% contra +11,4% declarado ✔

### Ladder fusionado completo (Step $10 · Bid 56%)

| Precio | Size | Value | Total |
|---|---|---|---|
| 47,860 | 195.8 | 9.37M | 3,174 |
| 47,850 | 119.2 | 5.71M | 2,978 |
| 47,840 | 165.5 | 7.92M | 2,859 |
| 47,830 | 159.2 | 7.62M | 2,694 |
| 47,820 | 59.0 | 2.82M | 2,534 |
| 47,810 | 135.9 | 6.5M | 2,475 |
| 47,800 | 308.4 | 14.7M | 2,339 |
| 47,790 | 116.1 | 5.55M | 2,031 |
| 47,780 | 155.3 | 7.42M | 1,915 |
| 47,770 | 348.4 | 16.6M | 1,760 |
| 47,760 | 108.8 | 5.2M | 1,411 |
| 47,750 | 243.1 | 11.6M | 1,303 |
| 47,740 | 246.9 | 11.8M | 1,059 |
| 47,730 | 217.0 | 10.4M | 813 |
| 47,720 | 136.9 | 6.53M | 595 |
| 47,710 | 155.6 | 7.42M | 459 |
| 47,700 | 132.1 | 6.3M | 303 |
| 47,690 | 109.5 | 5.22M | 171 |
| 47,680 | 55.3 | 2.64M | 61 |
| **— 47,672.4 · Bid 9.2 / Ask 6.1 —** | | | |
| 47,660 | 58.7 | 2.8M | 64 |
| 47,650 | 109.4 | 5.21M | 173 |
| 47,640 | 142.2 | 6.78M | 315 |
| 47,630 | 119.8 | 5.7M | 435 |
| 47,620 | 174.0 | 8.29M | 609 |
| 47,610 | 209.7 | 9.98M | 819 |
| 47,600 | 263.0 | 12.5M | 1,082 |
| 47,590 | 219.7 | 10.5M | 1,301 |
| 47,580 | 177.8 | 8.46M | 1,479 |
| 47,570 | 344.4 | 16.4M | 1,824 |
| 47,560 | 165.0 | 7.85M | 1,989 |
| 47,550 | 347.1 | 16.5M | 2,336 |
| 47,540 | 151.2 | 7.19M | 2,487 |
| 47,530 | 116.6 | 5.54M | 2,604 |
| 47,520 | 111.6 | 5.3M | 2,715 |
| 47,510 | 156.8 | 7.45M | 2,872 |
| 47,500 | 325.6 | 15.5M | 3,197 |
| 47,490 | 190.9 | 9.07M | 3,388 |
| 47,480 | 145.3 | 6.9M | 3,534 |
| 47,470 | 86.7 | 4.12M | 3,620 |

## B5 · Large Orders

- URL: `https://www.coinglass.com/large-orderbook-statistics/BTC`
- Captura: 2026-12-13T22:18:43Z
- Configuración: Symbol BTC · Timeframe 15m · Exchanges **5/14** · Size threshold ≥$1M · (el pie del panel declara "≥ $1M · 10 venues")

| Campo | Valor |
|---|---|
| Last price | 47,663.6 (24h −0.92%) |
| Wall imbalance bid:ask | **50 : 50** ($1.50B · $1.49B) |
| Nearest ask wall | 47,677.0 · +0.03% · $1.1M |
| Nearest bid wall | 47,651.0 · −0.03% · $1.13M |
| Largest wall | $44.6M · ask · precio 744,000 · 17d 4h |
| Open walls | 864 orders · 1h placed 309 · cancelled 1 |
| Wall structure · last 12 | "Bid support · net selling" |

> No se transcribe la lista de muros: la página solo renderiza ~35 de ~1.000 filas y los muros viven segundos. Se transcriben el resumen y la tabla por venue.
> El campo "Selling absorbed by bid support: 54% up after 16h for the same setup over the last 3 days (sample 35)" es estadística del sitio, muestra chica, **no citable**.

### Por exchange (con verificación de la identidad neto = bids − asks)

| Venue | Net walls (sitio) | Bid walls (sitio) | Ask walls (sitio) | bids − asks | ¿Cierra? | Valor usado |
|---|---|---|---|---|---|---|
| Binance Perp | +$193M | $459M | $266M | +$193M | ✔ | +193,000,000 |
| Binance Spot | −$26.1M | $294M | $32M → **$320M** | +$262M → **−$26M** | ✔ tras corregir asks ×10 (0.4%) | −26,100,000 |
| OKX Perp | +$49.4M | $101M | $51.4M | +$49.6M | ✔ (0.4%) | +49,400,000 |
| OKX Spot | +$35.3M | $36.5M | $1.18M | +$35.32M | ✔ | +35,300,000 |
| Bybit Perp | +$32.9M | $16M → **$160M** | $127M | −$111M → **+$33M** | ✔ tras corregir bids ×10 (0.3%) | +32,900,000 |
| Bybit Spot | +$7.16M | $10.7M | $3.53M | +$7.17M | ✔ | +7,160,000 |
| Coinbase Spot | −$378M | $143M | $521M | −$378M | ✔ | −378,000,000 |
| Hyperliquid Perp | +$95.6M | $291M | $195M | +$96M | ✔ (0.4%) | +95,600,000 |

Validación independiente de las dos correcciones: con los valores corregidos, la suma de bid walls da $1.495B contra los $1.50B que declara el pie del panel, y la de ask walls $1.485B contra $1.49B. Sin corregir, las sumas darían $1.351B y $1.197B, que no cierran contra el total declarado. Las correcciones ×10 quedan confirmadas por dos vías independientes.
