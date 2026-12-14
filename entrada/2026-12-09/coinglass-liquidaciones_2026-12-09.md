---
schema: 3
doc: liquidaciones
fecha: 2026-12-09
captura_utc_inicio: 2026-12-09T21:44
captura_utc_fin: 2026-12-09T21:45
btc_precio: 50053.4
viewport: 1600x1200
liq_1h_total: 33830000
liq_4h_total: 197090000
liq_4h_long: 136170000
liq_4h_short: 60920000
liq_12h_total: 478080000
liq_24h_total: 593260000
liq_24h_long: 224340000
liq_24h_short: 368930000
liq_24h_long_pct: 37.8
liq_1h_share_24h: 5.70
liq_btc_24h: 344250000
liq_eth_24h: 106150000
liq_acciones_tokenizadas_24h: 27029000
liq_metales_24h: 8110000
liq_traders_24h: 117756
liq_orden_mayor_usd: 11440000
liq_orden_mayor_venue: Binance
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 49720.35
liq_exchange_mayor_cuota: 41.1
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1 · BTCUSDT · Binance · 24 hour"
liqmap_total_abierto: 594900000
liqmap_longs_abajo: 399100000
liqmap_longs_pct: 67
liqmap_shorts_arriba: 195800000
liqmap_shorts_pct: 33
liqmap_nivel_mayor_usd: 60600000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: 121300000
liqmap_liquidado_24h_longs: 36100000
liqmap_liquidado_24h_shorts: 85200000
liqmap_primer_arriba_dist_pct: 0.88
liqmap_primer_abajo_dist_pct: 1.92
liqmap_ratio_cercania: 2.18
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "50646.5-50807.3"
liqlevels_iman_short_dist_pct: 1.34
liqlevels_iman_short_fuerza: 167
liqlevels_iman_long_rango: "48492.6-48942.7"
liqlevels_iman_long_dist_pct: -2.64
liqlevels_iman_long_fuerza: 258
liqlevels_campo_cercano_longs_pct: 33
liqlevels_campo_cercano_short_cambio_24h_pts: -13
liqlevels_fuerza_shorts_total: 1057
liqlevels_fuerza_longs_total: 2131
liqlevels_fuerza_shorts_total_tier: 1057
liqlevels_fuerza_longs_total_tier: 2140
liqlevels_clld: 174
liqlevels_clld_ultimo_giro: 2026-12-09T14:54
anomalias:
  - "C2: el panel declara 'Largest single level 60.6M' pero el mayor nivel listado en los cuatro por lado es 29.3M; el precio del nivel mayor no está expuesto y liqmap_nivel_mayor_precio va null"
  - "C1: liq_acciones_tokenizadas_24h suma solo NVDA, SOXL, SNDK y MU, los tokenizados con cifra en la página 1 de la tabla por activo; SKHYNIX y los pares XYZ:* aparecen en el heatmap sin cifra legible, por lo que el total es un piso, no la suma completa"
  - "C1: liq_metales_24h incluye solo XAU; XAG figura en el heatmap pero sin cifra en la página 1 de la tabla por activo"
  - "C3: la tabla trae 53 filas, no 50; liq_top50_piso usa la fila 50 (2021-03-30, $1.14B) según el método, y la fila 53 marca $1.10B"
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier
---

# CoinGlass · Liquidaciones · 2026-12-09

- **Fecha (America/New_York):** 2026-12-09
- **Hora local de inicio (UTC-3):** 18:44
- **Ventana UTC de captura:** 2026-12-09T21:44 – 2026-12-09T21:45
- **Método:** extracción por JavaScript sobre el DOM del navegador integrado, viewport 1600×1200. Sesión de CoinGlass iniciada: "Liquidated in 24h" de C2 se leyó correctamente.
- **Anomalías:** 4 (ver frontmatter). Precio del nivel mayor de C2 no expuesto; totales de acciones tokenizadas y metales son pisos, no sumas completas; C3 trae 53 filas.

## Síntesis de liquidaciones

