---
schema: 3
doc: liquidaciones
fecha: 2026-12-01
captura_utc_inicio: 2026-12-01T21:43
captura_utc_fin: 2026-12-01T21:45
btc_precio: 60288.5
viewport: 1600x1200
liq_1h_total: 8460000
liq_4h_total: 29500000
liq_4h_long: 15890000
liq_4h_short: 13610000
liq_12h_total: 160530000
liq_24h_total: 331960000
liq_24h_long: 91670000
liq_24h_short: 240290000
liq_24h_long_pct: 27.6
liq_1h_share_24h: 2.548
liq_btc_24h: 109960000
liq_eth_24h: 60610000
liq_acciones_tokenizadas_24h: 43776000
liq_metales_24h: 4510000
liq_traders_24h: 96783
liq_orden_mayor_usd: 6490000
liq_orden_mayor_venue: Hyperliquid
liq_orden_mayor_lado: Short
liq_orden_mayor_precio: 7410.00
liq_exchange_mayor_cuota: 35.2
liq_top50_piso: 1120000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1 · BTCUSDT · Binance · 24 hour"
liqmap_total_abierto: 983600000
liqmap_longs_abajo: 583900000
liqmap_longs_pct: 59
liqmap_shorts_arriba: 399700000
liqmap_shorts_pct: 41
liqmap_nivel_mayor_usd: 48700000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: null
liqmap_liquidado_24h_longs: null
liqmap_liquidado_24h_shorts: null
liqmap_primer_arriba_dist_pct: 1.12
liqmap_primer_abajo_dist_pct: -0.66
liqmap_ratio_cercania: 0.5893
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "61359.5-61912.2"
liqlevels_iman_short_dist_pct: 2.22
liqlevels_iman_short_fuerza: 931
liqlevels_iman_long_rango: "59493.8-60115.7"
liqlevels_iman_long_dist_pct: -0.80
liqlevels_iman_long_fuerza: 661
liqlevels_campo_cercano_longs_pct: 49
liqlevels_campo_cercano_short_cambio_24h_pts: -11
liqlevels_fuerza_shorts_total: 1765
liqlevels_fuerza_longs_total: 2925
liqlevels_fuerza_shorts_total_tier: 1765
liqlevels_fuerza_longs_total_tier: 2925
liqlevels_clld: -484
liqlevels_clld_ultimo_giro: 2026-12-01T12:20
anomalias:
---


"C2 'Liquidated in 24h' muestra 'Sign in' en lugar del dato: la sesion de CoinGlass esta cerrada. liqmap_liquidado_24h, liqmap_liquidado_24h_longs y liqmap_liquidado_24h_shorts van null. Confirmado con un segundo reintento tras 6 s. No se intento iniciar sesion."

"C2: el panel declara 'Largest single level 48.7M' pero no expone su precio (el nivel mas grande de las listas de ocho niveles es 47.9M en 58,531). liqmap_nivel_mayor_precio va null."

"C1: la tabla 'Exchange Liquidations' abre en la vista 4h (All $30.14M), no en 24h, mientras el panel 'Largest exchange share' es de 24h (Binance 35.2%). liq_exchange_mayor_cuota usa el valor de 24h. La diferencia entre el All de la tabla 4h ($30.14M) y el 4h Rekt del panel de ventanas ($29.50M) es del 2.2%: paneles distintos, por debajo del umbral del 5%."

"C1: liq_acciones_tokenizadas_24h = 43776000 suma NVDA 2.96M + SOXL 11.31M + SNDK 9.81M + SKHYNIX 5.64M + MU 1.136M + XYZ:SP500 9.42M + XYZ:SOXL 3.50M. XYZ:XYZ100, XYZ:ANT, XYZ:CBRS y XYZ:BE aparecen en el heatmap sin valor visible y quedan fuera de la suma."

"C1: liq_metales_24h = 4510000 es solo XAU. XAG aparece en el heatmap sin valor visible."

