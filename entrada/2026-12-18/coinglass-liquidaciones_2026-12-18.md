---
schema: 4
doc: liquidaciones
fecha: 2026-12-18
captura_utc_inicio: 2026-12-18T21:43:34Z
captura_utc_fin: 2026-12-18T21:44:53Z
btc_precio: 45645
viewport: 1600x1200
liq_1h_total: 34290000
liq_4h_total: 58080000
liq_4h_long: 8370000
liq_4h_short: 49700000
liq_12h_total: 306410000
liq_24h_total: 478120000
liq_24h_long: 230090000
liq_24h_short: 248030000
liq_24h_long_pct: 48.1
liq_1h_share_24h: 7.17
liq_btc_24h: 225450000
liq_eth_24h: 109140000
liq_acciones_tokenizadas_24h: 20052510
liq_metales_24h: 1826440
liq_traders_24h: 84123
liq_orden_mayor_usd: 11900000
liq_orden_mayor_venue: Binance
liq_orden_mayor_lado: Short
liq_orden_mayor_precio: 1505.03
liq_exchange_mayor_cuota: 33.1
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1 · BTCUSDT · Binance · 24 hour"
liqmap_total_abierto: 428700000
liqmap_longs_abajo: 310000000
liqmap_longs_pct: 72
liqmap_shorts_arriba: 118700000
liqmap_shorts_pct: 28
liqmap_nivel_mayor_usd: 30900000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: 54200000
liqmap_liquidado_24h_longs: 21500000
liqmap_liquidado_24h_shorts: 32700000
liqmap_primer_arriba_dist_pct: 0.90
liqmap_primer_abajo_dist_pct: -1.05
liqmap_ratio_cercania: 1.17
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "46079.9-46531.3"
liqlevels_iman_short_dist_pct: 1.23
liqlevels_iman_short_fuerza: 369
liqlevels_iman_long_rango: "43456.1-43653.5"
liqlevels_iman_long_dist_pct: -4.78
liqlevels_iman_long_fuerza: 285
liqlevels_campo_cercano_longs_pct: 31
liqlevels_campo_cercano_short_cambio_24h_pts: 26
liqlevels_fuerza_shorts_total: 1198
liqlevels_fuerza_longs_total: 2508
liqlevels_fuerza_shorts_total_tier: 1198
liqlevels_fuerza_longs_total_tier: 2538
liqlevels_clld: -314
liqlevels_clld_ultimo_giro: 2026-12-18T14:03Z
anomalias:
  - "C1: XAG y los pares XYZ:* (XYZ:ANT, XYZ:SNDK, XYZ:MU, XYZ:SOXL, XYZ:PANW, XYZ:SP500) aparecen en el heatmap por activo pero sin cifra publicada en la tabla Liquidation Value. Quedan fuera de liq_metales_24h (solo XAU) y de liq_acciones_tokenizadas_24h (solo NVDA, SOXL, MU, SNDK)."
  - "C1: el sitio escribe el conteo de traders como '84.123 traders' con punto; se interpreta 84.123 como separador de miles (84123). Si la serie historica muestra otro orden de magnitud, revisar."
  - "C1: la tabla Exchange Liquidations se sirve en la ventana 4h por defecto; la cuota de 24h se tomo del panel '24h liquidation breakdown' (Largest exchange share: Binance 33,1%)."
# schema 3 -> 4: entra el documento nuevo `doc: institucional` con todos sus campos
# `etf_*` ampliados, `cot_*`, `bal_*`, `opt_*` y `eq_*`; en orderflow entran
# `muro_cercano_bid_*` y `muro_cercano_ask_*` y `muro_ask_mayor_precio` pasa a
# `null` cuando el muro esta a mas de 10% del precio; los campos `etf_*` que ya
# estaban en `doc: mercado` se mantienen sin cambios para no romper la serie, y
# los nuevos viven solo en `doc: institucional`.
---

# CoinGlass — Liquidaciones (Bloque C) · 2026-12-18

- **Fecha:** 2026-12-18 · **Hora local del sitio:** 18:43–18:44 (UTC-3) · **Ventana UTC:** 2026-12-18T21:43:34Z / 2026-12-18T21:44:53Z
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200. Sesión activa (los campos "Liquidated in 24h" de C2 que requieren sesión vinieron completos).
- **Anomalías:** 3 (ver frontmatter).

## Síntesis de liquidaciones

