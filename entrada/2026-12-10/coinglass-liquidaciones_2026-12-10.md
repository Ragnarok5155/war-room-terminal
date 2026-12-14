---
schema: 3
doc: liquidaciones
fecha: 2026-12-10
captura_utc_inicio: 2026-12-10T21:42
captura_utc_fin: 2026-12-10T21:44
btc_precio: 47391.3
viewport: 1600x1200
liq_1h_total: 13620000
liq_4h_total: 39030000
liq_4h_long: 33480000
liq_4h_short: 5550000
liq_12h_total: 174720000
liq_24h_total: 360410000
liq_24h_long: 260400000
liq_24h_short: 100010000
liq_24h_long_pct: 72.25
liq_1h_share_24h: 3.78
liq_btc_24h: 201530000
liq_eth_24h: 47270000
liq_acciones_tokenizadas_24h: 37888270
liq_metales_24h: null
liq_traders_24h: 86513
liq_orden_mayor_usd: 7260000
liq_orden_mayor_venue: OKX
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 48404.50
liq_exchange_mayor_cuota: 35.2
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: Model 1
liqmap_total_abierto: 620600000
liqmap_longs_abajo: 194500000
liqmap_longs_pct: 31
liqmap_shorts_arriba: 426200000
liqmap_shorts_pct: 69
liqmap_nivel_mayor_usd: 29000000
liqmap_nivel_mayor_precio: 47127
liqmap_liquidado_24h: 48600000
liqmap_liquidado_24h_longs: 29800000
liqmap_liquidado_24h_shorts: 18800000
liqmap_primer_arriba_dist_pct: 0.90
liqmap_primer_abajo_dist_pct: 0.47
liqmap_ratio_cercania: 0.52
liqlevels_vista: 3D / 1m
liqlevels_iman_short_rango: 48938.9-49385.8
liqlevels_iman_short_dist_pct: 3.83
liqlevels_iman_short_fuerza: 298
liqlevels_iman_long_rango: 46832.5-47151.7
liqlevels_iman_long_dist_pct: -0.70
liqlevels_iman_long_fuerza: 341
liqlevels_campo_cercano_longs_pct: 73
liqlevels_campo_cercano_short_cambio_24h_pts: -40
liqlevels_fuerza_shorts_total: 2119
liqlevels_fuerza_longs_total: 1419
liqlevels_fuerza_shorts_total_tier: 2255
liqlevels_fuerza_longs_total_tier: 1419
liqlevels_clld: -223
liqlevels_clld_ultimo_giro: 2026-12-09T19:23
anomalias:
  - "C1: liq_metales_24h en null — XAU es legible ($6,69M total 24h) pero XAG aparece en el heatmap sin cifra y no entra en el top 20 de la tabla por activo; no se rellena"
  - "C1: liq_acciones_tokenizadas_24h es PARCIAL — suma NVDA, SOXL, SNDK, SKHYNIX, MU, XYZ:NVDA y XYZ:SP500; otros XYZ:* (XYZ:SOXL, XYZ:XYZ100, XYZ:GOOGL, XYZ:SILVER, XYZ:BE, XYZ:SNXX, XYZ:ANT) figuran en el heatmap sin cifra"
  - "C1: la tabla Exchange Liquidations abre en ventana 4h (no 24h); se transcribe la de 4h y liq_exchange_mayor_cuota se toma del panel 'Largest exchange share' de 24h"
  - "C1: el bloque 'Top 10 Liquidation Events' viene vacio ('No matching data'), como esperado por el metodo"
# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D media ~150 dias);
# cvd_15m_* ahora tiene ventana explicita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*,
# muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport;
# oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct
# y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter estan en UTC
# (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Liquidaciones · 2026-12-10

- **Hora local de captura (UTC-3):** 18:42 – 18:44
- **Ventana UTC:** 2026-12-10T21:42 / 2026-12-10T21:44
- **Metodo:** extraccion por JavaScript sobre el DOM, viewport 1600x1200, sesion de CoinGlass iniciada (el campo "Liquidated in 24h" de C2 esta disponible).
- **Anomalias:** 4 (ver frontmatter).

## Sintesis de liquidaciones

