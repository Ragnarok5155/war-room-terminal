---
schema: 3
doc: liquidaciones
fecha: 2026-12-13
captura_utc_inicio: 2026-12-13T22:19:15Z
captura_utc_fin: 2026-12-13T22:20:36Z
btc_precio: 47670
viewport: 1600x1200
liq_1h_total: 3040000
liq_4h_total: 6710000
liq_4h_long: 3990000
liq_4h_short: 2720000
liq_12h_total: 47170000
liq_24h_total: 155650000
liq_24h_long: 61690000
liq_24h_short: 93960000
liq_24h_long_pct: 39.6
liq_1h_share_24h: 1.95
liq_btc_24h: 83400000
liq_eth_24h: 28160000
liq_acciones_tokenizadas_24h: 3660910
liq_metales_24h: 183500
liq_traders_24h: 54237
liq_orden_mayor_usd: 7760000
liq_orden_mayor_venue: "Hyperliquid · BTC-USD"
liq_orden_mayor_lado: short
liq_orden_mayor_precio: 48554.00
liq_exchange_mayor_cuota: "Binance 40.9%"
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1 · BTCUSDT · Binance · 24 hour"
liqmap_total_abierto: 429100000
liqmap_longs_abajo: 176600000
liqmap_longs_pct: 41
liqmap_shorts_arriba: 252500000
liqmap_shorts_pct: 59
liqmap_nivel_mayor_usd: 22800000
liqmap_nivel_mayor_precio: 48383
liqmap_liquidado_24h: 26300000
liqmap_liquidado_24h_longs: 10900000
liqmap_liquidado_24h_shorts: 15400000
liqmap_primer_arriba_dist_pct: 1.51
liqmap_primer_abajo_dist_pct: -0.53
liqmap_ratio_cercania: 0.351
liqlevels_vista: "3D · 1m · Binance BTCUSDT"
liqlevels_iman_short_rango: "48328.9-48550.8"
liqlevels_iman_short_dist_pct: 1.59
liqlevels_iman_short_fuerza: 175
liqlevels_iman_long_rango: "47274.9-47441.3"
liqlevels_iman_long_dist_pct: -0.63
liqlevels_iman_long_fuerza: 197
liqlevels_campo_cercano_longs_pct: 64
liqlevels_campo_cercano_short_cambio_24h_pts: -15
liqlevels_fuerza_shorts_total: 1225
liqlevels_fuerza_longs_total: 2513
liqlevels_fuerza_shorts_total_tier: 1225
liqlevels_fuerza_longs_total_tier: 2513
liqlevels_clld: -124
liqlevels_clld_ultimo_giro: 2026-12-13T12:50
anomalias:
  - "C1: el bloque 'Top 10 Liquidation Events' de la página de liquidaciones viene vacío ('No matching data'), como en corridas anteriores. El dato equivalente se toma de C3."
  - "C1: la tabla 'Exchange Liquidations' se sirve por defecto en la ventana 4h, no 24h. Se transcribe la ventana 4h tal como vino; la cuota del exchange mayor (Binance 40.9%) se toma del panel '24h liquidation breakdown', que sí es de 24 h."
  - "C1: SNDK, SKHYNIX y XAG no están en la página 1 de la tabla por activo; sus valores 24h se tomaron de la página 2 de la misma tabla (misma captura, 22:19Z)."
  - "C1: liq_acciones_tokenizadas_24h incluye la línea 'XYZ:SOXL $1.98M' que solo publica el heatmap por activo, además de SOXL $1.04M de la tabla. Son dos entradas distintas del sitio; si en realidad fueran el mismo instrumento, el total estaría sobrecontado en ~1.98M."
# --- cambios de schema 2 -> 3 ---
# cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita;
# se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*,
# liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss;
# libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*;
# entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter
# están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Liquidaciones — 2026-12-13

- Hora local de captura: 19:19–19:20 (UTC-3)
- Ventana UTC: 2026-12-13T22:19:15Z / 2026-12-13T22:20:36Z
- Método: extracción por JavaScript sobre el DOM. Viewport 1600×1200. Sesión de CoinGlass iniciada: "Liquidated in 24h" se leyó correctamente en C2.
- Anomalías: 4 (ver frontmatter).

## Síntesis de liquidaciones

