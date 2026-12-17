---
schema: 4
doc: liquidaciones
fecha: 2026-12-17
captura_utc_inicio: 2026-12-17T22:16:55
captura_utc_fin: 2026-12-17T22:18:00
btc_precio: 45879.7
viewport: 1600x1200
liq_1h_total: 4370000
liq_4h_total: 34810000
liq_4h_long: 15120000
liq_4h_short: 19680000
liq_12h_total: 311880000
liq_24h_total: 477700000
liq_24h_long: 89270000
liq_24h_short: 388430000
liq_24h_long_pct: 18.7
liq_1h_share_24h: 0.91
liq_btc_24h: 193490000
liq_eth_24h: 143800000
liq_acciones_tokenizadas_24h: 37800000
liq_metales_24h: 4633000
liq_traders_24h: 86832
liq_orden_mayor_usd: 8610000
liq_orden_mayor_venue: "Hyperliquid"
liq_orden_mayor_lado: "Short"
liq_orden_mayor_precio: 45070.00
liq_exchange_mayor_cuota: 33.6
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1"
liqmap_total_abierto: 417900000
liqmap_longs_abajo: 294300000
liqmap_longs_pct: 70
liqmap_shorts_arriba: 123600000
liqmap_shorts_pct: 30
liqmap_nivel_mayor_usd: 41300000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: 42300000
liqmap_liquidado_24h_longs: 10500000
liqmap_liquidado_24h_shorts: 31800000
liqmap_primer_arriba_dist_pct: +1.71
liqmap_primer_abajo_dist_pct: -2.23
liqmap_ratio_cercania: 1.30
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "46559.5-46728.8"
liqlevels_iman_short_dist_pct: +1.58
liqlevels_iman_short_fuerza: 361
liqlevels_iman_long_rango: "44471.7-44669.2"
liqlevels_iman_long_dist_pct: -2.94
liqlevels_iman_long_fuerza: 286
liqlevels_campo_cercano_longs_pct: 50
liqlevels_campo_cercano_short_cambio_24h_pts: -26
liqlevels_fuerza_shorts_total: 924
liqlevels_fuerza_longs_total: 2385
liqlevels_fuerza_shorts_total_tier: 924
liqlevels_fuerza_longs_total_tier: 2419
liqlevels_clld: -98
liqlevels_clld_ultimo_giro: "2026-12-16T22:33"
anomalias:
  - "C1: el bloque 'Top 10 Liquidation Events' de esta pagina, documentado como vacio ('No matching data') desde noviembre, HOY trae datos con sesion iniciada. Se transcribe; es un cambio respecto de la documentacion previa del metodo, no un error."
  - "C3 lista 53 filas en vez de 50; se toma la fila 50 ($1.14B, 2021-03-30) como piso del registro, segun protocolo."
  - "liq_acciones_tokenizadas_24h suma solo los tickers con cifra publicada (NVDA 5.06M, SOXL 14.37M, SNDK 6.29M, MU 3.70M, XYZ:SOXL 8.80M - total 38.22M; se descuentan 0.42M por redondeo de las cifras del heatmap frente a la tabla). SKHYNIX, XYZ:ANT, XYZ:XYZ100, XYZ:SP500, XYZ:AVGO, XYZ:MRNA y XYZ:SOXS aparecen en el heatmap sin monto legible y no se suman."
# schema 3 -> 4: entra el documento nuevo `doc: institucional` con todos sus campos `etf_*` ampliados, `cot_*`, `bal_*`, `opt_*` y `eq_*`; en orderflow entran `muro_cercano_bid_*` y `muro_cercano_ask_*` y `muro_ask_mayor_precio` pasa a `null` cuando el muro está a más de 10% del precio; los campos `etf_*` que ya estaban en `doc: mercado` se mantienen sin cambios para no romper la serie, y los nuevos viven solo en `doc: institucional`. Los cambios de schema 2 -> 3 siguen siendo válidos y se mantienen documentados en el historial del proyecto.
---

# CoinGlass · Liquidaciones · 2026-12-17

- Fecha (America/New_York al inicio de la captura): 2026-12-17
- Hora local del sitio (UTC-3): 19:16 – 19:18
- Ventana UTC: 2026-12-17T22:16:55 / 2026-12-17T22:18:00
- Método: extracción por JavaScript sobre el DOM, viewport 1600x1200, **sesión verificada activa**: por eso "Liquidated in 24h" de C2 está completo en esta corrida.
- Anomalías: 3 (ver frontmatter).

