---
schema: 3
doc: liquidaciones
fecha: 2026-12-11
captura_utc_inicio: 2026-12-11T21:44:14Z
captura_utc_fin: 2026-12-11T21:46:01Z
btc_precio: 46672.6
viewport: 1600x1200
liq_1h_total: 3720000
liq_4h_total: 13780000
liq_4h_long: 7210000
liq_4h_short: 6570000
liq_12h_total: 172920000
liq_24h_total: 373490000
liq_24h_long: 264030000
liq_24h_short: 109460000
liq_24h_long_pct: 70.7
liq_1h_share_24h: 1.00
liq_btc_24h: 156400000
liq_eth_24h: 53450000
liq_acciones_tokenizadas_24h: 22012620
liq_metales_24h: 8677410
liq_traders_24h: 108080
liq_orden_mayor_usd: 3760000
liq_orden_mayor_venue: Binance
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 46766.79
liq_exchange_mayor_cuota: 44.5
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1"
liqmap_total_abierto: 454100000
liqmap_longs_abajo: 171000000
liqmap_longs_pct: 38
liqmap_shorts_arriba: 283100000
liqmap_shorts_pct: 62
liqmap_nivel_mayor_usd: 28000000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: 54400000
liqmap_liquidado_24h_longs: 40300000
liqmap_liquidado_24h_shorts: 14000000
liqmap_primer_arriba_dist_pct: 0.74
liqmap_primer_abajo_dist_pct: -1.32
liqmap_ratio_cercania: 1.78
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "47048.3-47377.0"
liqlevels_iman_short_dist_pct: 1.16
liqlevels_iman_short_fuerza: 257
liqlevels_iman_long_rango: "45273.6-45667.9"
liqlevels_iman_long_dist_pct: -2.55
liqlevels_iman_long_fuerza: 245
liqlevels_campo_cercano_longs_pct: 31
liqlevels_campo_cercano_short_cambio_24h_pts: 36
liqlevels_fuerza_shorts_total: 2419
liqlevels_fuerza_longs_total: 515
liqlevels_fuerza_shorts_total_tier: 2974
liqlevels_fuerza_longs_total_tier: 515
liqlevels_clld: -226
liqlevels_clld_ultimo_giro: 2026-12-10T13:07Z
anomalias:
  - "liqmap_nivel_mayor_precio va null: el panel de C2 expone el tamano del nivel individual mayor (28.0M) pero no su precio."
  - "liq_acciones_tokenizadas_24h = 22012620 es una SUMA PARCIAL: incluye NVDA (2.98957M), SOXL (11.53M), SNDK (4.71M), SKHYNIX (1.01546M) y MU (1.76759M). Los simbolos espejo XYZ:NVDA, XYZ:SOXL, XYZ:GOOGL, XYZ:SP500, XYZ:ANT y XYZ:CL aparecen en el heatmap de C1 sin monto visible y no estan en las paginas 1-2 de la tabla por activo, por lo que quedan afuera."
  - "El bloque 'Top 10 Liquidation Events' de C1 viene vacio (sin filas); se usa C3 para el registro historico, como indica el metodo."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass — Liquidaciones (Bloque C)

**Fecha:** 2026-12-11 · **Hora local de inicio:** 18:44 (UTC-3) · **Ventana UTC:** 21:44:14 – 21:46:01
**Método:** extracción por JavaScript sobre el DOM, viewport 1600x1200. Sesión de CoinGlass iniciada (habilita "Liquidated in 24h" en C2).
**Anomalías:** 3 (ver frontmatter). Precio del nivel mayor de C2 no expuesto; suma de acciones tokenizadas parcial; Top 10 de C1 vacío.

## Síntesis de liquidaciones