- **$360,41M liquidados en 24 h, 72,2% largos ($260,40M contra $100,01M), 86.513 traders.** Es una purga de largos, no una pelea de dos lados.
- **La purga se esta apagando.** `liq_1h_share_24h` = **3,78** frente a 4,17 de reparto uniforme: la ultima hora aporta menos que su proporcion. La ventana de 1 h es $13,62M con 94,3% largos; la de 4 h, $39,03M con 85,8% largos. El grueso del daño ya ocurrio en las 12 h previas ($174,72M).
- **El dia de hoy no entra en el registro historico:** el piso del top 50 de eventos (C3) es **$1,14B** y hoy va por $360,41M, menos de un tercio.
- **El mapa esta inclinado a los shorts arriba y el imán esta abajo.** Niveles abiertos: **$620,6M, de los cuales 69% son shorts por encima del precio y 31% longs por debajo**. Pero el primer nivel en contra del largo esta a **−0,47%** y el primero a favor a **+0,90%**: `liqmap_ratio_cercania` = **0,52**, es decir el riesgo esta mas cerca que el premio para quien esta largo.
- **C4 confirma y afina:** la zona imán mas cercana de longs esta a **−0,70% (46.832,5–47.151,7, fuerza 341)** y la de shorts a **+3,83% (48.938,9–49.385,8, fuerza 298)**. El campo cercano ±3% esta **73% cargado de longs (1.161 contra 435)** y la cuota de shorts cayo **40 puntos en 24 h**. Un movimiento a la baja se amplifica; uno al alza no tiene combustible cerca.
- La zona imán de longs mas fuerte de todas esta a **−1,61% (46.353,8–46.832,5, fuerza 580)**: el doble de fuerza que cualquier zona de shorts del mapa.
- **Acciones tokenizadas y semis son el segundo frente:** SOXL $14,41M en 24 h (71,1% largos), NVDA $10,84M, SNDK $5,51M, MU $2,47M, SKHYNIX $0,81M. El total parcial de acciones tokenizadas llega a **$37,89M**, mas que ETH ($47,27M) no, pero del mismo orden.
- La orden mayor observada fue **$7,26M en OKX, BTC-USDT-SWAP, lado largo, a $48.404,50**. El exchange con mas cuota en 24 h es **Binance (35,2%)**.

## C1 · Liquidaciones

- **URL:** https://www.coinglass.com/liquidations
- **Captura:** 2026-12-10T21:42 UTC

### Totales por ventana

| Ventana | Total | Long | Short | Long % |
|---|---|---|---|---|
| 1h | $13,62M | $12,84M | $783,50K | 94,25% |
| 4h | $39,03M | $33,48M | $5,55M | 85,78% |
| 12h | $174,72M | $109,81M | $64,91M | 62,85% |
| **24h** | **$360,41M** | **$260,40M** | **$100,01M** | **72,25%** |

**Verificaciones:** en las cuatro ventanas long + short = total (1h 13,6235 ≈ 13,62; 4h 39,03; 12h 174,72; 24h 360,41). ✔
**Derivado:** `liq_1h_share_24h` = 13,62 / 360,41 × 100 = **3,78** (reparto uniforme = 4,17 → por debajo: la purga se esta apagando).

### Heatmap por activo (24h)

| Activo | Liq 24h | Sesgo |
|---|---|---|
| BTC | $201,53M | Long 76,7% |
| ETH | $47,27M | Long 65,6% |
| Other | $20,80M | — |
| SOXL | $14,41M | Long 71,1% |
| NVDA | $10,84M | — |
| SOL | $8,86M | — |
| XAU | $6,69M | — |
| ZEC | $6,40M | — |
| SNDK | $5,51M | — |
| XYZ:NVDA | $4,88M | — |
| IOTX | $3,92M | — |
| XYZ:SP500 | $3,87M | — |
| EDEN | $3,02M | — |

Sin cifra en el heatmap (orden descendente desde $3,02M): ANT, MU, UMA, XAG, POWER, XRP, XYZ:SOXL, XYZ:XYZ100, STRK, NEAR, SOXS, HYPE, DOGE, SNXX, IO:NVDA, KORU, ZETA, SKHYNIX, SHELL, XYZ:GOOGL, XYZ:SILVER, ENA, ALLO, QQQ, XYZ:BE, BNB, LINK, BTW, FIGHT, XYZ:SNXX, TQQQ, 1000PEPE, PONS, XYZ:ANT, ANTHROPIC, SAMSUNG, SPCX.

**Verificacion BTC long%:** $154,50M / $201,53M = **76,66%** ≈ 76,7% declarado. ✔