1. **$593.26M liquidados en 24 h, con los cortos pagando la mayor parte: $368.93M (62.2%) contra $224.34M de largos (37.8%).** Es el reparto esperado en un día de +5.85%.
2. **La purga se está apagando.** `liq_1h_share_24h` = **5.70** contra un reparto uniforme de 4.17: la última hora sigue por encima del ritmo medio, pero muy lejos de la ventana de 4 h, que concentró $197.09M (33% del total de 24 h en una sexta parte del tiempo).
3. **El signo se dio vuelta dentro del día.** En 12 h los cortos dominaban ($302.42M contra $175.66M), pero en las últimas 4 h **los largos son el 69.1%** ($136.17M contra $60.92M) y en la última hora el reparto es casi par ($17.09M / $16.74M). El rebote ya está cobrando a los largos que entraron tarde.
4. **BTC concentra $344.25M (58% del total), con 71.1% del lado corto.** ETH aporta $106.15M. La orden individual mayor fue un **long de $11.44M en Binance BTCUSDT a $49,720.35**.
5. **El mapa de liquidaciones está cargado abajo: $399.1M de largos (67%) contra $195.8M de cortos (33%)**, sobre $594.9M de niveles abiertos. En 24 h ya se ejecutaron $121.3M ($36.1M largos / $85.2M cortos).
6. **Pero lo cercano está arriba.** `liqmap_ratio_cercania` = **2.18**: el primer nivel a favor del largo está a +0.88% y el primer nivel en contra a −1.92%. El premio inmediato está a menos de la mitad de la distancia que el riesgo inmediato.
7. **C4 lo confirma con otra medida: el campo cercano ±3% es 67% cortos y 33% largos, y la cuota corta cayó 13 puntos en 24 h.** El combustible pesado de largos está lejos: las dos zonas imán mayores por el lado largo están a −8.22% y −6.98%, con fuerzas 314 y 272.
8. **El CLLD está en +174 con giro bajista registrado hoy a las 14:54 UTC** y cambio de −26 en la última hora. El propio sitio advierte que sus giros aciertan "más o menos la mitad de las veces": **el giro del CLLD no es señal**, se transcribe como registro de quién está agregando apalancamiento.

## C1 · Liquidaciones

- **URL:** https://www.coinglass.com/liquidations
- **Captura:** 2026-12-09T21:44 UTC

### Totales por ventana

| Ventana | Total | Long | Short | Verificación L+S |
|---|---|---|---|---|
| 1h Rekt | **$33.83M** | $17.09M | $16.74M | $33.83M ✓ |
| 4h Rekt | **$197.09M** | $136.17M | $60.92M | $197.09M ✓ |
| 12h Rekt | **$478.08M** | $175.66M | $302.42M | $478.08M ✓ |
| 24h Rekt | **$593.26M** | $224.34M | $368.93M | $593.27M ✓ (0.002%) |

**Desglose 24h:** Long 37.8% · Short 62.2%. Verificación: 224.34 / 593.26 = **37.81%** ✓

**Derivado:** `liq_1h_share_24h` = 33.83 / 593.26 × 100 = **5.70**. Reparto uniforme = 4.17. Por encima del uniforme: la purga sigue por encima del ritmo medio del día, aunque muy por debajo del pico de la ventana de 4 h.

### Frase del sitio y orden mayor

"According to CoinGlass, in the past 24 hours, 117.756 traders liquidated. Total liquidations were $593.26M. The largest observed liquidation order was on Binance - BTCUSDT, valued at $11.44M."

- **Traders liquidados 24h:** 117,756
- **Orden mayor observada 24h:** $11.44M · Binance · BTCUSDT · **Long** · $49,720.35
- **Mayor cuota por exchange:** Binance **41.1%**

### Heatmap por activo (24h)

BTC **$344.25M** (Short 71.1%) · ETH **$106.15M** (Short 59.5%) · Other $23.46M · SOXL $11.91M · SOL $11.86M · ZEC $9.15M · NVDA $8.42M · XAU $8.11M · IOTX $6.15M · ZETA $5.32M · SNDK $5.06M · XRP $4.70M

Resto del heatmap sin cifra legible: EDEN, NEAR, XYZ:NVDA, STRK, HYPE, ENA, XAG, DOGE, XYZ:SOXL, MU, 1000PEPE, SOXS, XYZ:SP500, ALLO, SPCX, TRUST, BNB, FIGHT, SKHYNIX, SNXX, IO:NVDA, POWER, XYZ:NBIS, SUI, BCH, FET, PEPE, FIL, TRUMP, ANT, ARB, ADA, AAVE, LINK, KORU, KAT, RIVER, XAUT.

**Verificación BTC long%:** del desglose por activo, BTC 24h Long $99.49M + Short $244.76M = $344.25M, coincide con el heatmap. Long% = 99.49 / 344.25 = **28.9%**, Short% = **71.1%** ✓ coincide con la etiqueta del heatmap.