1. **La purga se está apagando.** `liq_1h_share_24h` = 34,29 M / 478,12 M × 100 = **7,17%** contra un reparto uniforme de 4,17. Está por encima del uniforme, así que la última hora sigue caliente, pero la ventana de 4 h (58,08 M) es apenas un 12% del total de 24 h: el grueso del daño ocurrió en las 12 horas previas (306,41 M), no ahora.
2. **El lado que sangra cambió de bando en el corto plazo.** En 24 h el reparto es casi simétrico (longs 48,1% / shorts 51,9%), pero en 1 h los shorts son el **94% del total** ($32,17 M de $34,29 M) y en 4 h el **86%**. Lo que se está liquidando ahora mismo son posiciones cortas: consistente con el CVD de 45 h en compra y con el rebote desde 45.449.
3. **El mapa está cargado del lado largo.** C2: 428,7 M de niveles abiertos, **72% por debajo del precio** (310,0 M en longs) contra 28% arriba. `liqmap_ratio_cercania` = 1,05 / 0,90 = **1,17**: el primer nivel a favor del largo (arriba, +0,90%, 19,6 M) está más cerca que el primero en contra (abajo, −1,05%, 13,7 M).
4. **Pero el campo cercano dice lo opuesto.** C4, dentro de ±3%: shorts 69% (1.106 de fuerza) contra longs 31% (492), y la cuota corta **subió 26 puntos en 24 h**. La asimetría del mapa depende del radio: cerca pesan los shorts, lejos pesan los longs (banda 5–10%: 1.359 de fuerza en longs contra 0 en shorts).
5. **Las zonas imán están desbalanceadas en distancia.** La más cercana del lado corto está a **+1,23%** (46.079,9–46.531,3, fuerza 369); la más cercana del lado largo a **−4,78%** (43.456,1–43.653,5, fuerza 285). El combustible de arriba está casi cuatro veces más cerca.
6. **El evento de hoy no entra en el registro histórico.** El total de 24 h (478,12 M) está muy por debajo del piso de la fila 50 del ranking de todos los tiempos (**$1,14 B**, 2021-03-30). No hay evento de cola.
7. **La orden individual mayor fue un short de ETH**, no de BTC: $11,90 M en Binance ETHUSDT a $1.505,03. Binance concentra el 33,1% de las liquidaciones de 24 h.
8. **El CLLD está en −314 con último giro alcista el 2026-12-18 a las 14:03 UTC.** El propio sitio advierte: "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." **El giro del CLLD no es señal.**

## C1 · Liquidaciones

**URL:** `https://www.coinglass.com/liquidations` · **Captura:** 2026-12-18T21:43:34Z

### Totales por ventana

| Ventana | Total | Long | Short | Verificación long+short |
|---|---|---|---|---|
| 1h Rekt | **$34,29M** | $2,12M | $32,17M | 34,29 ✓ |
| 4h Rekt | **$58,08M** | $8,37M | $49,70M | 58,07 ✓ (0,02%) |
| 12h Rekt | **$306,41M** | $89,65M | $216,76M | 306,41 ✓ |
| 24h Rekt | **$478,12M** | $230,09M | $248,03M | 478,12 ✓ |

**Reparto 24 h:** Long 48,1% · Short 51,9%. Verificación: 230,09 / 478,12 = 48,12% ✓.

**Frase del sitio:** "According to CoinGlass, in the past 24 hours, 84.123 traders liquidated. Total liquidations were $478.12M. The largest observed liquidation order was on Binance - ETHUSDT, valued at $11.90M."

**Largest observed order · 24h:** $11,90M · Binance · ETHUSDT · **Short** · $1.505,03.
**Largest exchange share:** Binance 33,1%.

### Heatmap por activo (24 h)

BTC **$225,45M** (Long 54,9%) · ETH **$109,14M** (Short 56,6%) · Other $22,41M · XYZ:ANT $20,81M · ANT $15,18M · SOL $10,91M · SOXL $10,54M. Siguen sin cifra publicada en este panel: ZEC, ANTHROPIC, SNDK, XRP, XYZ:SNDK, NVDA, MU, BLESS, LISTA, XAU, MMT, DOGE, MNT, IO:MU, SOXS, INIT, XYZ:MU, HYPE, SNXX, EDEN, EGLD, RIVER, XYZ:PANW, XYZ:SP500, NEAR, XYZ:XYZ100, WLD, KORU, STRK, ENA, TRUMP, FRAX, NOT, O, SUI, XYZ:SOXL, FIL, GALA, XAG, UNI, BNB, SPCX, PUMP.

**Verificación BTC long%:** de la tabla Liquidation Value, BTC 24h long $123,83M + short $101,58M = $225,41M contra $225,45M del heatmap ✓; 123,83 / 225,41 = **54,94%** contra "Long 54,9%" declarado ✓.