### Frase del sitio y orden mayor

> "According to CoinGlass, in the past 24 hours, 86.513 traders liquidated. Total liquidations were $360.41M. The largest observed liquidation order was on OKX - BTC-USDT-SWAP, valued at $7.26M."

- 24h liquidation breakdown: **Long 72,2% · Short 27,8%**
- **Largest exchange share: Binance 35,2%** (ventana 24h)
- **Largest observed order · 24h: $7,26M — OKX · BTC-USDT-SWAP · Long · $48.404,50**

### Exchange Liquidations (ventana 4h, la que trae la pagina por defecto)

| Exchange | Liquidaciones | Long | Short | Cuota | Long/Short |
|---|---|---|---|---|---|
| All | $39,03M | $33,48M | $5,55M | 100,0% | 85,8% Long |
| Binance | $15,07M | $12,84M | $2,23M | 38,6% | 85,2% Long |
| OKX | $7,62M | $6,61M | $1,01M | 19,5% | 86,7% Long |
| Hyperliquid | $6,01M | $5,74M | $273,95K | 15,4% | 95,4% Long |
| Gate | $4,77M | $4,39M | $370,36K | 12,2% | 92,2% Long |
| Bybit | $3,07M | $1,86M | $1,21M | 7,9% | 60,5% Long |
| Bitget | $1,61M | $1,35M | $258,68K | 4,1% | 83,9% Long |
| Aster | $559,23K | $518,80K | $40,43K | 1,4% | 92,8% Long |
| HTX | $276,71K | $138,36K | $138,36K | 0,7% | 50,0% Long |
| Lighter | $43,71K | $37,39K | $6,32K | 0,1% | 85,5% Long |
| Bitfinex | $0 | — | — | 0,0% | — |

Suma de cuotas = 100,0%. ✔

### Tabla por activo y ventana (top 20)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47.391,3 | −4,92% | $1,86M | $204,20K | $3,71M | $1,40M | $40,26M | $33,97M | **$154,50M** | **$47,03M** |
| 2 | ETH | $1.459,43 | −2,45% | $1,79M | $32,54K | $4,02M | $1,38M | $15,45M | $12,23M | $31,02M | $16,25M |
| 3 | SOL | $58,8 | −4,67% | $642,70K | $0 | $873,95K | $71,40K | $2,72M | $949,61K | $6,58M | $2,15M |
| 4 | HYPE | $60,619 | −3,12% | $33,29K | $172,73 | $610,24K | $13,07K | $941,15K | $251,36K | $1,08M | $348,72K |
| 5 | ZEC | $757,92 | +0,44% | $227,24K | $1,95K | $291,46K | $407,04K | $1,44M | $1,06M | $2,68M | $3,73M |
| 6 | NVDA | $125,6 | −1,97% | $475,01K | $12,16K | $1,02M | $14,57K | $3,05M | $147,78K | $4,32M | $1,62M |
| 7 | XAU | $3.690,01 | −3,71% | $427,18K | $2,11K | $1,89M | $7,18K | $3,70M | $1,05M | $5,40M | $1,29M |
| 8 | XRP | $0,7881 | −2,72% | $426,55K | $171,93 | $537,22K | $1,98K | $973,37K | $230,94K | $1,44M | $470,47K |
| 9 | ANT | $115,47 | −2,55% | $14,51K | $658,94 | $2,27M | $767,44 | $2,38M | $243,78K | $2,41M | $364,69K |
| 10 | BNB | $442,97 | −2,46% | $13,37K | $71,01 | $16,18K | $226,89 | $180,18K | $17,05K | $481,98K | $25,56K |
| 11 | SOXL | $30,56 | −12,31% | $1,44M | $7,31K | $3,31M | $174,95K | $6,59M | $2,13M | **$10,24M** | **$4,17M** |
| 12 | GOOGL | $271,73 | −3,72% | $14,90K | $0 | $106,16K | $0 | $249,45K | $0 | $262,51K | $2,52K |
| 13 | NEAR | $2,636 | −4,70% | $402,07K | $4,90K | $617,15K | $27,46K | $1,32M | $172,47K | $1,43M | $279,64K |
| 14 | DOGE | $0,04749 | −2,74% | $35,91K | $576,25 | $40,13K | $26,37K | $395,21K | $133,91K | $1,14M | $154,46K |
| 15 | SPCX | $138,09 | +0,55% | $2,43K | $0 | $37,34K | $1,43K | $210,61K | $137,78K | $237,07K | $152,79K |
| 16 | XAUT | $3.671,93 | −3,51% | $24,21K | $0 | $54,23K | $148,85 | $87,56K | $38,72K | $96,54K | $38,94K |
| 17 | SP500 | $7.044,3 | −2,66% | $445,59 | $0 | $445,59 | $0 | $445,59 | $0 | $541,29 | $0 |
| 18 | CL | $80,94 | −0,95% | $20,14K | $1,87K | $21,43K | $1,87K | $101,21K | $31,24K | $159,74K | $33,04K |
| 19 | MU | $707,26 | −3,43% | $489,00K | $10,56K | $749,64K | $17,25K | $1,45M | $512,06K | $1,78M | $690,29K |
| 20 | SKHYNIX | $918,11 | −5,61% | $111,76K | $0 | $208,06K | $9,27 | $267,08K | $25,02K | $735,23K | $72,75K |