"C3: la tabla historica ahora lista 52 filas, no 50. liq_top50_piso usa la fila 50 segun metodo (2021-02-09, $1.12B)."

# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);

# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_, libro_agregado_,

# muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi, viewport;

# oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance_1pct

# y se agregan las vistas libro_futagg_, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h,

# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC

# (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass — Liquidaciones · 2026-12-01

Fecha: 2026-12-01 (America/New_York) · Hora local de inicio: 18:43 (UTC-3) · Ventana UTC: 2026-12-01T21:43 – 2026-12-01T21:45 Método: extracción por JavaScript sobre el DOM, viewport 1600×1200. Anomalías: 6 (ver frontmatter). La más relevante: la sesión de CoinGlass está cerrada y "Liquidated in 24h" de C2 no se pudo leer.

## Síntesis de liquidaciones

La purga de 24 h fue de shorts, no de longs: $331,96M totales con $240,29M de shorts (72,4%) contra $91,67M de longs (27,6%). El rebote de +2,4% de BTC se hizo apretando posiciones cortas.

Y está casi apagada. liq_1h_share_24h = 2,55 contra un reparto uniforme de 4,17: la última hora aportó menos de dos tercios de lo que le tocaría. Además la última hora dio la vuelta — $7,62M de longs contra $840,85K de shorts — cuando las ventanas de 12 h y 24 h son dominantes de shorts. El apretón de cortos se terminó y lo que queda liquidándose son longs.

En BTC específicamente: $109,96M en 24 h con 80,0% shorts ($87,94M short vs $22,02M long). En la última hora, al revés: $2,87M long vs $16,50K short.

El mapa de liquidaciones (C2) es asimétrico y favorable al corto: el primer nivel por encima está a +1,12% (60.978, $22,0M) y el primero por debajo a −0,66% (59.908, $47,5M). liqmap_ratio_cercania = 0,589: por debajo de 1, el riesgo del largo está más cerca que su premio. Y el nivel de abajo es más del doble de grande.

Del total de $983,6M de niveles abiertos, $583,9M (59%) son longs por debajo del precio contra $399,7M (41%) de shorts por arriba. El combustible stacked apunta hacia abajo.

C4 contradice parcialmente a C2 en el campo cercano. Dentro de ±3%, el balance es Longs 49% (1.259) vs Shorts 51% (1.336): equilibrado. Pero el "short share" cayó 11 puntos en 24 h, es decir que los shorts que sostenían la asimetría de ayer ya se liquidaron — consistente con los $240,29M de shorts liquidados de C1.

La zona imán más cercana sigue siendo del lado largo: longs a −0,80% (59.493,8–60.115,7, fuerza 661) contra shorts a +2,22% (61.359,5–61.912,2, fuerza 931). Más cerca abajo, más fuerte arriba. En fuerza total hasta ±10%, los longs mandan: 2.925 contra 1.765.

Advertencias de dato: "Liquidated in 24h" no se pudo leer (sesión cerrada), así que no hay contraste entre liquidado y stacked en C2. El CLLD está en −484 con giro bajista el 12-01 a las 12:20 UTC, pero el propio sitio dice que sus giros "aciertan más o menos la mitad de las veces": el giro del CLLD no es señal. La orden mayor de 24 h ($6,49M) fue en XYZ:SP500-USD, una acción tokenizada, no en cripto. Y las liquidaciones de hoy ($331,96M) están muy lejos del piso del top 50 histórico ($1,12B): nada de esto es un evento de registro.

## C1 · Liquidaciones

https://www.coinglass.com/liquidations · captura 2026-12-01T21:43 UTC

### Totales por ventana