- **24 h: $373,49M liquidados, 70,7% largos ($264,03M contra $109,46M)** y **108.080 traders** barridos. Es una purga de largos, consistente con el precio cayendo −1,6% y el retail largo 2:1 (bloque A).
- **La purga se está apagando, no acelerando:** `liq_1h_share_24h = 1,00` contra un reparto uniforme de 4,17. La última hora aportó $3,72M y, por primera vez en las ventanas cortas, con **mayoría de shorts** ($2,15M contra $1,57M). En 4 h el reparto ya está casi parejo (52,3% largos).
- El grueso del daño ocurrió entre 12 h y 24 h atrás: los $172,92M de la ventana de 12 h son el 46% del total de 24 h, y la de 4 h apenas el 3,7%.
- **Concentración por activo:** BTC $156,40M (41,9% del total) y ETH $53,45M (14,3%). Las **acciones tokenizadas y semis sumaron al menos $22,0M** (SOXL $11,53M es el tercer activo más liquidado del mercado, por encima de SOL) y los **metales $8,68M** (XAU $6,22M + XAG $2,46M).
- El mapa de liquidación de C2 está **inclinado a los shorts: 62% del interés abierto en niveles está arriba del precio ($283,1M contra $171,0M)**, pero **el primer nivel en contra del largo está más lejos que el primero a favor**: `liqmap_ratio_cercania = 1,78` (−1,32% abajo contra +0,74% arriba). El premio está más cerca que el riesgo para un largo.
- C4 confirma y amplía la asimetría: dentro de ±3% el campo cercano está **69% shorts contra 31% longs**, y el share de shorts **subió 36 puntos en 24 h**. El imán short más cercano está a +1,16% (fuerza 257) y el imán long a −2,55% (fuerza 245).
- El CLLD está en **−226 con giro bajista el 2026-12-10 13:07 UTC** (más niveles short, cambio +19 en 1 h). El sitio aclara que sus giros "aciertan más o menos la mitad de las veces": **el giro del CLLD no es señal**.
- La jornada no entra en el registro histórico: el piso del top 50 de todos los tiempos es **$1,14B** (2021-03-30) y hoy fueron $373,49M, un tercio de eso.

## C1 · Liquidaciones
`https://www.coinglass.com/liquidations` · captura 21:44:14 UTC

### Totales por ventana

| Ventana | Total | Long | Short | Verificación |
|---|---|---|---|---|
| 1h Rekt | $3.72M | $1.57M | $2.15M | 1.57+2.15=3.72 ✓ |
| 4h Rekt | $13.78M | $7.21M | $6.57M | 7.21+6.57=13.78 ✓ |
| 12h Rekt | $172.92M | $100.51M | $72.41M | 100.51+72.41=172.92 ✓ |
| 24h Rekt | $373.49M | $264.03M | $109.46M | 264.03+109.46=373.49 ✓ |

**Derivado:** `liq_1h_share_24h` = 3,72 / 373,49 × 100 = **1,00**. Reparto uniforme = 4,17 → por debajo: la purga se está apagando.

**Reparto 24h:** Long 70,7% · Short 29,3% (verificación: 264,03/373,49 = 70,69% ✓)
**Largest exchange share (24h):** Binance 44,5%
**Largest observed order · 24h:** $3,76M — Binance · BTCUSDT · Long · $46.766,79

Frase del sitio: "in the past 24 hours, 108.080 traders liquidated. Total liquidations were $373.49M. The largest observed liquidation order was on Binance - BTCUSDT, valued at $3.76M."

### Heatmap por activo (24h)

BTC $156,40M (Long 71,1%) · ETH $53,45M (Long 71,1%) · Other $32,55M (Long 74,5%) · SOL $17,24M · SOXL $11,53M · ZEC $10,03M · AT $6,40M · XAU $6,22M · HYPE $5,40M · SNDK $4,71M · BTW $4,66M · XRP $4,31M

Resto del heatmap sin monto visible: NVDA, BZ, CL, POWER, XYZ:XYZ100, XYZ:CL, XAG, MINIMAX, NEAR, SOXS, WOO, RIVER, FIGHT, EVAA, DOGE, MU, EDEN, XYZ:NVDA, LTC, XYZ:BRENTOIL, BNB, XYZ:SOXL, 1000PEPE, STRK, KORU, SPCX, SKHYNIX, XYZ:SP500, SNXX, ENA, UNI, PEPE, XYZ:GOOGL, GOOGL, SUI, UMA, XYZ:ANT, ANT.

**Verificación BTC long%:** del detalle por activo, BTC 24h = $111,22M long + $45,18M short = $156,40M; long% = 111,22/156,40 = **71,11%** = 71,1% del heatmap ✓.

### Exchange Liquidations (ventana por defecto del panel: 4h)