**Derivado `liq_acciones_tokenizadas_24h` (PARCIAL):** NVDA 5,94M + SOXL 14,41M + SNDK 5,51M (del heatmap) + SKHYNIX 0,80798M + MU 2,47029M + XYZ:NVDA 4,88M + XYZ:SP500 3,87M = **$37.888.270**. Los demas XYZ:* no publican cifra.
**`liq_metales_24h`:** `null`. XAU suma $6,69M (5,40M long + 1,29M short); XAG no publica cifra en ninguno de los dos paneles. No se rellena.

## C2 · Liquidation Heatmap por precio

- **URL:** https://www.coinglass.com/LiquidationHeatMap/BTC
- **Captura:** 2026-12-10T21:42 UTC
- **Cabecera:** Binance BTCUSDT Liquidation Heatmap · **Model 1** · Pair BTCUSDT · Binance · **Range 24 hour** · Layout Single chart · Updated 18:42 (hora del sitio, UTC-3) = **2026-12-10T21:42 UTC**

### Key liquidation levels

**Arriba · liquidaciones de shorts**

| Precio | Tamaño | Distancia |
|---|---|---|
| 49.826 | $12,4M | +5,23% |
| 49.407 | $11,2M | +4,34% |
| 49.081 | $20,1M | +3,66% |
| 48.895 | $21,1M | +3,26% |
| 48.662 | $20,0M | +2,77% |
| 48.337 | $12,1M | +2,08% |
| 48.057 | $25,1M | +1,49% |
| **47.778** | **$18,7M** | **+0,90%** ← primer nivel arriba |

**Abajo · liquidaciones de largos**

| Precio | Tamaño | Distancia |
|---|---|---|
| **47.127** | **$29,0M** | **−0,47%** ← primer nivel abajo y nivel mayor del mapa |
| 46.801 | $18,7M | −1,16% |
| 46.615 | $9,8M | −1,55% |
| 46.335 | $9,0M | −2,14% |
| 45.684 | $7,1M | −3,52% |

### Market overview

- **Open liquidation levels (total): $620,6M**
- Longs (below price): **$194,5M · 31%**
- Shorts (above price): **$426,2M · 69%**
- **Liquidated in 24h: $48,6M**, de los cuales **longs $29,8M / shorts $18,8M** (BTCUSDT Binance; requiere sesion iniciada, disponible)
- Largest single level: **$29,0M**
- Price step / column period: **46,54 / 5m**

**Verificaciones:** longs $194,5M + shorts $426,2M = $620,7M vs total declarado $620,6M → dentro de redondeo. 31% + 69% = 100%. ✔
**Derivado `liqmap_ratio_cercania`** = distancia del primer nivel en contra del largo (abajo, 0,47%) / distancia del primer nivel a favor (arriba, 0,90%) = **0,52**. Menor a 1: **el riesgo esta mas cerca que el premio** para una posicion larga.

## C3 · Top Liquidation Events

- **URL:** https://www.coinglass.com/pro/futures/liquidation-events
- **Captura:** 2026-12-10T21:43 UTC
- Tabla historica; la pagina lista 53 filas.

| # | Fecha | Liquidaciones | Long | Short | Traders liq. | Amplitud BTC (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19,16B | $16,70B | $2,46B | 1,63M | 17,26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9,94B | $9,03B | $911,75M | 1,03M | 15,33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9,01B | $7,87B | $1,15B | 838,42K | 25,64 | Tesla stance reversal + regulatory tightening |
| **50** | **2021-03-30** | **$1,14B** | $843,07M | $293,42M | 173,46K | 5,1 | — |

