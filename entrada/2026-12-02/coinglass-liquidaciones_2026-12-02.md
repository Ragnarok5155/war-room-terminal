---
schema: 3
doc: liquidaciones
fecha: 2026-12-02
captura_utc_inicio: 2026-12-02T21:36
captura_utc_fin: 2026-12-02T21:49
btc_precio: 59162.4
viewport: 1600x1200
liq_1h_total: 17820000
liq_4h_total: 27050000
liq_4h_long: 18900000
liq_4h_short: 8150000
liq_12h_total: 122430000
liq_24h_total: 240440000
liq_24h_long: 142950000
liq_24h_short: 97490000
liq_24h_long_pct: 59.5
liq_1h_share_24h: 7.41
liq_btc_24h: 85780000
liq_eth_24h: 45650000
liq_acciones_tokenizadas_24h: 22238810
liq_metales_24h: 6260000
liq_traders_24h: 78782
liq_orden_mayor_usd: 8350000
liq_orden_mayor_venue: Hyperliquid
liq_orden_mayor_lado: short
liq_orden_mayor_precio: 60166
liq_exchange_mayor_cuota: 38.6
liq_top50_piso: 1120000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1"
liqmap_total_abierto: 693300000
liqmap_longs_abajo: 310100000
liqmap_longs_pct: 45
liqmap_shorts_arriba: 383200000
liqmap_shorts_pct: 55
liqmap_nivel_mayor_usd: 42100000
liqmap_nivel_mayor_precio: 59073
liqmap_liquidado_24h: null
liqmap_liquidado_24h_longs: null
liqmap_liquidado_24h_shorts: null
liqmap_primer_arriba_dist_pct: 1.20
liqmap_primer_abajo_dist_pct: -0.05
liqmap_ratio_cercania: 0.042
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "60184.8-60495.8"
liqlevels_iman_short_dist_pct: 2.23
liqlevels_iman_short_fuerza: 276
liqlevels_iman_long_rango: "58146.5-58906.5"
liqlevels_iman_long_dist_pct: -0.83
liqlevels_iman_long_fuerza: 1096
liqlevels_campo_cercano_longs_pct: 74
liqlevels_campo_cercano_short_cambio_24h_pts: -23
liqlevels_fuerza_shorts_total: 2846
liqlevels_fuerza_longs_total: 2321
liqlevels_fuerza_shorts_total_tier: 2846
liqlevels_fuerza_longs_total_tier: 2321
liqlevels_clld: -920
liqlevels_clld_ultimo_giro: 2026-12-01T12:20
anomalias:
  - "sesion de CoinGlass cerrada: C2 muestra 'Sign in' en lugar de 'Liquidated in 24h'. liqmap_liquidado_24h, liqmap_liquidado_24h_longs y liqmap_liquidado_24h_shorts van null. No se intento iniciar sesion. Estos tres campos no pueden citarse como evidencia en esta corrida."
  - "liq_acciones_tokenizadas_24h = 22238810 es un PISO, no el total: suma NVDA 2240940 + SOXL 10340000 + MU 1727870 + SNDK 5570000 + XYZ:SOXL 2360000. SKHYNIX, XYZ:ANT y XYZ:NVDA aparecen en el heatmap de C1 sin valor legible y quedan fuera. No citable como total de acciones tokenizadas."
  - "verificacion 'BTC long% del heatmap = long 24h / total BTC 24h' no es independiente en esta pagina: el heatmap solo publica el porcentaje (55,0%) y no el monto long por separado. Se verifico contra la tabla por activo y ventana de C1: 47,15M / 85,78M = 54,97%, coincide."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D media ~150 dias); cvd_15m_* ahora tiene ventana explicita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter estan en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
# btc_precio es el precio de referencia de la corrida (A1, inicio de captura). Cada seccion registra su propio precio en el cuerpo.
---

# CoinGlass · Liquidaciones · 2026-12-02