### Liquidaciones por exchange (ventana 4h, la que trae el panel)

| Exchange | Liquidaciones | Long | Short | Cuota | L/S |
|---|---|---|---|---|---|
| **All** | **$197.09M** | $136.17M | $60.92M | 100.0% | 69.1% Long |
| Binance | $79.44M | $56.35M | $23.08M | 40.3% | 70.9% Long |
| Hyperliquid | $57.53M | $44.61M | $12.92M | 29.2% | 77.5% Long |
| OKX | $16.84M | $9.69M | $7.15M | 8.5% | 57.5% Long |
| Bybit | $16.57M | $10.11M | $6.47M | 8.4% | 61.0% Long |
| Gate | $12.76M | $8.27M | $4.49M | 6.5% | 64.8% Long |
| Bitget | $8.47M | $4.24M | $4.23M | 4.3% | 50.0% Long |
| HTX | $4.08M | $2.04M | $2.04M | 2.1% | 50.0% Long |
| Aster | $954.50K | $618.96K | $335.54K | 0.5% | 64.8% Long |
| Lighter | $449.09K | $246.57K | $202.52K | 0.2% | 54.9% Long |
| Bitfinex | $0 | — | — | 0.0% | — |

**Verificación:** suma de cuotas = 100.0% ✓. **Hyperliquid aporta el 29.2% de las liquidaciones de 4 h con el 5.78% del OI de BTC (A3): su apalancamiento efectivo es desproporcionado.**

### Tabla por activo y ventana

| # | Activo | Precio | 24h% | 1h L | 1h S | 4h L | 4h S | 12h L | 12h S | 24h L | 24h S |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $50029 | +5.46% | $3.99M | $4.70M | $73.73M | $34.89M | $86.99M | $199.16M | **$99.49M** | **$244.76M** |
| 2 | ETH | $1504.5 | +5.15% | $930.00K | $4.09M | $25.14M | $12.29M | $33.12M | $53.13M | $43.00M | $63.15M |
| 3 | SOL | $61.96 | +3.61% | $93.40K | $202.84K | $2.35M | $930.77K | $3.82M | $5.93M | $5.04M | $6.82M |
| 4 | HYPE | $62.831 | +5.78% | $3.78K | $7.16K | $542.56K | $73.89K | $600.90K | $1.61M | $748.88K | $1.73M |
| 5 | XAU | $3844.83 | +2.20% | $51.54K | $2.33M | $1.69M | $3.66M | $1.77M | $5.62M | $2.09M | $6.02M |
| 6 | ZEC | $757.71 | -0.95% | $187.04K | $136.32K | $2.65M | $276.98K | $3.82M | $2.74M | $5.07M | $4.09M |
| 7 | NVDA | $134.85 | +3.18% | $4.43M | $1.02M | $5.35M | $1.03M | $5.75M | $1.62M | $6.79M | $1.63M |
| 8 | XRP | $0.813 | +2.72% | $29.03K | $193.79K | $833.88K | $414.42K | $1.50M | $2.21M | $2.14M | $2.56M |
| 9 | ANT | $119.59 | +3.20% | $6.34K | $27.83K | $82.84K | $50.98K | $121.48K | $404.33K | $142.25K | $414.13K |
| 10 | BNB | $455.85 | +1.91% | $5.93K | $9.07K | $274.50K | $39.06K | $336.83K | $323.83K | $559.75K | $370.17K |
| 11 | SOXL | $36.43 | +11.58% | $873.03K | $1.11M | $3.36M | $1.45M | $4.31M | $4.45M | $6.81M | $5.10M |
| 12 | XAUT | $3817.29 | +2.15% | $5.64K | $14.14K | $34.78K | $257.27K | $55.58K | $338.53K | $94.72K | $341.93K |
| 13 | NEAR | $2.78 | -6.68% | $4.29K | $4.18K | $1.15M | $15.80K | $1.60M | $283.85K | $3.35M | $358.57K |
| 14 | GOOGL | $283.56 | -0.44% | $2.55K | $56.87 | $94.93K | $56.87 | $97.96K | $207.52 | $214.41K | $207.52 |
| 15 | DOGE | $0.04909 | +0.57% | $18.16K | $7.39K | $533.14K | $39.15K | $981.63K | $579.65K | $1.38M | $665.14K |
| 16 | SPCX | $138.27 | +2.71% | $14.03K | $68.38 | $48.49K | $61.65K | $99.25K | $832.55K | $110.16K | $836.70K |
| 17 | MU | $740.43 | +11.00% | $49.01K | $108.40K | $244.85K | $142.77K | $296.89K | $980.17K | $667.22K | $982.43K |
| 18 | SP500 | $7265.6 | +0.27% | $95.71 | $0 | $1.48K | $0 | $1.48K | $0 | $1.48K | $0 |
| 19 | CL | $81.85 | -0.23% | $10.14K | $978.84 | $61.76K | $1.10K | $123.15K | $18.13K | $139.07K | $80.00K |
| 20 | SNDK | $93.7 | +4.86% | $188.90K | $242.82K | $994.27K | $507.12K | $2.00M | $1.62M | $3.29M | $1.76M |