| Ventana | Total | Long | Short | Verificación |
|---|---|---|---|---|
| 1h Rekt | $8,46M | $7,62M | $840,85K | 7,62 + 0,84085 = 8,46085 ✔ |
| 4h Rekt | $29,50M | $15,89M | $13,61M | 15,89 + 13,61 = 29,50 ✔ |
| 12h Rekt | $160,53M | $65,31M | $95,23M | 65,31 + 95,23 = 160,54 ✔ |
| 24h Rekt | $331,96M | $91,67M | $240,29M | 91,67 + 240,29 = 331,96 ✔ |

Derivado: liq_1h_share_24h = 8,46 / 331,96 × 100 = 2,548. Reparto uniforme = 4,17 → por debajo: la purga se está apagando.

24h liquidation breakdown: Long 27,6% · Short 72,4% (verificación: 91,67 / 331,96 = 27,61% ✔) Largest exchange share (24h): Binance 35,2% Largest observed order · 24h: $6,49M — Hyperliquid · XYZ:SP500-USD · Short · $7.410,00 Frase del sitio: "in the past 24 hours, 96.783 traders liquidated. Total liquidations were $331.96M. The largest observed liquidation order was on Hyperliquid - XYZ:SP500-USD, valued at $6.49M." (96.783 traders, formato decimal europeo del sitio)

### Heatmap por activo (24h)

| Activo | Liq 24h | Reparto |
|---|---|---|
| BTC | $109.96M | Short 80.0% |
| ETH | $60.61M | Short 73.3% |
| Other | $21.50M | Short 54.3% |
| ZEC | $18.11M | Short 85.1% |
| TRUMP | $11.60M | — |
| SOXL | $11.31M | — |
| SNDK | $9.81M | — |
| XYZ:SP500 | $9.42M | — |
| RIVER | $7.42M | — |
| SKHYNIX | $5.64M | — |
| SOL | $4.94M | — |
| HYPE | $4.79M | — |
| XAU | $4.51M | — |
| EVAA | $4.02M | — |
| XYZ:SOXL | $3.50M | — |
| NVDA | $2.96M | — |
| FIGHT | $2.91M | — |

Resto del heatmap sin valor visible: WLFI, XRP, SOXS, BTW, XYZ:XYZ100, NEAR, 1000PEPE, ANT, XYZ:ANT, ANTHROPIC, EUL, TRX, MU, PEPE, KORU, BZ, VANA, XAG, DOGE, ENA, CL, SNXX, PUMP, XYZ:CBRS, UNI, SPCX, PIEVERSE, SKHY, KPEPE, QQQ, MSTR, SUI, XYZ:BE.

Verificación BTC long%: del detalle por activo, BTC 24h long $22,02M / total BTC $109,96M = 20,03%, complementario del "Short 80,0%" del heatmap ✔