### Exchange Liquidations (ventana 4 h servida por defecto)

| Exchange | Liquidations | Long | Short | Market share | Long/Short |
|---|---|---|---|---|---|
| All | $58,08M | $8,37M | $49,70M | 100,0% | 85,6% Short |
| Hyperliquid | $21,22M | $159,56K | $21,06M | 36,5% | 99,3% Short |
| Binance | $17,53M | $4,93M | $12,60M | 30,2% | 71,8% Short |
| OKX | $7,10M | $1,39M | $5,71M | 12,2% | 80,4% Short |
| Gate | $3,90M | $457,91K | $3,44M | 6,7% | 88,3% Short |
| Bitget | $3,39M | $371,59K | $3,02M | 5,8% | 89,0% Short |
| Bybit | $3,08M | $789,95K | $2,29M | 5,3% | 74,4% Short |
| Lighter | $859,29K | $2,49K | $856,80K | 1,5% | 99,7% Short |
| Aster | $494,38K | $21,15K | $473,23K | 0,9% | 95,7% Short |
| HTX | $491,39K | $245,69K | $245,69K | 0,8% | 50,0% Long |
| Bitfinex | $2,70K | $8,36 | $2,69K | 0,0% | 99,7% Short |

**Verificación:** suma de cuotas = 99,9% ✓ (ningún venue falta).

### Liquidation Value — tabla por activo y ventana

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $45.645 | −0,46% | $819,13K | $359,35K | $2,57M | $4,11M | $46,00M | $85,00M | $123,83M | $101,58M |
| 2 | ETH | $1.501,4 | +0,89% | $348,39K | $748,25K | $1,50M | $2,02M | $15,64M | $57,47M | $47,33M | $61,80M |
| 3 | SOL | $57,42 | −0,54% | $72,36K | $37,00K | $168,68K | $840,51K | $3,01M | $3,30M | $7,37M | $3,55M |
| 4 | HYPE | $65,697 | +2,85% | $21,46K | $5,92K | $23,78K | $11,69K | $103,16K | $526,47K | $830,34K | $542,35K |
| 5 | ANT | $156,22 | +14,27% | $182,45K | $9,97M | $203,22K | $12,56M | $465,86K | $14,50M | $488,07K | $14,70M |
| 6 | NVDA | $140,92 | +3,19% | $40,68K | $294,52K | $49,00K | $605,25K | $477,74K | $1,24M | $1,16M | $1,57M |
| 7 | XAU | $3.662,42 | −0,99% | $69,50K | $28,22K | $85,86K | $83,58K | $660,88K | $175,36K | $1,51M | $316,44K |
| 8 | ZEC | $665,18 | −1,56% | $34,35K | $73,12K | $189,29K | $132,98K | $739,48K | $2,12M | $2,46M | $2,42M |
| 9 | XRP | $0,7678 | −1,30% | $32,60K | $1,06K | $36,07K | $31,33K | $757,88K | $547,28K | $2,22M | $818,54K |
| 10 | SOXL | $45,13 | +6,56% | $18,97K | $192,26K | $108,25K | $597,30K | $3,22M | $4,54M | $4,82M | $5,72M |
| 11 | BNB | $442,93 | −0,57% | $2,18K | $2,41K | $2,32K | $7,24K | $70,34K | $147,52K | $399,57K | $156,12K |
| 12 | SPCX | $154,94 | +2,44% | $6,21K | $124,24K | $10,25K | $141,84K | $297,33K | $224,76K | $309,03K | $239,70K |
| 13 | GOOGL | $283,43 | +1,61% | $16,49K | $0 | $16,49K | $178,69 | $30,93K | $6,63K | $31,74K | $6,63K |
| 14 | DOGE | $0,04758 | +1,10% | $1,75K | $20,21K | $21,67K | $87,15K | $116,83K | $722,28K | $843,51K | $803,96K |
| 15 | XAUT | $3.639,86 | −1,04% | $539,57 | $247,19 | $3,57K | $5,43K | $11,72K | $7,46K | $33,67K | $12,97K |
| 16 | NEAR | $2,333 | +1,70% | $2,63K | $7,42K | $10,96K | $33,80K | $44,28K | $343,65K | $612,46K | $370,36K |
| 17 | MU | $805,44 | −0,01% | $10,79K | $83,56K | $29,35K | $173,14K | $1,13M | $281,07K | $1,83M | $432,51K |
| 18 | XYZ100 | $27.808 | +2,09% | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| 19 | SP500 | $7.304,5 | +1,59% | $25,01 | $0 | $25,01 | $0 | $25,01 | $0 | $25,01 | $0 |
| 20 | SNDK | $91,88 | −0,49% | $21,24K | $163,73K | $89,73K | $465,61K | $2,24M | $838,82K | $3,23M | $1,29M |