- **Fecha (America/New_York al inicio de la captura):** 2026-12-02
- **Hora local del sitio:** 18:44 – 18:46 (hora del sitio, UTC-3)
- **Ventana UTC:** 2026-12-02T21:44 / 2026-12-02T21:46
- **Método:** extracción por JavaScript sobre el DOM. Sin captura de pantalla, sin OCR, sin llamadas a la API interna.
- **Viewport:** 1600×1200
- **Anomalías:** 3 (ver frontmatter). La sesión cerrada cuesta el reparto de "Liquidated in 24h".

## Síntesis de liquidaciones

- **$240,44M en 24h, 59,5% largos.** Es una cifra baja en términos absolutos y cae 28,32% respecto del día anterior.
- **Pero la última hora está acelerando, no apagándose.** `liq_1h_share_24h = 7,41`, muy por encima del reparto uniforme de 4,17. Y el sesgo se concentró: en la última hora **$16,27M largos contra $1,56M cortos (91,3% largos)**, contra 59,5% en la ventana de 24h.
- **La estructura de 12h explica de dónde viene la baja del día:** 12h fue casi simétrica ($66,62M largos / $55,81M cortos), y la asimetría hacia los largos se construyó en las últimas 4 horas.
- **El mapa de C2 es el dato operativo:** el primer nivel contra los largos está a **−0,05%** del precio y el primer nivel a favor a **+1,20%**. `liqmap_ratio_cercania = 0,042`: el riesgo está veinticuatro veces más cerca que el premio. Además el **nivel individual mayor del mapa ($42,1M) está justo ahí abajo, en 59.073**.
- **C4 confirma la asimetría por el otro camino.** El campo cercano ±3% está **74% cargado de largos (1.938 de fuerza contra 665)**, y el share de cortos cayó **23 puntos en 24h**: el colchón de cortos arriba se vació mientras los largos siguieron acumulándose abajo. La zona imán de largos más cercana (58.146,5 – 58.906,5, fuerza 1.096) tiene cuatro veces la fuerza de la de cortos más cercana (60.184,8 – 60.495,8, fuerza 276).
- **Contexto de escala:** el total de 24h ($240,44M) está muy por debajo del piso del registro histórico ($1,12B, la fila 50 de C3), así que el día **no entra en el top 50**.
- **Lo que no se puede usar hoy:** el reparto de "Liquidated in 24h" de C2 (sesión cerrada) y el total de acciones tokenizadas, que es un piso incompleto.
- La frase del sitio sobre el CLLD se transcribe tal cual: *"CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals."* **El giro del CLLD no es señal.**

### Verificaciones aritméticas

| Verificación | Resultado |
|---|---|
| 1h: long + short = total | 16,27 + 1,56 = 17,83 vs 17,82 declarado ✓ (redondeo) |
| 4h: long + short = total | 18,90 + 8,15 = 27,05 ✓ exacto |
| 12h: long + short = total | 66,62 + 55,81 = 122,43 ✓ exacto |
| 24h: long + short = total | 142,95 + 97,49 = 240,44 ✓ exacto |
| 24h long% declarado (59,5%) | 142,95 / 240,44 = 59,45% ✓ |
| BTC long% del heatmap (55,0%) | 47,15 / 85,78 = 54,97% ✓ (vía tabla por activo) |
| BTC 24h total | 47,15 + 38,63 = 85,78M = heatmap ✓ |
| ETH 24h total | 31,71 + 13,94 = 45,65M = heatmap ✓ |
| C2: longs + shorts = total abierto | 310,1 + 383,2 = 693,3M ✓ exacto |
| C2: longs% declarado (45%) | 310,1 / 693,3 = 44,7% ✓ |
| C4: "Strength by distance" shorts | 0+102+577+1623+543 = 2.845 vs 2.846 ✓ |
| C4: "Strength by distance" longs | 791+543+603+368+15 = 2.320 vs 2.321 ✓ |
| C4: "By leverage tier" shorts | 1005+1609+233 = 2.847 vs 2.846 ✓ |
| C4: "By leverage tier" longs | 484+1334+504 = 2.322 vs 2.321 ✓ |
| C4: total por tier | 2.846 + 2.321 = 5.167 ✓ exacto |