### Tabla por activo y ventana (top 20)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $60288.5 | +2.46% | $2.87M | $16.50K | $4.67M | $1.66M | $19.23M | $25.49M | $22.02M | $87.94M |
| 2 | ETH | $1678.07 | +2.23% | $1.36M | $15.64K | $3.19M | $1.18M | $12.39M | $15.88M | $16.19M | $44.41M |
| 3 | SOL | $73.18 | +2.88% | $55.05K | $4.49K | $75.16K | $96.04K | $975.01K | $647.43K | $1.17M | $3.77M |
| 4 | HYPE | $68.158 | +4.57% | $307.69K | $703.16 | $351.33K | $24.54K | $691.74K | $1.24M | $773.78K | $4.02M |
| 5 | ZEC | $845.32 | +8.79% | $190.27K | $7.14K | $522.76K | $2.04M | $1.57M | $3.17M | $2.71M | $15.40M |
| 6 | XRP | $0.9566 | +2.67% | $14.76K | $2.63K | $41.31K | $45.30K | $685.60K | $263.19K | $713.09K | $1.83M |
| 7 | XAU | $3612.68 | -0.59% | $3.20K | $819.47 | $169.38K | $16.67K | $1.92M | $437.63K | $3.18M | $1.33M |
| 8 | SOXL | $45.19 | +14.78% | $331.25K | $38.06K | $337.29K | $1.62M | $3.21M | $4.43M | $4.98M | $6.33M |
| 9 | NVDA | $157.09 | +3.72% | $21.84K | $71.99 | $172.54K | $14.50K | $1.02M | $1.16M | $1.12M | $1.84M |
| 10 | ANT | $110.59 | +4.84% | $59.42K | $1.03K | $61.19K | $101.93K | $279.97K | $985.14K | $314.87K | $1.11M |
| 11 | SPCX | $137.28 | +0.32% | $327.14K | $886.22 | $427.86K | $886.22 | $446.43K | $79.08K | $465.48K | $165.23K |
| 12 | BNB | $569.27 | +3.41% | $463.26 | $44.49K | $463.26 | $110.07K | $26.16K | $114.50K | $36.31K | $390.42K |
| 13 | DOGE | $0.05892 | +1.48% | $6.61K | $0 | $7.61K | $11.50K | $223.59K | $54.12K | $331.33K | $632.49K |
| 14 | NEAR | $3.238 | +8.66% | $18.13K | $221.56 | $30.02K | $144.40K | $162.52K | $245.69K | $212.97K | $1.74M |
| 15 | GOOGL | $298.95 | +1.70% | $0 | $603.74 | $0 | $4.38K | $7.42K | $5.87K | $14.46K | $15.66K |
| 16 | MU | $727.64 | +5.47% | $508.63 | $0 | $609.25 | $266.68K | $159.77K | $382.34K | $246.67K | $889.29K |
| 17 | XAUT | $3601.6 | -0.44% | $115.26 | $0 | $1.23K | $516.56 | $10.58K | $8.69K | $20.48K | $18.71K |
| 18 | EVAA | $14.7527 | -11.55% | $32.63K | $721.87 | $74.01K | $150.48K | $206.18K | $928.63K | $1.51M | $2.51M |
| 19 | SNDK | $92.93 | +4.32% | $56.53K | $320.88K | $180.28K | $1.21M | $3.44M | $3.04M | $4.47M | $5.33M |
| 20 | CL | $86.45 | +4.51% | $0 | $26.76 | $0 | $11.07K | $46.21K | $549.46K | $71.01K | $759.21K |

Acciones tokenizadas e índices son una porción material del total: $43,78M de los $331,96M (13,2%).

### Tabla por exchange (vista 4h, la que abre por defecto)

| Exchange | Liquidations | Long | Short | Market share | Long/Short |
|---|---|---|---|---|---|
| All | $30.14M | $16.21M | $13.93M | 100.0% | 53.8% Long |
| Binance | $13.22M | $7.37M | $5.85M | 43.9% | 55.8% Long |
| OKX | $5.32M | $2.45M | $2.87M | 17.6% | 53.9% Short |
| Hyperliquid | $4.61M | $2.11M | $2.51M | 15.3% | 54.3% Short |
| Gate | $2.62M | $2.17M | $452.46K | 8.7% | 82.8% Long |
| Bybit | $2.36M | $981.04K | $1.38M | 7.8% | 58.5% Short |
| Bitget | $1.02M | $538.56K | $485.85K | 3.4% | 52.6% Long |
| HTX | $612.41K | $306.21K | $306.21K | 2.0% | 50.0% Long |
| Aster | $305.76K | $231.71K | $74.04K | 1.0% | 75.8% Long |
| Lighter | $56.16K | $49.47K | $6.69K | 0.2% | 88.1% Long |
| Bitfinex | $0 | — | — | 0.0% | — |

Top 10 Liquidation Events de C1: "No matching data" (bloque vacío, comportamiento esperado).

Live Liquidations (30m): $1,14M · 115 órdenes · +$197,75K desde la apertura. La orden mayor del flujo vivo es LINKUSDT Long $197,75K a las 18:43:19 (sitio, UTC-3) = 21:43:19 UTC.