**Composición de `liq_acciones_tokenizadas_24h` = $20.052.510.** Se sumaron únicamente los activos con cifra publicada en esta tabla: **NVDA** ($1,16M + $1,57M = $2,73M) + **SOXL** ($4,82M + $5,72M = $10,54M) + **MU** ($1,83M + $432,51K = $2,2625M) + **SNDK** ($3,23M + $1,29M = $4,52M). **SKHYNIX no aparece** en la tabla y los pares **XYZ:*** no traen cifra publicada, así que quedan fuera. SPCX, GOOGL, SP500 y XYZ100 no se contaron (índices/no-semis, fuera del criterio de "acciones tokenizadas y semis").

**Composición de `liq_metales_24h` = $1.826.440.** Solo **XAU** ($1,51M + $316,44K). **XAG aparece en el heatmap sin cifra publicada** en esta tabla, así que no se suma.

**Live Liquidations (30 m):** $14,98M · 674 órdenes · +$8,47K desde la apertura del panel. Ventana del sitio 18:13–18:43 (UTC-3) → 2026-12-18T21:13Z / 21:43Z.

**Bloque "Top 10 Liquidation Events" de esta página:** vacío ("No matching data"), como está documentado.

## C2 · Liquidation Heatmap por precio

**URL:** `https://www.coinglass.com/LiquidationHeatMap/BTC` · **Captura:** 2026-12-18T21:44:08Z

**Cabecera:** Binance BTCUSDT Liquidation Heatmap · **Model 1** · Pair **BTCUSDT** · **Binance** · Range **24 hour** · Updated 18:43 (sitio, UTC-3) → **2026-12-18T21:43Z**.

### Key liquidation levels

**Arriba · short liquidations:**

| Precio | Tamaño | Distancia |
|---|---|---|
| 47.336 | 6,0M | +3,62% |
| 46.754 | 5,0M | +2,35% |
| 46.560 | 9,8M | +1,92% |
| 46.288 | 10,5M | +1,33% |
| **46.094** | **19,6M** | **+0,90%** ← primero a favor del largo |

**Abajo · long liquidations:**

| Precio | Tamaño | Distancia |
|---|---|---|
| **45.200** | **13,7M** | **−1,05%** ← primero en contra del largo |
| 45.045 | 24,1M | −1,39% |
| 44.618 | 18,4M | −2,33% |
| 44.268 | 12,7M | −3,10% |
| 43.724 | 13,3M | −4,29% |
| 43.569 | 22,8M | −4,63% |
| 43.414 | 10,9M | −4,97% |
| 43.181 | 13,0M | −5,48% |

*(El panel sirvió 5 niveles arriba y 8 abajo; se transcriben todos los que mostró.)*

### Market overview

| Campo | Valor |
|---|---|
| Open liquidation levels (total) | **428,7M** |
| Longs (below price) | **310,0M · 72%** |
| Shorts (above price) | **118,7M · 28%** |
| Liquidated in 24h | **$54,2M** |
| de los cuales longs / shorts | **$21,5M / $32,7M** |
| Largest single level | **30,9M** (el panel no expone su precio → `liqmap_nivel_mayor_precio: null`, sin anomalía) |
| Price step / column period | 38,84 / 5m |

**Verificaciones:** 310,0 + 118,7 = 428,7 ✓ · 21,5 + 32,7 = 54,2 ✓ · 310,0 / 428,7 = 72,3% contra 72% declarado ✓.

**Derivado:** `liqmap_ratio_cercania` = 1,05 / 0,90 = **1,17**. Mayor a 1: el premio (el primer nivel a favor del largo, arriba) está más cerca que el riesgo (el primero en contra, abajo).

## C3 · Top Liquidation Events

**URL:** `https://www.coinglass.com/pro/futures/liquidation-events` · **Captura:** 2026-12-18T21:44:33Z

La tabla trajo **53 filas** en esta corrida (más de 50, como el 17-dic). El piso del registro sigue siendo la **fila 50**.