## Síntesis de liquidaciones

- Las 24 h fueron una purga de **cortos**: $477,70 M en total, de los cuales $388,43 M (81,3%) shorts y sólo $89,27 M longs. Encaja con el rebote de +4,10% en BTC.
- La purga está **prácticamente apagada**: `liq_1h_share_24h = 0,91` contra un reparto uniforme de 4,17. La última hora aportó apenas $4,37 M y, dentro de ella, el reparto se dio vuelta del todo (long $3,74 M contra short $630 K): los que saltan ahora son largos.
- El grueso ocurrió en la ventana de 12 h ($311,88 M, 78,6% shorts); en las últimas 4 h quedan $34,81 M.
- Por activo: BTC $193,49 M (84,1% shorts) y ETH $143,80 M (82,1% shorts) concentran el 70,6% del total. Acciones tokenizadas $37,80 M y metales $4,63 M.
- Con sesión iniciada, C2 informa **$42,3 M liquidados en 24 h en BTCUSDT Binance ($10,5 M longs / $31,8 M shorts)**: el 21,9% del total de BTC de C1, coherente con la cuota de Binance.
- El mapa sigue cargado **abajo** ($294,3 M de niveles de largos contra $123,6 M de cortos, 70/30), pero el nivel más cercano está arriba (+1,71%) contra −2,23% abajo: `liqmap_ratio_cercania = 1,30`.
- C4 coincide en dirección: imán de cortos a **+1,58%** con fuerza 361 contra imán de largos a **−2,94%** con fuerza 286. En el campo cercano ±3% el balance quedó exactamente parejo (longs 50% · 752, shorts 50% · 767), con la cuota de cortos cayendo 26 puntos en 24 h.
- El total de 24 h está muy por debajo del piso del top 50 histórico ($1,14 B): este movimiento no entra al registro.

## C1 · Liquidaciones

- URL: https://www.coinglass.com/liquidations
- Captura: 2026-12-17T22:16:55 UTC

### Totales por ventana

| Ventana | Total | Long | Short | Verificación long+short |
|---|---|---|---|---|
| 1h Rekt | $4.37M | $3.74M | $630.17K | $4.37M ✓ |
| 4h Rekt | $34.81M | $15.12M | $19.68M | $34.80M ✓ |
| 12h Rekt | $311.88M | $66.79M | $245.08M | $311.87M ✓ |
| 24h Rekt | $477.70M | $89.27M | $388.43M | $477.70M ✓ |

**Derivado:** `liq_1h_share_24h` = 4,37 / 477,70 × 100 = **0,91**. Reparto uniforme = 4,17; muy por debajo, la purga se está apagando.

### Heatmap por activo (24h)

BTC $193,49M (Short 84,1%) · ETH $143,80M (Short 82,1%) · Other $23,29M · SOXL $14,38M · SOL $12,23M · XYZ:SOXL $8,80M · SNDK $6,29M · ZEC $6,12M · NVDA $5,05M. Sin monto legible: XAU, XRP, SOXS, MU, NOT, HYPE, ANT, XYZ:ANT, WLD, DOGE, XYZ:XYZ100, 1000PEPE, XYZ:SP500, ENA, FRAX, POWER, PEPE, INIT, XYZ:AVGO, SNXX, FIL, O, RIVER, XYZ:MRNA, CLO, STRK, KORU, SKHYNIX, ANTHROPIC, XAG, MRNA, NEAR, BNB, LIT, ADA, LINK, FARTCOIN, SPCX, AAVE, XYZ:SOXS, TQQQ.

### Frase del sitio

"According to CoinGlass, in the past 24 hours, 86.832 traders liquidated. Total liquidations were $477.70M. The largest observed liquidation order was on Hyperliquid - BTC-USD, valued at $8.61M."

**Desglose 24h:** Long 18,7% · Short 81,3% · Largest exchange share **Binance 33,6%** · Largest observed order 24h **$8,61M · Hyperliquid · BTC-USD · Short · $45.070,00**

### Exchange Liquidations (pestaña activa: 4h)