- La purga se está apagando: `liq_1h_share_24h` = 1,95 contra el 4,17 de un reparto uniforme. La última hora aportó $3,04 M de los $155,65 M de 24 h, menos de la mitad de lo que le tocaría.
- Pero el signo se dio vuelta dentro del día: en 24 h dominan los shorts ($93,96 M contra $61,69 M de longs, 60,4%/39,6%), mientras que en la última hora dominan los longs ($2,75 M contra $293,52 K, el 90% del total). El apretón de shorts ya pasó; lo que se está liquidando ahora son largos.
- BTC concentra $83,40 M de los $155,65 M (54%) y con short 65,4%, el mismo sesgo del día. ETH suma $28,16 M con short 65,1%.
- La mayor orden observada fue un short de $7,76 M en Hyperliquid BTC-USD a $48.554 — es decir, por encima del precio actual, consistente con el apretón de shorts que ya ocurrió.
- El mapa por precio (C2) tiene 429,1 M de niveles abiertos con 59% arriba (shorts) y 41% abajo (longs), pero la geometría contradice al saldo: el primer nivel abajo está a −0,53% y el primero arriba a +1,51%. `liqmap_ratio_cercania` = 0,351: el riesgo del largo está tres veces más cerca que su premio.
- C4 refuerza esa asimetría con otra medida: en el campo cercano ±3%, los longs pesan 64% (1.630) contra 36% de los shorts (901), y la cuota de shorts cayó 15 puntos en 24 h. Un movimiento a la baja se amplificaría por liquidación de largos.
- La zona imán de largos más cercana (47.274,9–47.441,3, a −0,63%, fuerza 197) coincide casi exactamente con el primer nivel de C2 (47.410, −0,53%, $22,8 M). Dos modelos distintos señalan la misma banda.
- Las 24 h de hoy ($155,65 M) están a dos órdenes de magnitud del piso del top 50 histórico ($1,14 B): no es un evento de registro ni se acerca.

## C1 · Liquidaciones

- URL: `https://www.coinglass.com/liquidations`
- Captura: 2026-12-13T22:19:15Z

**Totales por ventana**

| Ventana | Total | Long | Short |
|---|---|---|---|
| 1h Rekt | $3.04M | $2.75M | $293.52K |
| 4h Rekt | $6.71M | $3.99M | $2.72M |
| 12h Rekt | $47.17M | $31.97M | $15.20M |
| 24h Rekt | $155.65M | $61.69M | $93.96M |

Verificaciones: 1h 2,75 + 0,29352 = 3,0435 ≈ 3,04 ✔ · 4h 3,99 + 2,72 = 6,71 ✔ · 12h 31,97 + 15,20 = 47,17 ✔ · 24h 61,69 + 93,96 = 155,65 ✔
`liq_24h_long_pct` = 61,69 / 155,65 = 39,63% contra el 39,6% declarado ✔
`liq_1h_share_24h` = 3,04 / 155,65 × 100 = **1,95** (reparto uniforme = 4,17 → por debajo: la purga se está apagando).
Verificación cruzada: barra superior de A1 $155,105,364 contra C1 $155,65M → divergencia 0,35%, muy por debajo del 5%.

**Heatmap por activo (24h)**

| Activo | Liquidaciones | Sesgo |
|---|---|---|
| BTC | $83.40M | Short 65.4% |
| ETH | $28.16M | Short 65.1% |
| Other | $7.21M | Long 69.3% |
| SOL | $4.02M | — |
| AT | $2.80M | — |
| ZEC | $2.43M | — |
| INIT | $2.06M | — |
| EDEN | $2.00M | — |
| XYZ:SOXL | $1.98M | — |
| XRP | $1.96M | — |
| POWER | $1.86M | — |

Verificación: BTC long% del heatmap = 28,85 / 83,39 = 34,6% → short 65,4% ✔ (coincide con el 65,4% declarado y con la suma de la tabla por activo).

**Frase del sitio**: "in the past 24 hours, 54.237 traders liquidated. Total liquidations were $155.65M. The largest observed liquidation order was on Hyperliquid - BTC-USD, valued at $7.76M."

**24h liquidation breakdown**: Long 39.6% · Short 60.4% · Largest exchange share **Binance 40.9%** · Largest observed order 24h $7.76M — Hyperliquid · BTC-USD · **Short** · $48,554.00

**Exchange Liquidations (ventana servida por defecto: 4h)**