| Exchange | Liquidaciones | Long | Short | Market share | Long/Short |
|---|---|---|---|---|---|
| All | $13.78M | $7.21M | $6.57M | 100.0% | 52.3% Long |
| Binance | $6.87M | $3.37M | $3.50M | 49.8% | 51.0% Short |
| OKX | $1.75M | $934.06K | $817.89K | 12.7% | 53.3% Long |
| Bybit | $1.69M | $1.08M | $617.28K | 12.3% | 63.5% Long |
| Bitget | $1.07M | $575.45K | $497.17K | 7.8% | 53.6% Long |
| Gate | $944.03K | $561.40K | $382.62K | 6.8% | 59.5% Long |
| Hyperliquid | $862.25K | $399.49K | $462.76K | 6.3% | 53.7% Short |
| HTX | $490.72K | $245.36K | $245.36K | 3.6% | 50.0% Long |
| Aster | $79.95K | $39.17K | $40.78K | 0.6% | 51.0% Short |
| Lighter | $20.19K | $15.60K | $4.59K | 0.1% | 77.3% Long |
| Bitfinex | $646.25 | $646.25 | $0 | 0.0% | 100.0% Long |

*El `liq_exchange_mayor_cuota` del frontmatter (44,5%) es el de la ventana de 24 h del panel "Largest exchange share", no el 49,8% de esta tabla de 4 h.*

### Tabla por activo y ventana — página 1

| # | Activo | Precio | 24h% | 1h L | 1h S | 4h L | 4h S | 12h L | 12h S | 24h L | 24h S |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $46672.6 | -1.52% | $592.33K | $821.95K | $2.45M | $1.46M | $40.76M | $33.40M | $111.22M | $45.18M |
| 2 | ETH | $1442.4 | -1.17% | $484.71K | $241.93K | $1.29M | $806.39K | $18.39M | $10.04M | $38.05M | $15.43M |
| 3 | SOL | $56.7 | -3.52% | $508.59 | $18.84K | $384.62K | $74.68K | $4.32M | $1.83M | $15.03M | $2.21M |
| 4 | HYPE | $59.272 | -2.19% | $0 | $27.80K | $23.53K | $58.54K | $2.41M | $111.34K | $5.24M | $155.05K |
| 5 | XAU | $3734.54 | +1.25% | $0 | $15.91K | $0 | $157.30K | $692.19K | $629.44K | $4.25M | $1.97M |
| 6 | ZEC | $710.29 | -6.33% | $3.34K | $69.95K | $147.41K | $211.42K | $3.46M | $455.25K | $9.30M | $727.69K |
| 7 | ANT | $121.36 | +5.09% | $49.29 | $19.34K | $8.51K | $121.93K | $46.05K | $380.30K | $192.15K | $392.02K |
| 8 | NVDA | $128.15 | +2.05% | $1.95K | $0 | $3.28K | $42.14K | $387.10K | $438.37K | $2.48M | $509.57K |
| 9 | XRP | $0.7715 | -2.11% | $11.74K | $15.14K | $48.17K | $19.45K | $1.61M | $227.45K | $3.86M | $454.14K |
| 10 | BNB | $443.83 | +0.22% | $0.44 | $0 | $195.22 | $10.90K | $744.00K | $264.85K | $1.23M | $270.44K |
| 11 | SOXL | $34.08 | +11.48% | $28.04K | $57.79K | $203.19K | $628.79K | $1.80M | $4.37M | $6.72M | $4.81M |
| 12 | SPCX | $144.09 | +4.40% | $1.02K | $353.83K | $1.24K | $354.04K | $129.77K | $609.71K | $352.16K | $666.31K |
| 13 | NEAR | $2.549 | -3.30% | $2.30K | $2.00K | $12.52K | $3.92K | $769.53K | $57.43K | $1.95M | $87.16K |
| 14 | GOOGL | $269.98 | -0.60% | $0 | $8.11 | $0 | $8.11 | $289.66K | $1.59K | $700.17K | $1.65K |
| 15 | DOGE | $0.04711 | -0.78% | $47.05 | $421.79 | $999.20 | $9.00K | $803.60K | $38.14K | $1.54M | $242.01K |
| 16 | XAUT | $3707.8 | +1.01% | $0 | $119.53 | $0 | $119.53 | $8.42K | $11.31K | $327.95K | $17.84K |
| 17 | MU | $760.69 | +7.55% | $0 | $58.52K | $3.50K | $78.95K | $244.00K | $1.05M | $627.59K | $1.14M |
| 18 | SP500 | $7079.8 | +0.60% | $445.59 | $0 | $445.59 | $0 | $445.59 | $0 | $445.59 | $0 |
| 19 | XYZ100 | $26312 | +1.63% | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| 20 | CL | $76.32 | -5.64% | $33.67K | $0 | $51.22K | $7.65K | $2.00M | $42.57K | $2.77M | $43.87K |

### Tabla por activo y ventana — página 2 (para acciones tokenizadas y metales)