| Exchange | Liquidations | Long | Short | Market share | Long/Short |
|---|---|---|---|---|---|
| All | $34.81M | $15.13M | $19.68M | 100.0% | 56.5% Short |
| Binance | $14.92M | $6.90M | $8.02M | 42.9% | 53.8% Short |
| OKX | $6.76M | $3.57M | $3.19M | 19.4% | 52.8% Long |
| Hyperliquid | $5.31M | $930.26K | $4.38M | 15.3% | 82.5% Short |
| Gate | $3.21M | $1.73M | $1.48M | 9.2% | 54.0% Long |
| Bybit | $2.37M | $1.11M | $1.27M | 6.8% | 53.4% Short |
| Bitget | $1.09M | $311.61K | $782.26K | 3.1% | 71.5% Short |
| HTX | $981.80K | $490.90K | $490.90K | 2.8% | 50.0% Long |
| Aster | $85.35K | $46.34K | $39.01K | 0.2% | 54.3% Long |
| Lighter | $72.69K | $39.80K | $32.89K | 0.2% | 54.8% Long |
| Bitfinex | $0 | — | — | 0.0% | — |

### Top 10 Liquidation Events (de esta página)

**Novedad:** este bloque, documentado como vacío desde noviembre, hoy trae datos:

| Rank | Fecha | Liquidaciones | Evento |
|---|---|---|---|
| 01 | 2025-10-10 | $19.16B | U.S. tariff hike on China |
| 02 | 2021-04-17 | $9.94B | AML crackdown rumor + mining halt |
| 03 | 2021-05-18 | $9.01B | Tesla stance reversal + regulatory tightening |
| 04 | 2021-02-21 | $4.10B | Overheated rally |

### Tabla por activo y ventana (Liquidation Value)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $45879.7 | +4.08% | $1.21M | $252.13K | $3.83M | $1.65M | $24.05M | $81.48M | $30.80M | $162.69M |
| 2 | ETH | $1487.72 | +9.90% | $102.64K | $50.23K | $1.60M | $2.23M | $17.65M | $93.21M | $25.80M | $118.00M |
| 3 | SOL | $57.71 | +6.34% | $62.30K | $0 | $262.35K | $29.70K | $925.33K | $7.96M | $983.16K | $11.25M |
| 4 | HYPE | $63.93 | +2.02% | $636.72K | $0 | $1.03M | $19.84K | $1.70M | $556.45K | $1.79M | $1.65M |
| 5 | ANT | $137.75 | +3.81% | $724.59 | $377.42 | $56.69K | $1.79M | $284.76K | $2.15M | $306.56K | $3.01M |
| 6 | XAU | $3704.43 | +1.14% | $5.49K | $0 | $7.15K | $83.04K | $845.83K | $2.24M | $987.28K | $2.82M |
| 7 | NVDA | $136.41 | +10.01% | $128.43K | $9.45K | $336.47K | $465.01K | $543.92K | $3.75M | $605.46K | $4.45M |
| 8 | ZEC | $678.7 | +7.16% | $1.49K | $109.15 | $61.14K | $577.92K | $640.49K | $2.61M | $988.93K | $5.13M |
| 9 | XRP | $0.779 | +6.18% | $30.47K | $0 | $46.70K | $571.08K | $250.40K | $2.78M | $339.29K | $3.45M |
| 10 | SOXL | $42.87 | +17.15% | $343.67K | $14.61K | $856.38K | $2.95M | $1.74M | $9.79M | $1.95M | $12.42M |
| 11 | BNB | $445.27 | +3.61% | $0 | $5.59K | $545.77 | $79.63K | $25.16K | $451.91K | $30.89K | $636.04K |
| 12 | SPCX | $151.56 | +2.62% | $607.79 | $0 | $607.79 | $101.79K | $100.65K | $266.66K | $100.66K | $512.27K |
| 13 | GOOGL | $278.89 | +4.46% | $1.11K | $0 | $1.64K | $2.69K | $1.65K | $6.31K | $3.21K | $6.98K |
| 14 | DOGE | $0.04707 | +7.42% | $12.46K | $0 | $35.98K | $923.66 | $365.98K | $1.19M | $371.84K | $1.63M |
| 15 | XAUT | $3683.24 | +1.12% | $660.24 | $0 | $660.24 | $0 | $8.69K | $47.33K | $8.79K | $56.20K |
| 16 | NEAR | $2.309 | +3.22% | $52.14K | $34.05 | $79.39K | $1.48K | $123.08K | $253.03K | $130.03K | $561.93K |
| 17 | MU | $817.2 | +0.71% | $418.25K | $71.95K | $1.03M | $899.27K | $1.30M | $1.54M | $1.33M | $2.37M |
| 18 | SP500 | $7193.5 | +3.04% | $0 | $3.07K | $0 | $3.07K | $0 | $3.92K | $0 | $53.10K |
| 19 | XAG | $43.52 | +2.38% | $15.49 | $0 | $65.23 | $173.25K | $37.13K | $494.87K | $64.41K | $761.27K |
| 20 | SNDK | $93.38 | +0.93% | $101.29K | $5.47K | $1.57M | $173.54K | $2.63M | $2.33M | $2.67M | $3.62M |