**Acciones tokenizadas y semis, 24h (long + short):** NVDA $8.42M · SOXL $11.91M · SNDK $5.05M · MU $1.65M → **$27.03M** sumados. SKHYNIX y los pares XYZ:* aparecen en el heatmap sin cifra en esta página, por lo que el total es un piso.

**Metales, 24h:** XAU $8.11M. XAG figura en el heatmap sin cifra en la página 1, por lo que `liq_metales_24h` cubre solo XAU.

**El bloque "Top 10 Liquidation Events" de esta página viene vacío**, consistente con el método.

**Cruce con A1:** barra superior de A1 $576.50M (21:36 UTC) vs C1 $593.26M (21:44 UTC) → divergencia **2.9%**, por debajo del umbral de 5%. Es coherente con 8 minutos de diferencia en una ventana móvil de 24 h.

## C2 · Liquidation Heatmap por precio

- **URL:** https://www.coinglass.com/LiquidationHeatMap/BTC
- **Captura:** 2026-12-09T21:44 UTC
- **Cabecera:** Model 1 · Pair BTCUSDT · Binance · Range **24 hour** · Updated 18:44 del sitio (= 2026-12-09T21:44 UTC)

### Key liquidation levels

**Arriba · liquidaciones de cortos**

| Precio | Tamaño | Distancia |
|---|---|---|
| 52,540 | 13.8M | +4.97% |
| 51,541 | **29.3M** | +2.97% |
| 51,241 | 17.6M | +2.37% |
| **50,492** | 13.2M | **+0.88%** |

**Abajo · liquidaciones de largos**

| Precio | Tamaño | Distancia |
|---|---|---|
| **49,094** | 16.1M | **-1.92%** |
| 48,096 | 20.0M | -3.91% |
| 47,596 | 15.5M | -4.91% |
| 47,147 | 15.1M | -5.81% |

### Market overview

| Métrica | Valor |
|---|---|
| Open liquidation levels (total) | **$594.9M** |
| Longs (below price) | **$399.1M · 67%** |
| Shorts (above price) | **$195.8M · 33%** |
| **Liquidated in 24h** | **$121.3M** |
| de los cuales longs / shorts | **$36.1M / $85.2M** |
| Largest single level | **$60.6M** (precio no expuesto) |
| Price step / column period | 49.93 / 5m |

**Verificaciones:** longs + shorts = 399.1 + 195.8 = **$594.9M** vs total declarado **$594.9M** ✓ exacta. Liquidado 24h: 36.1 + 85.2 = **$121.3M** ✓ exacta. Reparto 67/33: 399.1/594.9 = **67.1%** ✓

**Derivado:** `liqmap_ratio_cercania` = distancia del primer nivel en contra del largo (1.92%) / distancia del primer nivel a favor (0.88%) = **2.18**. Mayor a 1: el premio inmediato está más cerca que el riesgo inmediato.

Nota: el "Largest single level" de $60.6M no aparece entre los cuatro niveles mostrados por lado (el mayor listado es $29.3M en 51,541), de modo que está fuera de la ventana de ±5% que publica el panel. Su precio no es legible y va `null`.

## C3 · Top Liquidation Events

- **URL:** https://www.coinglass.com/pro/futures/liquidation-events
- **Captura:** 2026-12-09T21:45 UTC

| Rank | Fecha | Liquidaciones | Long | Short | Liq. Traders | Amplitud BTC % | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 | 2025-10-10 | **$19.16B** | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 50 | 2021-03-30 | **$1.14B** | $843.07M | $293.42M | 173.46K | 5.1 | - |

La tabla trae 53 filas en esta captura; las tres últimas son 2021-02-09 ($1.12B), 2021-04-12 ($1.12B) y 2024-12-04 ($1.10B).