| Exchange | Liquidaciones | Long | Short | Cuota | Long/Short |
|---|---|---|---|---|---|
| All | $6.71M | $3.99M | $2.72M | 100.0% | 59.5% Long |
| Binance | $3.49M | $2.23M | $1.26M | 52.0% | 63.8% Long |
| OKX | $799.09K | $535.06K | $264.03K | 11.9% | 67.0% Long |
| Bybit | $766.72K | $352.83K | $413.88K | 11.4% | 54.0% Short |
| Gate | $636.83K | $451.80K | $185.04K | 9.5% | 70.9% Long |
| HTX | $340.05K | $170.02K | $170.02K | 5.1% | 50.0% Long |
| Bitget | $311.65K | $229.41K | $82.23K | 4.6% | 73.6% Long |
| Hyperliquid | $302.54K | $4.57K | $297.97K | 4.5% | 98.5% Short |
| Aster | $53.76K | $16.89K | $36.87K | 0.8% | 68.6% Short |
| Lighter | $7.38K | $336.51 | $7.05K | 0.1% | 95.4% Short |
| Bitfinex | $183.14 | $183.14 | $0 | 0.0% | 100.0% Long |

**Tabla por activo y ventana (página 1, top 20)**

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47670 | -0.73% | $1.08M | $125.51K | $1.17M | $1.31M | $16.49M | $7.28M | $28.85M | $54.54M |
| 2 | ETH | $1468.21 | +0.03% | $570.04K | $26.54K | $835.81K | $303.30K | $5.45M | $2.05M | $9.84M | $18.33M |
| 3 | SOL | $57.39 | -0.33% | $114.72K | $2.87 | $114.72K | $44.23K | $1.27M | $168.56K | $2.37M | $1.65M |
| 4 | HYPE | $61.477 | +2.95% | $10.05K | $491.06 | $10.15K | $10.29K | $53.61K | $31.88K | $165.44K | $493.94K |
| 5 | XAU | $3731.56 | -0.11% | $0 | $302.13 | $59.76 | $7.64K | $17.46K | $12.58K | $49.31K | $122.43K |
| 6 | ZEC | $721.17 | -0.60% | $111.31K | $822.87 | $113.32K | $21.04K | $715.87K | $186.46K | $1.48M | $952.25K |
| 7 | ANT | $120.7 | +0.73% | $530.58 | $24.17 | $530.58 | $24.17 | $2.64K | $5.44K | $4.95K | $76.97K |
| 8 | XRP | $0.7847 | +0.26% | $30.45K | $0 | $30.45K | $61.75K | $350.31K | $115.37K | $1.20M | $759.79K |
| 9 | NVDA | $127.94 | -0.05% | $163.85 | $1.40K | $1.16K | $1.40K | $47.37K | $1.52K | $62.59K | $74.26K |
| 10 | BNB | $449.09 | -0.69% | $1.80K | $0 | $11.67K | $225.94 | $155.07K | $16.72K | $204.20K | $178.56K |
| 11 | SOXL | $34.64 | +0.14% | $319.59 | $0.35 | $570.50 | $1.21K | $120.49K | $8.91K | $310.38K | $732.92K |
| 12 | NEAR | $2.493 | -0.24% | $15.31K | $0 | $15.31K | $1.61K | $62.37K | $5.72K | $537.48K | $203.72K |
| 13 | SPCX | $144.53 | -0.65% | $0 | $24.56 | $80.95 | $24.56 | $13.54K | $49.19 | $13.94K | $3.19K |
| 14 | DOGE | $0.04766 | -0.10% | $37.90K | $310.24 | $37.90K | $794.60 | $325.67K | $11.76K | $450.73K | $533.96K |
| 15 | GOOGL | $270.79 | -0.39% | $0 | $8.14 | $0 | $8.14 | $0 | $8.14 | $3.72K | $57.06 |
| 16 | XAUT | $3706.37 | -0.09% | $185.45 | $0 | $185.45 | $0 | $185.45 | $0 | $895.81 | $804.03 |
| 17 | MU | $769.46 | +0.12% | $146.28 | $0 | $146.28 | $0 | $11.52K | $46.34 | $12.34K | $160.96K |
| 18 | SP500 | $7095 | +0.08% | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| 19 | XYZ100 | $26402 | +0.02% | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| 20 | CL | $76.46 | -0.22% | $0 | $76.52 | $0 | $76.52 | $8.55K | $88.01 | $21.90K | $171.71 |

**Página 2 (filas relevantes para los agregados de acciones y metales)**