| # | Activo | Precio | 24h% | 24h L | 24h S |
|---|---|---|---|---|---|
| 21 | XAG | $43.89 | +1.27% | $2.11M | $347.41K |
| 22 | SNDK | $85.84 | +1.12% | $3.26M | $1.45M |
| 23 | LTC | $38.75 | +8.15% | $471.17K | $1.18M |
| 24 | BTW | $4.3634 | +75.08% | $306.69K | $4.35M |
| 25 | SKHYNIX | $918.22 | +0.15% | $936.55K | $78.91K |
| 26 | QQQ | $641.85 | +1.74% | $63.08K | $38.98K |
| 27 | SUI | $0.5761 | -0.54% | $615.89K | $59.21K |
| 28 | LINK | $7.163 | -0.65% | $531.66K | $10.38K |
| 29 | ADA | $0.1253 | +0.00% | $407.50K | $78.95K |
| 30 | AAPL | $339.48 | -0.61% | $43.47K | $456.29 |
| 31 | UNI | $3.747 | -0.05% | $803.84K | $38.51K |
| 32 | TRX | $0.26824 | -0.34% | $66.44K | $5.38K |
| 33 | ENA | $0.09606 | +0.93% | $782.93K | $101.35K |
| 34 | CRCL | $44.5 | -2.37% | $66.91K | $175.33 |
| 35 | SKHY | $129.05 | +3.56% | $413.49K | $65.22K |
| 36 | AAVE | $88.33 | -3.21% | $232.55K | $99.68K |
| 37 | ASTER | $0.3898 | -1.74% | $101.75K | $4.26K |
| 38 | PAXG | $3705.42 | +1.03% | $25.71K | $7.41K |
| 39 | BZ | $82.88 | -5.84% | $2.89M | $29.60K |
| 40 | GOLD | $3729.7 | +1.29% | $0 | $0 |

**Cálculo de derivados por grupo (24 h, long + short):**
- `liq_acciones_tokenizadas_24h` = NVDA 2,98957M + SOXL 11,53M + SNDK 4,71M + SKHYNIX 1,01546M + MU 1,76759M = **$22,01262M** (suma parcial; los símbolos XYZ:* quedan afuera por falta de monto).
- `liq_metales_24h` = XAU 6,22M (4,25+1,97) + XAG 2,45741M (2,11+0,34741) = **$8,67741M**.

**Live Liquidations (30m):** $328,59K · 90 órdenes · ↓ −$48,78K desde la apertura · Updated 18:44:03 (sitio, UTC-3) = 21:44:03 UTC. "30 minutes of data · May be below the market total".

## C2 · Liquidation Heatmap por precio
`https://www.coinglass.com/LiquidationHeatMap/BTC` · captura 21:45:14 UTC
**Model 1 · BTCUSDT · Binance · Range 24 hour · Updated 18:45 (sitio, UTC-3) = 21:45 UTC**

### Key liquidation levels (desde el precio)

Arriba · liquidaciones de shorts:

| Precio | Tamaño | Distancia |
|---|---|---|
| 47,526 | 23.7M | +1.90% |
| 47,372 | 17.2M | +1.57% |
| 47,218 | 18.9M | +1.24% |
| 46,987 | 17.6M | +0.74% |

Abajo · liquidaciones de longs:

| Precio | Tamaño | Distancia |
|---|---|---|
| 46,026 | 17.6M | -1.32% |
| 45,757 | 15.7M | -1.90% |
| 45,565 | 8.8M | -2.31% |
| 45,449 | 14.0M | -2.56% |

### Market overview

- **Open liquidation levels (total): $454,1M**
- **Longs (below price): $171,0M — 38%**
- **Shorts (above price): $283,1M — 62%**
- **Liquidated in 24h: $54,4M** — longs / shorts: **$40,3M / $14,0M** (requiere sesión iniciada; disponible)
- **Largest single level: $28,0M** (el panel no expone su precio → `liqmap_nivel_mayor_precio` null)
- Price step / column period: 38,45 / 5m

**Verificaciones:** longs $171,0M + shorts $283,1M = $454,1M = total ✓. Liquidado 24 h: 40,3 + 14,0 = 54,3 vs 54,4 declarado ✓ (0,2%).

**Derivado:** `liqmap_ratio_cercania` = distancia del primer nivel en contra del largo (abajo, 1,32%) / distancia del primer nivel a favor (arriba, 0,74%) = **1,78**. Mayor a 1: el premio está más cerca que el riesgo.

*Nota de alcance: los $54,4M de "Liquidated in 24h" son solo BTCUSDT en Binance; los $156,40M de C1 son todos los pares de BTC en todos los venues. No es una divergencia.*