| Rank | Fecha | Liquidations | Long | Short | Liq. Traders | BTC Amplitude (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | **$19,16B** | $16,70B | $2,46B | 1,63M | 17,26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | **$9,94B** | $9,03B | $911,75M | 1,03M | 15,33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | **$9,01B** | $7,87B | $1,15B | 838,42K | 25,64 | Tesla stance reversal + regulatory tightening |
| **50** | **2021-03-30** | **$1,14B** | $843,07M | $293,42M | 173,46K | 5,1 | — |

**`liq_top50_piso` = $1,14 B.** El total de 24 h de hoy ($478,12 M) **no lo supera** → `liq_24h_entra_top50: false`. No hacen falta filas adicionales.

## C4 · Liquidation Levels

**URL:** `https://www.coinglass.com/liquidation-levels/BTC` · **Captura:** 2026-12-18T21:44:53Z

**Cabecera:** Binance · BTCUSDT · Last price 45.739,7 (−0,36% 24h) · **vista por defecto 3D · 1m**.

### Zonas imán más cercanas

| Lado | Rango | Distancia | Fuerza |
|---|---|---|---|
| Nearest short magnet zone | **46.079,9 – 46.531,3** | **+1,23%** | **369** |
| Nearest long magnet zone | **43.456,1 – 43.653,5** | **−4,78%** | **285** |

### CLLD · Cumulative Liquidation Levels Delta

**Valor: −314** · **▲ Bullish turn 12-18 11:03** (sitio, UTC-3) → **2026-12-18T14:03Z** · "More short levels · 1h change −11".

**Giros recientes:** ▲ Bullish 12-18 11:03 → 14:03Z · ▼ Bearish 12-16 19:33 → 12-16T22:33Z · ▲ Bullish 12-16 15:17 → 12-16T18:17Z · ▼ Bearish 12-16 07:16 → 12-16T10:16Z. (Alcistas 2 · Bajistas 2.)

> **Transcripción obligatoria de la frase del sitio:** "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." **El giro del CLLD no es señal.**

### Key liquidation levels dentro de ±2% (ordenados por fuerza)

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 46.658,3 | +2,01% | Mid leverage | 100,0 |
| Short | 46.630,1 | +1,95% | High leverage | 63,1 |
| Short | 46.573,7 | +1,82% | Mid leverage | 46,3 |
| Short | 46.263,3 | +1,14% | Mid leverage | 39,5 |
| Short | 46.009,4 | +0,59% | Low leverage | 73,2 |
| — **Last price 45.739,7** — | | | | |
| Long | 45.304,0 | −0,95% | High leverage | 12,5 |
| Long | 45.191,2 | −1,20% | High leverage | 43,3 |
| Long | 45.106,5 | −1,38% | High leverage | 22,0 |
| Long | 45.050,1 | −1,51% | High leverage | 27,4 |
| Long | 44.852,6 | −1,94% | Mid leverage | 15,8 |

### Strength by distance (cubre solo hasta ±10%)

**Shorts 1.198 · Longs 2.508**

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 208 | 28 |
| 1–2% | 524 | 177 |
| 2–3% | 381 | 288 |
| 3–5% | 85 | 657 |
| 5–10% | 0 | 1.359 |

**Verificación:** shorts 208+524+381+85+0 = **1.198** ✓ · longs 28+177+288+657+1.359 = **2.509** contra 2.508 declarado ✓ (redondeo).

### By leverage tier (cuenta todos los niveles)

**Shorts 1.198 · Longs 2.538 · Total 3.736**

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 266 | 894 |
| Mid leverage | 650 | 1.340 |
| Low leverage | 282 | 304 |

**Verificación:** shorts 266+650+282 = **1.198** ✓ · longs 894+1.340+304 = **2.538** ✓ · total 1.198+2.538 = **3.736** ✓.

> Que los totales de "Strength by distance" (longs 2.508) y "By leverage tier" (longs 2.538) no coincidan **es esperable y no es anomalía**: el primero cubre solo hasta ±10% y el segundo cuenta todos los niveles abiertos. La diferencia de 30 son niveles largos más allá del ±10%.

### Magnet zones · top 3 por lado dentro de ±10%

**Shorts get liquidated:**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 46.531,3 – 46.728,8 | +1,97% | 388 | 0,43% |
| 2 | 46.079,9 – 46.531,3 | +1,23% | 369 | 0,99% |
| 3 | 46.813,5 – 47.123,8 | +2,67% | 242 | 0,68% |

**Longs get liquidated:**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 42.101,8 – 42.496,8 | −7,51% | 482 | 0,86% |
| 2 | 43.456,1 – 43.653,5 | −4,78% | 285 | 0,43% |
| 3 | 43.004,6 – 43.286,8 | −5,64% | 281 | 0,62% |

### Near-field balance (±3% del precio)

**Longs 31% · 492 | Shorts 69% · 1.106.** "Heavier on shorts: an up-move would be amplified by short liquidations · **short share +26 pts vs 24h ago**".

**Verificación:** 492 + 1.106 = 1.598 · 492/1.598 = 30,8% contra 31% declarado ✓.