| # | Activo | Precio | 24h% | 24h Long | 24h Short |
|---|---|---|---|---|---|
| 21 | XAG | $43.87 | +0.07% | $9.22K | $2.54K |
| 22 | SNDK | $87.02 | +0.60% | $38.83K | $274.23K |
| 23 | BTW | $4.2704 | -2.59% | $279.28K | $894.88K |
| 24 | LTC | $39.82 | -0.05% | $76.54K | $239.98K |
| 25 | QQQ | $644.46 | -0.01% | $44.92 | $1.11K |
| 26 | SKHYNIX | $918.64 | +0.11% | $1.95K | $12.45K |
| 27 | SUI | $0.5778 | -0.48% | $90.26K | $29.34K |
| 28 | EWY | $143.72 | +0.46% | $3.77K | $0 |
| 29 | UNI | $3.971 | +4.25% | $89.41K | $146.32K |
| 30 | ADA | $0.1231 | -0.97% | $145.95K | $78.08K |
| 34 | AAPL | $340.52 | +0.00% | $459.91 | $0 |
| 36 | CRCL | $45.42 | -0.53% | $3.51K | $599.23 |
| 37 | SKHY | $129.32 | -0.06% | $5.19 | $49.43 |
| 39 | PAXG | $3703.72 | -0.13% | $0 | $2.98K |

**Fórmulas de los agregados**

- `liq_acciones_tokenizadas_24h` = NVDA (62.59K + 74.26K = 136,850) + SOXL (310.38K + 732.92K = 1,043,300) + SNDK (38.83K + 274.23K = 313,060) + SKHYNIX (1.95K + 12.45K = 14,400) + MU (12.34K + 160.96K = 173,300) + XYZ:SOXL (1,980,000, solo en el heatmap) = **3,660,910**. XYZ100 aportó $0.
- `liq_metales_24h` = XAU (49.31K + 122.43K = 171,740) + XAG (9.22K + 2.54K = 11,760) = **183,500**.

**Top 10 Liquidation Events** (bloque de C1): "No matching data" — vacío, como en corridas anteriores.

**Live Liquidations** (ventana de 30 m, puede estar por debajo del total del mercado): $1.94M · 218 órdenes · desde 18:49 a 19:19 (hora del sitio, UTC-3) → 21:49Z a 22:19Z. Las órdenes individuales visibles son todas longs de entre $2,7K y $5,5K (XPL, ZEC, BANK, 1000000MOG, COTI, FLUID, SLX, 1000PEPE, ETH), coherente con el giro del lado liquidado en la última hora.

## C2 · Liquidation Heatmap por precio

- URL: `https://www.coinglass.com/LiquidationHeatMap/BTC`
- Captura: 2026-12-13T22:19:59Z
- Cabecera: **Model 1 · Pair BTCUSDT · Binance · Range 24 hour** · Updated 19:19 (hora del sitio, UTC-3) → 2026-12-13T22:19Z · Intensity ≥0% – ≤100% ($22.8M)

**Niveles clave arriba (liquidaciones de shorts)**

| Precio | Tamaño | Distancia |
|---|---|---|
| 50,328 | 4.4M | +5.60% |
| 49,917 | 4.9M | +4.73% |
| 49,805 | 5.7M | +4.50% |
| 49,393 | 8.5M | +3.63% |
| 48,944 | 19.7M | +2.69% |
| 48,832 | 10.4M | +2.46% |
| 48,645 | 5.4M | +2.06% |
| **48,383** | **22.8M** | **+1.51%** ← primero arriba |

**Niveles clave abajo (liquidaciones de longs)**

| Precio | Tamaño | Distancia |
|---|---|---|
| **47,410** | **22.8M** | **-0.53%** ← primero abajo |
| 47,185 | 10.5M | -1.00% |
| 46,923 | 10.4M | -1.55% |
| 46,736 | 5.4M | -1.94% |
| 46,586 | 3.7M | -2.25% |
| 46,474 | 4.4M | -2.49% |
| 45,988 | 5.7M | -3.51% |
| 45,763 | 3.5M | -3.98% |

**Market overview**

| Campo | Valor |
|---|---|
| Open liquidation levels (total) | $429.1M |
| Longs (below price) | $176.6M · 41% |
| Shorts (above price) | $252.5M · 59% |
| **Liquidated in 24h** | **$26.3M** (longs $10.9M / shorts $15.4M) |
| Largest single level | $22.8M |
| Price step / column period | 37.42 / 5m |

Verificaciones: 176,6 + 252,5 = 429,1 ✔ · 176,6 / 429,1 = 41,2% ✔ · 10,9 + 15,4 = 26,3 ✔

**Derivado** — `liqmap_ratio_cercania` = distancia % del primer nivel en contra del largo (abajo, 0,53) / distancia % del primer nivel a favor (arriba, 1,51) = **0,351**. Menor a 1: el riesgo está más cerca que el premio.

## C3 · Top Liquidation Events

- URL: `https://www.coinglass.com/pro/futures/liquidation-events`
- Captura: 2026-12-13T22:20:17Z
- Es la tabla histórica de los mayores eventos y casi no cambia: se transcriben las 3 primeras filas y la fila 50.