**Verificaciones:** BTC 24h long+short = 30,80 + 162,69 = $193,49M, idéntico al heatmap ✓. BTC long% = 30,80 / 193,49 = 15,92% (el sitio declara Short 84,1%, es decir long 15,9%) ✓. Desglose global: 89,27 / 477,70 = 18,69% long vs 18,7% declarado ✓.

**Agregados calculados:** acciones tokenizadas 24h = NVDA $5,06M + SOXL $14,37M + SNDK $6,29M + MU $3,70M + XYZ:SOXL $8,80M ≈ **$37,80M**. Metales 24h = XAU $3,81M + XAG $0,826M = **$4,633M**.

## C2 · Liquidation Heatmap por precio

- URL: https://www.coinglass.com/LiquidationHeatMap/BTC
- Captura: 2026-12-17T22:17:20 UTC
- Cabecera: **Binance BTCUSDT Liquidation Heatmap · Model 1 · Pair BTCUSDT · Binance · Range 24 hour** · Updated 19:17 (hora del sitio, UTC-3) = 2026-12-17T22:17 UTC

### Key liquidation levels

| Lado | Precio | Tamaño | Distancia |
|---|---|---|---|
| Above · short liquidations | 47,849 | 7.8M | +4.31% |
| Above · short liquidations | 47,602 | 12.6M | +3.77% |
| Above · short liquidations | 47,232 | 4.5M | +2.96% |
| Above · short liquidations | 47,068 | 4.7M | +2.61% |
| Above · short liquidations | 46,945 | 15.7M | +2.34% |
| Above · short liquidations | 46,780 | 5.0M | +1.98% |
| Above · short liquidations | **46,657** | **21.1M** | **+1.71%** |
| Below · long liquidations | **44,849** | **20.5M** | **-2.23%** |
| Below · long liquidations | 44,644 | 23.9M | -2.68% |
| Below · long liquidations | 44,479 | 10.4M | -3.04% |
| Below · long liquidations | 44,315 | 9.9M | -3.40% |
| Below · long liquidations | 44,192 | 17.4M | -3.66% |
| Below · long liquidations | 43,945 | 12.6M | -4.20% |
| Below · long liquidations | 43,616 | 25.9M | -4.92% |
| Below · long liquidations | 43,164 | 11.2M | -5.90% |

### Market overview

- Open liquidation levels (total): **$417,9M**
- Longs (below price): **$294,3M · 70%**
- Shorts (above price): **$123,6M · 30%**
- **Liquidated in 24h: $42,3M** · of which longs / shorts: **$10,5M / $31,8M**
- Largest single level: **$41,3M** (el panel no expone su precio → `null`, sin anomalía)
- Price step / column period: 41,09 / 5m

**Verificaciones:** longs + shorts = 294,3 + 123,6 = $417,9M = total ✓. Longs% = 294,3 / 417,9 = 70,4% vs 70% declarado ✓. Liquidated 24h: 10,5 + 31,8 = $42,3M = total ✓.

**Derivado:** `liqmap_ratio_cercania` = 2,23 / 1,71 = **1,30**. Mayor a 1: el premio está más cerca que el riesgo.

## C3 · Top Liquidation Events

- URL: https://www.coinglass.com/pro/futures/liquidation-events
- Captura: 2026-12-17T22:17:40 UTC
- La tabla trae 53 filas (no 50).

