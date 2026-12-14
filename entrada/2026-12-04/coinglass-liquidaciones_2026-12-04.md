---
schema: 3
doc: "liquidaciones"
fecha: "2026-12-04"
captura_utc_inicio: "2026-12-04T22:01:59Z"
captura_utc_fin: "2026-12-04T22:09:25Z"
btc_precio: 48013.5
viewport: "1600x1200"
liq_1h_total: 37420000
liq_4h_total: 525180000
liq_4h_long: 448520000
liq_4h_short: 76660000
liq_12h_total: 901750000
liq_24h_total: 1260000000
liq_24h_long: 1010000000
liq_24h_short: 249860000
liq_24h_long_pct: 80.2
liq_1h_share_24h: 2.96984126984127
liq_btc_24h: 755880000
liq_eth_24h: 160740000
liq_acciones_tokenizadas_24h: null
liq_metales_24h: null
liq_traders_24h: 229346
liq_orden_mayor_usd: 11220000
liq_orden_mayor_venue: "Binance"
liq_orden_mayor_lado: "Short"
liq_orden_mayor_precio: 4.6819
liq_exchange_mayor_cuota: 43.3
liq_top50_piso: 1120000000
liq_24h_entra_top50: true
liqmap_modelo: "Model 1 · Binance BTCUSDT · 24 hour"
liqmap_total_abierto: 815600000
liqmap_longs_abajo: 68700000
liqmap_longs_pct: 8
liqmap_shorts_arriba: 746900000
liqmap_shorts_pct: 92
liqmap_nivel_mayor_usd: 78300000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: 229500000
liqmap_liquidado_24h_longs: 194900000
liqmap_liquidado_24h_shorts: 34600000
liqmap_primer_arriba_dist_pct: 4.11
liqmap_primer_abajo_dist_pct: 1.9
liqmap_ratio_cercania: 0.462287104622871
liqlevels_vista: "Binance BTCUSDT · 3D · 1m"
liqlevels_iman_short_rango: "48933.1–49539.1"
liqlevels_iman_short_dist_pct: 1.8
liqlevels_iman_short_fuerza: 299
liqlevels_iman_long_rango: "47418.2–47620.2"
liqlevels_iman_long_dist_pct: -1.74
liqlevels_iman_long_fuerza: 60
liqlevels_campo_cercano_longs_pct: 42
liqlevels_campo_cercano_short_cambio_24h_pts: 32
liqlevels_fuerza_shorts_total: 1876
liqlevels_fuerza_longs_total: 287
liqlevels_fuerza_shorts_total_tier: 6126
liqlevels_fuerza_longs_total_tier: 287
liqlevels_clld: 304
liqlevels_clld_ultimo_giro: "2026-12-04T06:50Z"
anomalias:
  - "C1: 24h total $1.26B y long $1.01B son cifras redondeadas por el sitio: 1.01B + 249.86M = 1.25986B, diferencia 0.14M; no usar como igualdad exacta."
  - "C1: 1h/24h se calculó sobre los importes mostrados 37.42M/1.26B; precisión limitada por el redondeo del total."
  - "C2: solo se mostraron dos niveles debajo del precio, aunque la consigna esperaba cuatro."
  - "C2: el precio del mayor nivel individual no apareció en el panel."
  - "C3: la fila 50 de $1.12B y el total actual $1.26B son redondeados; entra al top 50 según los importes visibles."
  - "C4: los totales por distancia cubren ±10% y los de leverage tier todos los niveles; no son directamente comparables."
  - "C1: el desglose por acciones tokenizadas y metales no fue sumado de la tabla por activo; queda null."
# Schema 2 → 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Liquidaciones · 2026-12-04

Ventana 22:06:42–22:07:01 UTC; hora local UTC-3. DOM 1600×1200. Anomalías en frontmatter.

## Síntesis de liquidaciones

El panel muestra $1.26B liquidados en 24 h, con 80.2% long. En 1 h fueron $37.42M; su cuota de 24 h calculada con los valores publicados es 2.9698412698412698%. En el mapa Binance BTCUSDT Model 1 los niveles abiertos arriba predominan (92%) y la primera banda inferior está a 1.90% frente a 4.11% superior. Las cifras de C1 y C2 tienen ámbitos distintos. El CLLD gira con el precio; no anticipa movimientos.