| # | Fecha | Liquidaciones | Long | Short | Liq. Traders | Amplitud BTC % | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 50 | 2021-03-30 | **$1.14B** | $843.07M | $293.42M | 173.46K | 5.1 | — |

`liq_top50_piso` = $1.14B. El total de 24 h de hoy ($155.65M) está muy por debajo → `liq_24h_entra_top50: false`.

## C4 · Liquidation Levels

- URL: `https://www.coinglass.com/liquidation-levels/BTC`
- Captura: 2026-12-13T22:20:36Z
- Vista por defecto: **Binance BTCUSDT · 3D · 1m** · Last price 47,663.5 (−0.81% 24h)

**Zonas imán más cercanas**

| Lado | Rango | Distancia | Fuerza |
|---|---|---|---|
| Nearest short magnet zone | 48,328.9 – 48,550.8 | +1.59% | 175 |
| Nearest long magnet zone | 47,274.9 – 47,441.3 | -0.63% | 197 |

**CLLD · Cumulative Liquidation Levels Delta**: **−124** · ▲ Bullish turn 12-13 09:50 (hora del sitio, UTC-3) → **2026-12-13T12:50Z** · "More short levels · 1h change −2"

Giros recientes: ▲ Bullish 12-13 09:50 · ▼ Bearish 12-11 23:05 · ▲ Bullish 12-11 05:19 · ▼ Bearish 12-11 00:57 (horas del sitio, UTC-3; en UTC: 12-13 12:50, 12-12 02:05, 12-11 08:19, 12-11 03:57). Total en la vista: 2 giros alcistas, 2 bajistas.

> Frase del sitio, transcrita según el método: "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." **El giro del CLLD no es señal.**

**Niveles clave dentro de ±2%, ordenados por fuerza**

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 48,481.4 | +1.72% | High leverage | 21.2 |
| Short | 48,398.2 | +1.54% | High leverage | 22.4 |
| Short | 48,370.5 | +1.48% | High leverage | 44.3 |
| Short | 48,342.7 | +1.43% | High leverage | 22.3 |
| Short | 48,176.3 | +1.08% | High leverage | 34.0 |
| *Last price 47,663.5* | | | | |
| Long | 47,233.3 | -0.90% | High leverage | 59.5 |
| Long | 47,011.4 | -1.37% | Mid leverage | 69.4 |
| Long | 46,983.6 | -1.43% | Mid leverage | 92.7 |
| Long | 46,928.1 | -1.54% | Mid leverage | 60.0 |
| Long | 46,900.4 | -1.60% | Mid leverage | 82.1 |

**Strength by distance** (alcance: solo hasta ±10%) — Shorts 1,225 · Longs 2,513

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 0 | 405 |
| 1–2% | 266 | 833 |
| 2–3% | 644 | 395 |
| 3–5% | 284 | 695 |
| 5–10% | 31 | 185 |

**By leverage tier** (cuenta todos los niveles) — Shorts 1,225 · Longs 2,513 · Total 3,738

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 392 | 974 |
| Mid leverage | 685 | 1,379 |
| Low leverage | 148 | 160 |

Verificaciones internas: bandas de distancia suman 1.225 y 2.513 ✔ · tiers suman 1.225 y 2.513, total 3.738 ✔. Que los totales de ambos paneles coincidan hoy no contradice nada: cuando no coinciden tampoco es anomalía, porque tienen alcances distintos.

**Magnet zones · top 3 por lado dentro de ±10%**

| Lado | # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|---|
| Shorts get liquidated | 1 | 48,800.4 – 49,105.5 | +2.68% | 518 | 0.64% |
| Shorts get liquidated | 2 | 48,328.9 – 48,550.8 | +1.59% | 175 | 0.47% |
| Shorts get liquidated | 3 | 49,327.4 – 49,493.8 | +3.66% | 148 | 0.35% |
| Longs get liquidated | 1 | 46,831.1 – 47,274.9 | -1.30% | 835 | 0.93% |
| Longs get liquidated | 2 | 46,442.7 – 46,831.1 | -2.13% | 457 | 0.81% |
| Longs get liquidated | 3 | 47,274.9 – 47,441.3 | -0.63% | 197 | 0.35% |

**Near-field balance** (fuerza abierta dentro de ±3%): Longs 64% · 1,630 · Shorts 36% · 901. Texto del sitio: "Heavier on longs: a down-move would be amplified by long liquidations · short share -15 pts vs 24h ago".