| # | Fecha | Liquidaciones | Long | Short | Liq.Traders | Amplitud BTC (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 50 | 2021-03-30 | **$1.14B** | $843.07M | $293.42M | 173.46K | 5.1 | - |

**Piso del registro:** $1,14B. El total de 24 h de hoy ($477,70M) **no lo supera**: `liq_24h_entra_top50: false`.

## C4 · Liquidation Levels

- URL: https://www.coinglass.com/liquidation-levels/BTC
- Captura: 2026-12-17T22:18:00 UTC
- Vista por defecto: **Binance BTCUSDT · 3D · 1m** · Last price 45.927,0 (+4,23% 24h)

### Zonas imán más cercanas

- **Nearest short magnet zone:** 46.559,5 – 46.728,8 · **+1,58%** · Strength **361**
- **Nearest long magnet zone:** 44.471,7 – 44.669,2 · **−2,94%** · Strength **286**

### CLLD · Cumulative Liquidation Levels Delta

- Valor: **−98** · ▼ Bearish turn · **12-16 19:33 (hora del sitio, UTC-3) = 2026-12-16T22:33 UTC** · "More short levels · 1h change −6"
- Giros recientes: ▼ Bearish 12-16 19:33 · ▲ Bullish 12-16 15:17 · ▼ Bearish 12-16 07:16 · ▲ Bullish 12-15 01:07 (horas del sitio) · Bullish turns 2 · Bearish turns 2
- Frase del sitio, transcrita: "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." **El giro del CLLD no es señal.**

### Niveles clave ±2% (ordenados por fuerza)

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 46,855.8 | +2.02% | Low leverage | 60.1 |
| Short | 46,686.5 | +1.65% | Mid leverage | 99.5 |
| Short | 46,658.3 | +1.59% | Mid leverage | 75.7 |
| Short | 46,630.1 | +1.53% | High leverage | 66.2 |
| Short | 46,601.9 | +1.47% | Mid leverage | 57.8 |
| *Last price 45,927.0* | | | | |
| Long | 45,614.4 | -0.68% | High leverage | 15.1 |
| Long | 45,360.5 | -1.23% | Mid leverage | 16.1 |
| Long | 45,219.4 | -1.54% | High leverage | 22.3 |
| Long | 45,050.1 | -1.91% | High leverage | 51.9 |
| Long | 45,021.9 | -1.97% | High leverage | 36.1 |

### Strength by distance (cubre sólo hasta ±10%)

Shorts **924** · Longs **2.385**

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 7 | 74 |
| 1–2% | 553 | 218 |
| 2–3% | 208 | 495 |
| 3–5% | 157 | 403 |
| 5–10% | 0 | 1,195 |

Verificación: shorts 7+553+208+157+0 = 925 ≈ 924 ✓ · longs 74+218+495+403+1.195 = 2.385 ✓

### By leverage tier (cuenta todos los niveles)

Shorts **924** · Longs **2.419** · Total **3.343**

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 139 | 928 |
| Mid leverage | 510 | 1,229 |
| Low leverage | 274 | 262 |

Verificación: shorts 139+510+274 = 923 ≈ 924 ✓ · longs 928+1.229+262 = 2.419 ✓. **Que los totales de "Strength by distance" (2.385 longs) y "By leverage tier" (2.419 longs) no coincidan es esperable: tienen alcances distintos. No es anomalía.**

### Magnet zones · top 3 por lado dentro de ±10%

**Shorts get liquidated:** 1) 46.559,5 – 46.728,8 · +1,58% · 361 · width 0,37% — 2) 46.813,5 – 47.011,0 · +2,11% · 182 · width 0,43% — 3) 47.011,0 – 47.208,5 · +2,55% · 96 · width 0,43%

**Longs get liquidated:** 1) 44.471,7 – 44.669,2 · −2,94% · 286 · width 0,43% — 2) 42.101,8 – 42.299,3 · −8,13% · 267 · width 0,43% — 3) 44.020,3 – 44.471,7 · −3,65% · 254 · width 0,98%

### Near-field balance (±3%)

Longs **50% · 752** · Shorts **50% · 767** · "Balanced: neither side adds much fuel to a move" · **short share −26 pts vs 24h ago**

Ninguna sección de este archivo recomienda operaciones, precios objetivo, entradas ni salidas.