## C2 · Liquidation Heatmap por precio

https://www.coinglass.com/LiquidationHeatMap/BTC · captura 2026-12-01T21:44 UTC

Cabecera: Model 1 · Pair BTCUSDT · Binance · Range 24 hour · Updated 18:43 (sitio, UTC-3) = 2026-12-01T21:43 UTC Intensity: ≥0% · 0 — ≤100% · 48,7M

### Key liquidation levels

Arriba · short liquidations:

| Precio | Tamaño | Distancia |
|---|---|---|
| 63,068 | 10.4M | +4.58% |
| 62,915 | 11.7M | +4.33% |
| 62,048 | 11.2M | +2.89% |
| 61,844 | 18.5M | +2.55% |
| 61,692 | 35.7M | +2.30% |
| 61,437 | 17.2M | +1.88% |
| 61,182 | 14.0M | +1.46% |
| 60,978 | 22.0M | +1.12% ← primer nivel arriba |

Abajo · long liquidations:

| Precio | Tamaño | Distancia |
|---|---|---|
| 59,908 | 47.5M | −0.66% ← primer nivel abajo |
| 59,602 | 11.2M | -1.16% |
| 59,449 | 23.7M | -1.42% |
| 58,888 | 25.4M | -2.35% |
| 58,684 | 20.5M | -2.69% |
| 58,531 | 47.9M | -2.94% |
| 58,277 | 13.5M | -3.36% |
| 57,971 | 28.0M | -3.87% |

### Market overview

| Campo | Valor |
|---|---|
| Open liquidation levels (total) | $983,6M |
| Longs (below price) | $583,9M · 59% |
| Shorts (above price) | $399,7M · 41% |
| Liquidated in 24h | "Sign in" — sesión de CoinGlass cerrada → null |
| of which longs / shorts | — / — → null |
| Largest single level | $48,7M (precio no expuesto por el panel → null) |
| Price step / column period | 50,97 / 5m |

Verificación: 583,9 + 399,7 = 983,6 ✔ (longs + shorts = total de niveles abiertos)

Derivado: liqmap_ratio_cercania = |−0,66| / 1,12 = 0,5893 Fórmula: distancia % del primer nivel en contra del largo (abajo) ÷ distancia % del primer nivel a favor (arriba). Menor a 1 ⇒ el riesgo del largo está más cerca que su premio. Además, el nivel de abajo ($47,5M) es 2,16× el de arriba ($22,0M).

## C3 · Top Liquidation Events

https://www.coinglass.com/pro/futures/liquidation-events · captura 2026-12-01T21:44 UTC

Tabla histórica que casi no cambia. Se transcriben las 3 primeras filas y la fila 50.

| # | Fecha | Liquidations | Long | Short | Liq.Traders | BTC Amplitude (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 50 | 2021-02-09 | $1.12B | $908.31M | $208.38M | 186.62K | 8.18 | — |

La tabla ahora lista 52 filas, no 50 (filas 51 y 52: 2021-04-12 $1,12B y 2024-12-04 $1,10B). liq_top50_piso usa la fila 50 según método: $1,12B.

liq_24h_entra_top50 = false. El total de 24 h de hoy ($331,96M) es un 30% del piso del registro ($1,12B): muy lejos de entrar.

## C4 · Liquidation Levels

https://www.coinglass.com/liquidation-levels/BTC · captura 2026-12-01T21:45 UTC

Cabecera: Binance · BTCUSDT · 60.314,5 (+2,48% 24h) · vista por defecto 3D · 1m

| Campo | Valor |
|---|---|
| Nearest short magnet zone | 61.359,5 – 61.912,2 · +2,22% · Strength 931 |
| Nearest long magnet zone | 59.493,8 – 60.115,7 · −0,80% · Strength 661 |
| CLLD | −484 · ▼ Bearish turn · 12-01 09:20 (sitio, UTC-3) = 2026-12-01T12:20 UTC · "More short levels · 1h change −90" |