**`liq_top50_piso` = $1,14B.** El total de 24 h de hoy ($360,41M) **no supera** el piso → `liq_24h_entra_top50: false`. Por eso no se transcriben mas filas.

## C4 · Liquidation Levels

- **URL:** https://www.coinglass.com/liquidation-levels/BTC
- **Captura:** 2026-12-10T21:43 UTC
- **Vista por defecto: Binance · BTCUSDT · 3D · 1m** (LIVE). Last price 47.342,0 (−5,44% 24h)

### Zonas imán mas cercanas

- **Nearest short magnet zone: 48.938,9 – 49.385,8 · +3,83% · Strength 298**
- **Nearest long magnet zone: 46.832,5 – 47.151,7 · −0,70% · Strength 341**

### CLLD · Cumulative Liquidation Levels Delta

- **CLLD = −223** · **▲ Bullish turn** 12-09 16:23 (hora del sitio, UTC-3) = **2026-12-09T19:23 UTC** · "More short levels · 1h change +4"
- Giros recientes (hora del sitio, UTC-3 → UTC): ▲ Bullish 12-09 16:23 → 2026-12-09T19:23 · ▼ Bearish 12-09 11:54 → 2026-12-09T14:54 · ▲ Bullish 12-08 12:57 → 2026-12-08T15:57 · ▼ Bearish 12-08 02:49 → 2026-12-08T05:49. Totales en la vista: ▲ 2 · ▼ 2.
- Frase del sitio, transcripta: *"CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals."* → **el giro del CLLD no es señal.**

### Key liquidation levels · dentro de ±2%, ordenados por fuerza

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 48.061,3 | +1,52% | High leverage | 31,0 |
| Short | 48.029,4 | +1,45% | High leverage | 25,5 |
| Short | 47.997,4 | +1,38% | High leverage | 20,9 |
| Short | 47.933,6 | +1,25% | High leverage | 15,4 |
| Short | 47.837,9 | +1,05% | High leverage | 33,5 |
| **Last price 47.342,0** | | | | |
| Long | 47.071,9 | −0,57% | High leverage | 52,3 |
| Long | 47.040,0 | −0,64% | High leverage | 61,7 |
| Long | 46.976,1 | −0,77% | High leverage | 51,9 |
| Long | 46.593,2 | −1,58% | Mid leverage | 83,4 |
| Long | 46.497,4 | −1,78% | Mid leverage | 57,5 |

### Strength by distance (alcance ±10%)

**Shorts 2.119 · Longs 1.419**

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 14 | 333 |
| 1–2% | 200 | 565 |
| 2–3% | 221 | 285 |
| 3–5% | 453 | 226 |
| 5–10% | 1.231 | 9 |

### By leverage tier (cuenta todos los niveles)

**Shorts 2.255 · Longs 1.419 · Total 3.674**

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 841 | 461 |
| Mid leverage | 1.227 | 822 |
| Low leverage | 187 | 136 |

Que los totales de "Strength by distance" (2.119 / 1.419) y "By leverage tier" (2.255 / 1.419) no coincidan es **esperable**: el primero cubre solo hasta ±10% y el segundo cuenta todos los niveles. **No es anomalia.**

### Magnet zones · top 3 por lado dentro de ±10%

**Shorts get liquidated**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 48.938,9 – 49.385,8 | +3,83% | 298 | 0,94% |
| 2 | 51.109,2 – 51.300,7 | +8,17% | 276 | 0,40% |
| 3 | 51.460,3 – 51.811,3 | +9,06% | 263 | 0,74% |

**Longs get liquidated**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 46.353,8 – 46.832,5 | −1,61% | **580** | 1,01% |
| 2 | 46.832,5 – 47.151,7 | −0,70% | 341 | 0,67% |
| 3 | 45.683,6 – 45.970,8 | −3,15% | 184 | 0,61% |

### Near-field balance (±3% del precio, 24 h)

- **Longs 73% · 1.161** · **Shorts 27% · 435**
- Lectura del sitio: *"Heavier on longs: a down-move would be amplified by long liquidations · short share −40 pts vs 24h ago"*
- `liqlevels_campo_cercano_short_cambio_24h_pts` = **−40**