## C1 · Liquidaciones

https://www.coinglass.com/liquidations · 22:06:42 UTC. 1 h: $37.42M (long $32.01M, short $5.41M); 4 h $525.18M (long $448.52M, short $76.66M); 12 h $901.75M (long $727.19M, short $174.56M); 24 h $1.26B (long $1.01B, short $249.86M). BTC $755.88M y 84.0% long; ETH $160.74M y 79.9% long. 229,346 traders; orden mayor $11.22M en Binance BTWUSDT, short a 4.6819. Mayor cuota exchange Binance 43.3% en 24 h; el selector de la tabla por exchange estaba en 4 h al momento de lectura.

## C2 · Liquidation Heatmap por precio

https://www.coinglass.com/LiquidationHeatMap/BTC · 22:06:48 UTC. Model 1, BTCUSDT Binance, 24 hour; actualización 19:06 hora del sitio (22:06 UTC). Niveles superiores visibles desde precio cercano: 50,300 $43.0M (+4.11%), 50,794 $41.0M (+5.13%), 51,165 $33.3M (+5.90%), 51,659 $18.4M (+6.92%), 52,153 $27.6M (+7.95%), 53,018 $23.5M (+9.74%), 53,759 $59.9M (+11.27%), 54,315 $30.0M (+12.42%). Inferiores: 47,397 $15.4M (−1.90%), 46,409 $7.7M (−3.94%). Abiertos $815.6M: longs debajo $68.7M (8%), shorts arriba $746.9M (92%). Liquidados 24 h $229.5M, long $194.9M, short $34.6M. Mayor nivel $78.3M; paso 61.76, columna 5m. Ratio cercanía = 1.90 / 4.11 = 0.462287104622871; el lado inferior queda más cerca.

## C3 · Top Liquidation Events

https://www.coinglass.com/pro/futures/liquidation-events · 22:08:44 UTC. Top histórico: 1) 2025-10-10 $19.16B (long $16.70B, short $2.46B); 2) 2021-04-17 $9.94B (long $9.03B, short $911.75M); 3) 2021-05-18 $9.01B (long $7.87B, short $1.15B). Fila 50: 2021-02-09 $1.12B (long $908.31M, short $208.38M). El total actual 24 h mostrado en C1 supera ese umbral visual.

## C4 · Liquidation Levels

https://www.coinglass.com/liquidation-levels/BTC · 22:07:01 UTC. Binance BTCUSDT, 3D · 1m. Zona imán short cercana 48,933.1–49,539.1 (+1.80%, fuerza 299); zona long 47,418.2–47,620.2 (−1.74%, fuerza 60). CLLD +304, último giro bearish 12-04 03:50 hora del sitio = 06:50 UTC. El sitio advierte que los giros acertaron las horas siguientes aproximadamente la mitad de las veces: no son señal.

Dentro de ±2%: shorts 49,210.9 (42.4), 49,109.9 (29.0), 49,059.4 (26.9), 49,008.9 (24.9), 48,958.4 (24.2); longs 47,746.5 (40.2), 47,544.5 (21.0), 47,494.0 (19.1), 47,443.5 (10.3), 47,393.0 (13.1). Fuerza por distancia, shorts/longs: 0–1% 35/0, 1–2% 193/113, 2–3% 173/174, 3–5% 371/0, 5–10% 1,103/0; totales 1,876/287. Por tier: high 2,436/90, mid 3,318/197, low 372/0; totales 6,126/287. Top zonas short: 48,933.1–49,539.1 fuerza 299, 52,770.8–53,225.3 fuerza 288, 51,962.9–52,417.4 fuerza 254. Top long: 47,216.3–47,418.2 fuerza 105, 46,963.8–47,216.3 fuerza 82, 47,418.2–47,620.2 fuerza 60. Campo ±3%: longs 42% (287), shorts 58% (401); cuota short +32 puntos frente a 24 h.