### Derivados calculados en esta corrida

- **`liq_1h_share_24h` = liq 1h / liq 24h × 100 = 17,82 / 240,44 × 100 = 7,41.** Reparto uniforme = 4,17. Por encima → la purga está **acelerando**.
- **`liqmap_ratio_cercania` = |dist % primer nivel en contra del largo (abajo)| / |dist % primer nivel a favor (arriba)| = 0,05 / 1,20 = 0,042.** Menor a 1 → el **riesgo** está más cerca que el premio (invertido respecto del caso 1: el premio más cerca).

---

## C1 · Liquidaciones

- **URL:** https://www.coinglass.com/liquidations
- **Captura:** 2026-12-02T21:44 UTC

### Totales por ventana

| Ventana | Total | Long | Short |
|---|---|---|---|
| 1h Rekt | $17,82M | $16,27M | $1,56M |
| 4h Rekt | $27,05M | $18,90M | $8,15M |
| 12h Rekt | $122,43M | $66,62M | $55,81M |
| **24h Rekt** | **$240,44M** | **$142,95M** | **$97,49M** |

Reparto 24h: Long 59,5% · Short 40,5%.

### Frase del sitio y orden mayor

> "According to CoinGlass, in the past 24 hours, 78.782 traders liquidated. Total liquidations were $240.44M. The largest observed liquidation order was on Hyperliquid - BTC-USD, valued at $8.35M."

| Métrica | Valor |
|---|---|
| Traders liquidados 24h | 78.782 |
| Largest observed order 24h | $8,35M |
| Venue · par | Hyperliquid · BTC-USD |
| Lado · precio | **Short** · $60.166,00 |
| Largest exchange share (24h) | Binance 38,6% |

### Heatmap por activo (24h)

| Activo | Liq 24h | Sesgo |
|---|---|---|
| BTC | $85,78M | Long 55,0% |
| ETH | $45,65M | Long 69,5% |
| Other | $17,74M | — |
| SOXL | $10,34M | — |
| ZEC | $9,84M | — |
| MEME | $8,66M | — |
| SNDK | $5,57M | — |
| FIGHT | $4,85M | — |
| SOL | $4,38M | — |
| EVAA | $4,30M | — |
| XAU | $3,37M | — |
| XAG | $2,88M | — |
| XYZ:SOXL | $2,36M | — |
| NVDA | $2,24M | — |
| TRUMP | $2,20M | — |

Símbolos listados en el heatmap **sin valor legible**: NEAR, HYPE, MU, ANT, SKHYNIX, XRP, RIVER, 1000PEPE, ANTHROPIC, XYZ:ANT, IO:NVDA, VANA, DOGE, WLFI, SNXX, FIL, CL, KORU, MRVL, ADA, MON, PEPE, XYZ:SILVER, APE, BLESS, PIEVERSE, XYZ:NVDA, STRK, BTW, ZHIPU, ENA, SKHY, LTC, EUL, GRAM.