### Key liquidation levels — dentro de ±2%, ordenados por fuerza

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 61,514.9 | +1.99% | Mid leverage | 58.6 |
| Short | 61,480.4 | +1.93% | High leverage | 50.0 |
| Short | 61,411.3 | +1.82% | High leverage | 44.0 |
| Short | 61,376.7 | +1.76% | High leverage | 36.0 |
| Short | 61,238.5 | +1.53% | High leverage | 25.8 |
| Last price 60.314,5 |  |  |  |  |
| Long | 60,029.3 | -0.47% | High leverage | 67.0 |
| Long | 59,822.1 | -0.82% | Mid leverage | 68.2 |
| Long | 59,787.5 | -0.87% | High leverage | 54.3 |
| Long | 59,683.9 | -1.05% | Mid leverage | 62.3 |
| Long | 59,407.5 | -1.50% | Mid leverage | 95.9 |

Dentro de ±2% los niveles long son más fuertes individualmente (67,0 / 68,2 / 95,9) que los short (58,6 / 50,0 / 44,0) y están más cerca.

### Strength by distance (cubre solo hasta ±10%)

Shorts 1.765 · Longs 2.925

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 41 | 504 |
| 1–2% | 356 | 545 |
| 2–3% | 947 | 210 |
| 3–5% | 401 | 1,195 |
| 5–10% | 20 | 471 |

Verificación: shorts 41+356+947+401+20 = 1.765 ✔ · longs 504+545+210+1.195+471 = 2.925 ✔

La banda 0–1% es 504 de fuerza long contra 41 de short: 12 a 1. Es el campo inmediato y está cargado de longs.

### By leverage tier (cuenta todos los niveles)

Shorts 1.765 · Longs 2.925 · Total 4.690

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 558 | 812 |
| Mid leverage | 966 | 1,590 |
| Low leverage | 240 | 523 |

Verificación: shorts 558+966+240 = 1.764 (≈1.765) ✔ · longs 812+1.590+523 = 2.925 ✔ · total 4.690 ✔ Que los totales de "Strength by distance" y "By leverage tier" coincidan hoy es casualidad del día (alcances distintos: hasta ±10% vs todos los niveles). Que no coincidan no sería anomalía.

### Magnet zones (top 3 por lado dentro de ±10%)

Shorts get liquidated:

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 61,359.5 – 61,912.2 | +2.22% | 931 | 0.92% |
| 2 | 61,912.2 – 62,188.6 | +2.86% | 242 | 0.46% |
| 3 | 62,188.6 – 62,603.2 | +3.44% | 240 | 0.69% |

Longs get liquidated:

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 57,351.8 – 57,835.5 | -4.50% | 819 | 0.80% |
| 2 | 59,493.8 – 60,115.7 | -0.80% | 661 | 1.03% |
| 3 | 59,148.4 – 59,459.3 | -1.64% | 299 | 0.52% |

### Near-field balance (±3%)

Longs 49% · 1.259 | Shorts 51% · 1.336 Texto del sitio: "Balanced: neither side adds much fuel to a move · short share −11 pts vs 24h ago"

### CLLD history — giros recientes

| Giro | Hora del sitio (UTC-3) | UTC |
|---|---|---|
| ▼ Bearish turn | 12-01 09:20 | 2026-12-01T12:20 |
| ▲ Bullish turn | 11-30 17:10 | 2026-11-30T20:10 |
| ▼ Bearish turn | 11-29 15:28 | 2026-11-29T18:28 |
| ▲ Bullish turn | 11-29 07:23 | 2026-11-29T10:23 |

Bullish turns 2 · Bearish turns 2.

Frase del sitio, transcrita: "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." El giro del CLLD no es señal.