**Piso del registro (fila 50):** $1.14B. **El total de 24 h de hoy ($593.26M) no entra en el top 50**: está un 48% por debajo del piso. `liq_24h_entra_top50: false`.

## C4 · Liquidation Levels

- **URL:** https://www.coinglass.com/liquidation-levels/BTC
- **Captura:** 2026-12-09T21:45 UTC
- **Vista:** Binance · BTCUSDT · **3D · 1m** (vista por defecto) · Last price 50,053.4 (+5.35% 24h)

### Zonas imán más cercanas

| Lado | Rango | Distancia | Fuerza |
|---|---|---|---|
| **Nearest short magnet zone** | 50,646.5 – 50,807.3 | **+1.34%** | **167** |
| **Nearest long magnet zone** | 48,492.6 – 48,942.7 | **−2.64%** | **258** |

### CLLD · Cumulative Liquidation Levels Delta

**+174** · ▼ **Bearish turn** · 12-09 11:54 del sitio = **2026-12-09T14:54 UTC** · "More long levels · 1h change −26"

**Giros recientes:** ▼ Bearish 12-09 11:54 · ▲ Bullish 12-08 12:57 · ▼ Bearish 12-07 20:35 · ▲ Bullish 12-07 02:01 (horas del sitio, UTC-3; = 14:54, 15:57, 23:35 y 05:01 UTC respectivamente). En la ventana: 2 giros alcistas, 2 bajistas.

**Frase del sitio, transcrita:** "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." **El giro del CLLD no es señal.**

### Niveles clave dentro de ±2%, ordenados por fuerza

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 50,919.8 | +1.73% | High leverage | 31.7 |
| Short | 50,759.1 | +1.41% | High leverage | 63.0 |
| Short | 50,726.9 | +1.35% | Mid leverage | 14.1 |
| Short | 50,694.8 | +1.28% | High leverage | 55.3 |
| Short | 50,662.6 | +1.22% | Mid leverage | 24.6 |
| *Last price 50,053.4* | | | | |
| Long | 49,441.0 | -1.22% | High leverage | 12.2 |
| Long | 49,248.1 | -1.61% | Mid leverage | 8.6 |
| Long | 49,151.7 | -1.80% | Mid leverage | 8.9 |
| Long | 49,087.4 | -1.93% | High leverage | 15.6 |
| Long | 49,055.2 | -1.99% | High leverage | 15.7 |

### Strength by distance (cubre solo hasta ±10%)

**Shorts 1,057 · Longs 2,131**

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 14 | 0 |
| 1–2% | 221 | 73 |
| 2–3% | 472 | 291 |
| 3–5% | 302 | 411 |
| 5–10% | 48 | **1,357** |

El 64% de la fuerza larga está entre 5% y 10% por debajo del precio. El combustible de cortos, en cambio, está concentrado entre 1% y 3%: 693 de 1,057 (66%).

### By leverage tier (cuenta todos los niveles)

**Shorts 1,057 · Longs 2,140 · Total 3,197**

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 349 | 706 |
| Mid leverage | 579 | 1,197 |
| Low leverage | 129 | 236 |

Que los totales de "Strength by distance" (longs 2,131) y "By leverage tier" (longs 2,140) no coincidan es **esperable: los alcances son distintos** —el primero corta en ±10%, el segundo cuenta todos los niveles— y **no es anomalía**.

### Magnet zones (top 3 por lado, dentro de ±10%)

**Shorts get liquidated**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 51,128.8 – 51,289.5 | +2.30% | 216 | 0.32% |
| 2 | 51,514.5 – 51,771.7 | +3.16% | 200 | 0.51% |
| 3 | 50,646.5 – 50,807.3 | +1.34% | 167 | 0.32% |

**Longs get liquidated**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 45,824.3 – 46,049.4 | -8.22% | 314 | 0.45% |
| 2 | 46,370.8 – 46,756.6 | -6.98% | 272 | 0.77% |
| 3 | 48,492.6 – 48,942.7 | -2.64% | 258 | 0.90% |

### Near-field balance (±3%)

**Longs 33% · 345 · Shorts 67% · 694**

Texto del sitio: "Heavier on shorts: an up-move would be amplified by short liquidations · short share **-13 pts vs 24h ago**".

La asimetría del campo cercano favorece al alza, y se ha movido **13 puntos en contra de los cortos en 24 h**: parte del combustible corto ya se consumió en el rebote de hoy. El mapa completo (C2) sigue cargado abajo, pero su masa está fuera del campo cercano.