### Tabla por activo y ventana (20 primeras filas)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $59179,2 | −1,85% | $8,64M | $258,91K | $8,78M | $907,03K | $25,02M | $18,84M | $47,15M | $38,63M |
| 2 | ETH | $1657,97 | −1,22% | $4,96M | $48,52K | $5,00M | $863,97K | $11,71M | $6,03M | $31,71M | $13,94M |
| 3 | SOL | $71,68 | −2,08% | $269,84K | $525,33 | $334,32K | $166,54K | $1,36M | $379,48K | $2,94M | $1,45M |
| 4 | HYPE | $65,579 | −3,88% | $167,69K | $0 | $174,65K | $48,97K | $337,91K | $168,54K | $1,42M | $471,68K |
| 5 | XRP | $0,9332 | −2,42% | $40,83K | $9,85K | $86,35K | $21,85K | $514,56K | $117,24K | $1,19M | $267,09K |
| 6 | ZEC | $778,33 | −8,09% | $440,22K | $60,17K | $808,54K | $181,99K | $2,89M | $618,73K | $8,48M | $1,36M |
| 7 | XAU | $3666,69 | +1,50% | $4,30K | $531,53 | $4,30K | $247,32K | $221,33K | $1,38M | $1,28M | $2,10M |
| 8 | ANT | $112,07 | +1,45% | $4,90K | $7,19K | $6,31K | $382,91K | $325,37K | $1,17M | $464,14K | $1,22M |
| 9 | NVDA | $151,86 | −3,31% | $15,36K | $0 | $15,47K | $54,34K | $784,60K | $246,33K | $1,98M | $260,94K |
| 10 | SOXL | $41,83 | −7,54% | $300,65K | $24,15K | $345,91K | $256,33K | $3,30M | $3,32M | $6,37M | $3,97M |
| 11 | SPCX | $139,08 | +1,34% | $2,72K | $0 | $2,72K | $113,26K | $27,51K | $209,37K | $142,86K | $215,40K |
| 12 | BNB | $562,17 | −1,25% | $9,05K | $0 | $9,23K | $6,16K | $51,70K | $32,72K | $97,72K | $232,96K |
| 13 | NEAR | $3,269 | +0,86% | $103,15K | $409,13K | $121,25K | $1,21M | $243,45K | $1,27M | $791,71K | $1,35M |
| 14 | DOGE | $0,05845 | −0,81% | $20,47K | $48,29 | $40,76K | $78,41 | $184,15K | $62,13K | $484,51K | $385,05K |
| 15 | GOOGL | $291,61 | −2,44% | $174,67 | $0 | $174,67 | $0 | $59,77K | $241,31 | $73,39K | $508,36 |
| 16 | EVAA | $19,3776 | +31,16% | $160,92 | $166,32K | $15,03K | $549,62K | $722,64K | $1,74M | $1,01M | $3,30M |
| 17 | MU | $718,08 | −1,37% | $60,63K | $0 | $66,82K | $717,76 | $367,33K | $1,24M | $477,87K | $1,25M |
| 18 | XAUT | $3650,9 | +1,38% | $7,30 | $0 | $14,59 | $230,84 | $11,57K | $13,94K | $108,44K | $21,30K |
| 19 | SP500 | $7398,5 | −0,11% | $204,51 | $0 | $204,51 | $0 | $204,51 | $48,98 | $204,51 | $48,98 |
| 20 | CL | $87,61 | +1,38% | $0 | $76,42K | $893,36 | $107,59K | $112,65K | $230,17K | $125,88K | $542,58K |

**Acciones tokenizadas y metales (24h, long + short):**

| Símbolo | 24h total | Fuente |
|---|---|---|
| SOXL | $10,34M | tabla + heatmap |
| SNDK | $5,57M | heatmap |
| XYZ:SOXL | $2,36M | heatmap |
| NVDA | $2,24094M | tabla |
| MU | $1,72787M | tabla |
| **Subtotal acciones tokenizadas** | **$22,23881M** | **PISO** (SKHYNIX, XYZ:ANT, XYZ:NVDA sin valor) |
| XAU | $3,38M | tabla |
| XAG | $2,88M | heatmap |
| **Metales** | **$6,26M** | — |

### Liquidaciones por exchange — ventana 4h (la que mostró el panel)