## C3 · Top Liquidation Events
`https://www.coinglass.com/pro/futures/liquidation-events` · captura 21:45:37 UTC

| Rank | Fecha | Liquidaciones | Long | Short | Liq.Traders | Amplitud BTC | Evento |
|---|---|---|---|---|---|---|---|
| 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| **50** | **2021-03-30** | **$1.14B** | $843.07M | $293.42M | 173.46K | 5.1 | — |

`liq_top50_piso` = $1,14B. El total de 24 h de hoy ($373,49M) **no** lo supera → `liq_24h_entra_top50 = false`.

## C4 · Liquidation Levels
`https://www.coinglass.com/liquidation-levels/BTC` · captura 21:46:01 UTC
**Binance · BTCUSDT · vista por defecto 3D · 1m · Last price 46.675,4 (−1,30% 24h)**

- **Nearest short magnet zone:** 47.048,3 – 47.377,0 · **+1,16%** · Strength **257**
- **Nearest long magnet zone:** 45.273,6 – 45.667,9 · **−2,55%** · Strength **245**
- **CLLD (Cumulative Liquidation Levels Delta): −226** · ▼ Bearish turn **12-10 10:07 (sitio, UTC-3) = 2026-12-10T13:07 UTC** · "More short levels · 1h change +19"

### Key liquidation levels (±2%, ordenados por fuerza)

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 47,590.6 | +1.96% | Mid leverage | 44.0 |
| Short | 47,426.3 | +1.61% | High leverage | 39.5 |
| Short | 47,294.8 | +1.33% | Mid leverage | 41.8 |
| Short | 47,229.1 | +1.19% | Mid leverage | 41.7 |
| Short | 47,163.4 | +1.05% | High leverage | 40.3 |
| *Last price 46,675.4* | | | | |
| Long | 46,308.8 | -0.79% | High leverage | 14.7 |
| Long | 46,078.8 | -1.28% | High leverage | 17.6 |
| Long | 46,045.9 | -1.35% | Mid leverage | 13.2 |
| Long | 46,013.0 | -1.42% | High leverage | 26.4 |
| Long | 45,783.0 | -1.91% | High leverage | 11.5 |

### Strength by distance (solo hasta ±10%)

**Shorts 2.419 · Longs 515**

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 68 | 32 |
| 1–2% | 464 | 118 |
| 2–3% | 402 | 257 |
| 3–5% | 394 | 108 |
| 5–10% | 1,092 | 0 |

**Verificación:** 68+464+402+394+1092 = 2.420 vs 2.419 declarado ✓; 32+118+257+108+0 = 515 ✓.

### By leverage tier (cuenta todos los niveles)

**Shorts 2.974 · Longs 515 · Total 3.490**

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 1,091 | 174 |
| Mid leverage | 1,688 | 290 |
| Low leverage | 195 | 51 |

**Verificación:** 1091+1688+195 = 2.974 ✓; 174+290+51 = 515 ✓; total 3.489 vs 3.490 ✓.
*Que los totales de "Strength by distance" (2.419 shorts) y "By leverage tier" (2.974 shorts) no coincidan es esperable: alcances distintos (±10% contra todos los niveles). **No es anomalía.***

### Magnet zones (top 3 por lado, dentro de ±10%)

Shorts se liquidan:

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 47,377.0 – 47,968.6 | +2.15% | 566 | 1.27% |
| 2 | 48,921.7 – 49,349.0 | +5.29% | 276 | 0.92% |
| 3 | 47,048.3 – 47,377.0 | +1.16% | 257 | 0.70% |

Longs se liquidan:

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 45,273.6 – 45,667.9 | -2.55% | 245 | 0.84% |
| 2 | — | — | No significant zone on this side | — |
| 3 | — | — | No significant zone on this side | — |

### Near-field balance (±3% del precio)

- **Longs 31% · 407** · **Shorts 69% · 925**
- Texto del sitio: "Heavier on shorts: an up-move would be amplified by short liquidations · **short share +36 pts vs 24h ago**"

### CLLD history — giros recientes

▼ Bearish turn 12-10 10:07 · ▲ Bullish turn 12-09 16:23 · ▼ Bearish turn 12-09 11:54 · ▲ Bullish turn 12-09 00:26 (horas del sitio, UTC-3; sumar 3 h para UTC). Bullish turns 2 · Bearish turns 2.

**Frase del sitio, transcripta:** "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." **El giro del CLLD no es señal.**