| Exchange | Liquidaciones | Long | Short | Market share | Long/Short |
|---|---|---|---|---|---|
| All | $27,03M | $18,89M | $8,15M | 100,0% | 69,9% Long |
| Binance | $11,46M | $7,37M | $4,10M | 42,4% | 64,3% Long |
| Gate | $6,85M | $6,35M | $497,84K | 25,3% | 92,7% Long |
| OKX | $3,11M | $1,80M | $1,31M | 11,5% | 57,9% Long |
| Bybit | $2,20M | $1,13M | $1,07M | 8,1% | 51,5% Long |
| Hyperliquid | $1,64M | $1,21M | $423,65K | 6,1% | 74,1% Long |
| Bitget | $896,59K | $544,67K | $351,92K | 3,3% | 60,8% Long |
| HTX | $715,15K | $357,57K | $357,57K | 2,6% | 50,0% Long |
| Lighter | $93,77K | $68,17K | $25,59K | 0,3% | 72,7% Long |
| Aster | $69,26K | $51,21K | $18,05K | 0,3% | 73,9% Long |
| Bitfinex | $3,21K | $3,21K | $0 | 0,0% | 100,0% Long |

*La cuota del frontmatter (`liq_exchange_mayor_cuota: 38.6`) es la de 24h que publica el panel "Largest exchange share", no el 42,4% de esta tabla, que es de la ventana de 4h.*

El bloque "Top 10 Liquidation Events" de esta página vino **vacío** ("No matching data"), como está documentado.

---

## C2 · Liquidation Heatmap por precio

- **URL:** https://www.coinglass.com/LiquidationHeatMap/BTC
- **Captura:** 2026-12-02T21:45 UTC
- **Cabecera:** **Model 1** · Pair **BTCUSDT** · **Binance** · Range **24 hour** · Updated 18:45 (hora del sitio, UTC-3) → 21:45 UTC
- Paso de precio / periodo de columna: **46,47 / 5m**

### Niveles clave

**Arriba · liquidaciones de cortos**

| Precio | Tamaño | Distancia |
|---|---|---|
| 60.839 | $20,3M | +2,93% |
| 60.467 | $23,7M | +2,30% |
| 60.235 | $32,5M | +1,91% |
| **59.817** | **$12,3M** | **+1,20%** ← primer nivel |

**Abajo · liquidaciones de largos**

| Precio | Tamaño | Distancia |
|---|---|---|
| **59.073** | **$42,1M** | **−0,05%** ← primer nivel **y nivel individual mayor** |
| 58.748 | $18,8M | −0,61% |
| 58.469 | $23,8M | −1,08% |
| 58.283 | $12,2M | −1,39% |

### Market overview

| Métrica | Valor |
|---|---|
| Open liquidation levels (total) | $693,3M |
| Longs (below price) | $310,1M · 45% |
| Shorts (above price) | $383,2M · 55% |
| **Liquidated in 24h** | **"Sign in" — requiere sesión iniciada → `null`** |
| …of which longs / shorts | — / — → `null` |
| Largest single level | $42,1M |
| Price step / column period | 46,47 / 5m |

---

## C3 · Top Liquidation Events

- **URL:** https://www.coinglass.com/pro/futures/liquidation-events
- **Captura:** 2026-12-02T21:45 UTC
- Tabla histórica de los 50 mayores eventos, casi inmóvil entre corridas. Se transcriben las 3 primeras filas y la fila 50.

| # | Fecha | Liquidaciones | Long | Short | Liq. Traders | BTC Amplitude % | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19,16B | $16,70B | $2,46B | 1,63M | 17,26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9,94B | $9,03B | $911,75M | 1,03M | 15,33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9,01B | $7,87B | $1,15B | 838,42K | 25,64 | Tesla stance reversal + regulatory tightening |
| **50** | **2021-02-09** | **$1,12B** | $908,31M | $208,38M | 186,62K | 8,18 | — |

**Piso del registro (`liq_top50_piso`): $1,12B.** El total de 24h de hoy ($240,44M) es **4,7 veces menor**, así que **no entra en el top 50** (`liq_24h_entra_top50: false`).

---

## C4 · Liquidation Levels

- **URL:** https://www.coinglass.com/liquidation-levels/BTC
- **Captura:** 2026-12-02T21:46 UTC
- **Vista por defecto:** Binance · BTCUSDT · **3D · 1m**
- Precio del panel: **59.020,9** (−2,17% 24h) — ~$140 por debajo del precio de A1, normal en una corrida de 13 minutos.

### Zonas imán más cercanas

| Lado | Rango | Distancia | Fuerza |
|---|---|---|---|
| Nearest short magnet zone | 60.184,8 – 60.495,8 | +2,23% | 276 |
| Nearest long magnet zone | 58.146,5 – 58.906,5 | −0,83% | **1.096** |

### CLLD · Cumulative Liquidation Levels Delta

| Métrica | Valor |
|---|---|
| CLLD | **−920** |
| Último giro | ▼ Bearish turn · 12-01 09:20 (hora del sitio, UTC-3) → **2026-12-01T12:20 UTC** |
| Lectura del sitio | "More short levels · 1h change −16" |
| Giros recientes | ▼ Bearish 12-01 09:20 · ▲ Bullish 11-30 17:10 · ▼ Bearish 11-30 00:22 (hora del sitio, UTC-3) → 12:20, 20:10 y 03:22 UTC |
| Conteo | ▲ Bullish turns 1 · ▼ Bearish turns 2 |

> Frase del sitio, transcrita: *"CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals."* **El giro del CLLD no es señal.**

### Niveles clave dentro de ±2% (ordenados por fuerza)

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 60.202,1 | +2,00% | High leverage | 11,6 |
| Short | 60.167,5 | +1,94% | High leverage | 19,0 |
| Short | 60.098,4 | +1,83% | High leverage | 25,5 |
| Short | 60.063,9 | +1,77% | High leverage | 16,7 |
| Short | 60.029,3 | +1,71% | High leverage | 19,9 |
| *— Last price 59.020,9 —* | | | | |
| Long | 58.785,6 | −0,40% | Mid leverage | 89,0 |
| Long | 58.612,9 | −0,69% | Mid leverage | 90,9 |
| Long | 58.509,2 | −0,87% | Mid leverage | 63,5 |
| Long | 58.474,7 | −0,93% | Mid leverage | 78,1 |
| Long | 58.198,3 | −1,39% | Low leverage | 100,0 |

### Fuerza por banda de distancia

Totales: **Shorts 2.846 · Longs 2.321**

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 0 | **791** |
| 1–2% | 102 | 543 |
| 2–3% | 577 | 603 |
| 3–5% | **1.623** | 368 |
| 5–10% | 543 | 15 |

El panel cubre **sólo hasta ±10%**.

### Fuerza por tier de apalancamiento

Totales: **Shorts 2.846 · Longs 2.321 · Total 5.167**

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 1.005 | 484 |
| Mid leverage | 1.609 | 1.334 |
| Low leverage | 233 | 504 |

*Que los totales de "Strength by distance" y "By leverage tier" no coincidan es esperable (alcances distintos: el primero llega a ±10%, el segundo cuenta todos los niveles). En esta corrida coinciden en ambos lados, lo que no es anomalía ni tampoco obligatorio.*

### Top 3 zonas imán por lado (±10%)

**Shorts get liquidated**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 60.564,8 – 61.290,4 | +3,22% | 1.007 | 1,23% |
| 2 | 61.463,1 – 61.912,2 | +4,53% | 700 | 0,76% |
| 3 | 60.184,8 – 60.495,8 | +2,23% | 276 | 0,53% |

**Longs get liquidated**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 58.146,5 – 58.906,5 | −0,83% | 1.096 | 1,29% |
| 2 | 57.351,8 – 57.835,5 | −2,43% | 569 | 0,82% |
| 3 | 56.799,1 – 57.351,8 | −3,33% | 250 | 0,94% |

### Balance de campo cercano (±3%)

| Métrica | Valor |
|---|---|
| Longs | **74%** · 1.938 |
| Shorts | 26% · 665 |
| Lectura del sitio | "Heavier on longs: a down-move would be amplified by long liquidations" |
| **Cambio del share de cortos vs 24h** | **−23 puntos** |
