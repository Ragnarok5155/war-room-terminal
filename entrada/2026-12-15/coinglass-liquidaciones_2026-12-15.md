---
schema: 3
doc: liquidaciones
fecha: 2026-12-15
captura_utc_inicio: 2026-12-15T21:42
captura_utc_fin: 2026-12-15T21:43
btc_precio: 45239
viewport: 1600x1200
liq_1h_total: 8390000
liq_4h_total: 49350000
liq_4h_long: 16030000
liq_4h_short: 33320000
liq_12h_total: 230130000
liq_24h_total: 720660000
liq_24h_long: 527460000
liq_24h_short: 193210000
liq_24h_long_pct: 73.2
liq_1h_share_24h: 1.16
liq_btc_24h: 426470000
liq_eth_24h: 109950000
liq_acciones_tokenizadas_24h: 11495810
liq_metales_24h: 6376630
liq_traders_24h: 130448
liq_orden_mayor_usd: 14420000
liq_orden_mayor_venue: Hyperliquid
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 45032.00
liq_exchange_mayor_cuota: 34.5
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1"
liqmap_total_abierto: 949300000
liqmap_longs_abajo: 494100000
liqmap_longs_pct: 52
liqmap_shorts_arriba: 455200000
liqmap_shorts_pct: 48
liqmap_nivel_mayor_usd: 47400000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: 90200000
liqmap_liquidado_24h_longs: 56000000
liqmap_liquidado_24h_shorts: 34200000
liqmap_primer_arriba_dist_pct: 1.33
liqmap_primer_abajo_dist_pct: -0.51
liqmap_ratio_cercania: 0.38
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "46152.1-46462.7"
liqlevels_iman_short_dist_pct: 2.27
liqlevels_iman_short_fuerza: 574
liqlevels_iman_long_rango: "44319.5-44599.0"
liqlevels_iman_long_dist_pct: -1.77
liqlevels_iman_long_fuerza: 358
liqlevels_campo_cercano_longs_pct: 44
liqlevels_campo_cercano_short_cambio_24h_pts: 1
liqlevels_fuerza_shorts_total: 3456
liqlevels_fuerza_longs_total: 1575
liqlevels_fuerza_shorts_total_tier: 3488
liqlevels_fuerza_longs_total_tier: 1575
liqlevels_clld: -279
liqlevels_clld_ultimo_giro: "2026-12-14T15:52 alcista"
anomalias:
  - "C2 no expone el precio del nivel individual mayor ($47,4M) en el DOM, solo su tamaño: liqmap_nivel_mayor_precio va null."
  - "C1: SNDK y SKHYNIX aparecen en el heatmap por activo pero no tienen cifras en la tabla top-20, con lo que liq_acciones_tokenizadas_24h (11.495.810) suma solo NVDA, SOXL y MU y es un piso, no el total."
  - "C1: la tabla 'Exchange Liquidations' estaba en la ventana de 4h (vista por defecto del sitio), no en 24h; se transcribe como 4h."
  - "C1: el bloque 'Top 10 Liquidation Events' viene vacío ('No matching data'), como estaba previsto."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);
# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*,
# libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h,
# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra
# oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las
# vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están
# en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Liquidaciones · 2026-12-15

- **Hora local de captura:** 18:42 – 18:43 (UTC-3)
- **Ventana UTC:** 2026-12-15T21:42 / 2026-12-15T21:43
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200.
- **Anomalías:** 4 (ver frontmatter).

## Síntesis de liquidaciones

- **$720,66M liquidados en 24 h, 73,2% del lado largo** (527,46M contra 193,21M). BTC aporta $426,47M de eso, con 72,4% de largos. Es una purga de largos, no de cortos.
- **La purga se está apagando, y con fuerza.** `liq_1h_share_24h` = **1,16** contra un reparto uniforme de 4,17: la última hora aportó una cuarta parte de lo que le tocaría. Las ventanas lo confirman en cadena: 24h $720,66M → 12h $230,13M → 4h $49,35M → 1h $8,39M.
- **El lado dominante se dio vuelta dentro de la ventana.** En 24 h el 73,2% fue largo, pero en 4 h el 67,5% fue **corto** ($33,32M contra $16,03M) y en 12 h el 61,8% también corto. El daño a los largos ocurrió en las primeras horas de la ventana; desde entonces los que vienen siendo barridos son los cortos.
- **El mapa de liquidaciones abiertas está casi balanceado: $949,3M, longs 52% / shorts 48%.** Pero la cercanía no lo está: `liqmap_ratio_cercania` = **0,38**, es decir el primer nivel en contra del largo (−0,51%, $33,6M) está casi tres veces más cerca que el primero a favor (+1,33%, $27,7M). El riesgo está más cerca que el premio para quien esté largo.
- C4 lee lo mismo desde otro ángulo y, en la banda de ±3%, lo lee al revés: **campo cercano 56% shorts / 44% longs**, con la cuota de cortos +1 punto contra 24 h atrás. En esa banda un movimiento al alza sería amplificado por liquidaciones de cortos.
- La zona imán de cortos más cercana (46.152–46.463, +2,27%, fuerza 574) es **más fuerte y está más lejos** que la de largos (44.320–44.599, −1,77%, fuerza 358). En el agregado de ±10% la asimetría es grande: shorts 3.456 contra longs 1.575 de fuerza, más de 2:1.
- El CLLD está en −279 ("más niveles cortos") con un giro alcista el 12-14 12:52 (sitio) = **2026-12-14T15:52 UTC**. El sitio advierte que sus giros aciertan "más o menos la mitad de las veces": **el giro del CLLD no es señal.**
- La mayor orden observada fue de $14,42M en Hyperliquid, BTC-USD, largo, a $45.032 — exactamente el primer nivel de largos del mapa de C2. Hyperliquid concentró el 34,5% de las liquidaciones.
- Los $720,66M de hoy están muy por debajo del piso del registro histórico ($1,14B, puesto 50 de C3): este día no entra en el top 50.

## C1 · Liquidaciones

`https://www.coinglass.com/liquidations` · captura 2026-12-15T21:42Z

### Totales por ventana

| Ventana | Total | Long | Short |
|---|---|---|---|
| 1h Rekt | $8.39M | $7.71M | $673.63K |
| 4h Rekt | $49.35M | $16.03M | $33.32M |
| 12h Rekt | $230.13M | $87.97M | $142.16M |
| 24h Rekt | $720.66M | $527.46M | $193.21M |

**Verificaciones:** 1h 7,71 + 0,67363 = 8,38 ≈ 8,39 ✓ · 4h 16,03 + 33,32 = 49,35 ✓ · 24h 527,46 + 193,21 = 720,67 ≈ 720,66 ✓

**Derivado:** `liq_1h_share_24h` = 8,39 / 720,66 × 100 = **1,16** (reparto uniforme = 4,17; por debajo → la purga se está apagando).

### Heatmap por activo (24h)

BTC $426,47M (Long 72,4%) · ETH $109,95M (Long 66,7%) · Other $37,05M (Long 78,6%) · ZEC $26,79M · SOL $16,65M · EDEN $6,74M · HYPE $6,15M

Resto del heatmap sin cifras en el DOM: XRP, NVDA, SNDK, SOXL, XYZ:NVDA, STRK, XYZ:SKHX, XAU, XYZ:SP500, NEAR, DOGE, BNB, XAG, 1000PEPE, KORU, XYZ:EWY, O, SKHYNIX, ARK, SUI, ENA, FIL, ANT, LINK, BANK, SNXX, IO:EWY, FRAX, PEPE, MANTRA, ANTHROPIC, WLD, EWY, RIVER, BR, MEME, XYZ:ANT, ADA, TRUMP, BTW, ONDO, CFG, MU.

**Verificación BTC long%:** 308,96 / 426,46 = 72,45% vs 72,4% declarado ✓

### Frase del sitio

> "According to CoinGlass, in the past 24 hours, 130.448 traders liquidated. Total liquidations were $720.66M. The largest observed liquidation order was on Hyperliquid - BTC-USD, valued at $14.42M."

- 24h breakdown: Long 73,2% · Short 26,8%
- Largest exchange share: **Hyperliquid 34,5%**
- Largest observed order 24h: **$14,42M · Hyperliquid · BTC-USD · Long · $45.032,00**

### Exchange Liquidations (ventana 4h, vista por defecto)

| Exchange | Liquidaciones | Long | Short | Cuota | Long/Short |
|---|---|---|---|---|---|
| All | $49.35M | $16.03M | $33.32M | 100.0% | 67.5% Short |
| Binance | $19.20M | $6.22M | $12.99M | 38.9% | 67.6% Short |
| Hyperliquid | $9.81M | $2.86M | $6.95M | 19.9% | 70.9% Short |
| OKX | $6.30M | $2.72M | $3.58M | 12.8% | 56.8% Short |
| Bybit | $4.30M | $1.50M | $2.80M | 8.7% | 65.1% Short |
| Gate | $3.98M | $893.54K | $3.09M | 8.1% | 77.5% Short |
| Bitget | $2.88M | $562.42K | $2.32M | 5.8% | 80.5% Short |
| HTX | $2.16M | $1.08M | $1.08M | 4.4% | 50.0% Long |
| Aster | $365.66K | $170.51K | $195.15K | 0.7% | 53.4% Short |
| Lighter | $344.21K | $23.88K | $320.33K | 0.7% | 93.1% Short |
| Bitfinex | $309.55 | $0 | $309.55 | 0.0% | 100.0% Short |

### Tabla por activo y ventana (top 20)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $45239 | -2.39% | $1.35M | $55.47K | $3.42M | $16.27M | $26.79M | $88.95M | $308.96M | $117.50M |
| 2 | ETH | $1404.96 | -1.25% | $193.92K | $22.02K | $1.80M | $9.23M | $12.20M | $27.13M | $73.37M | $36.58M |
| 3 | SOL | $55.71 | -1.21% | $51.90K | $1.40K | $746.65K | $437.49K | $2.36M | $1.21M | $14.93M | $1.72M |
| 4 | HYPE | $63.572 | +2.86% | $3.39K | $3.80K | $111.93K | $1.28M | $433.96K | $1.79M | $4.19M | $1.96M |
| 5 | ANT | $130.07 | +3.76% | $346.27 | $28.69K | $2.61K | $65.06K | $108.56K | $929.94K | $137.31K | $1.14M |
| 6 | XAU | $3712.01 | +1.22% | $12.25K | $263.65 | $44.03K | $463.33K | $764.47K | $885.85K | $2.92M | $1.36M |
| 7 | NVDA | $119.22 | -4.52% | $1.17M | $3.60K | $1.33M | $19.85K | $4.15M | $59.45K | $5.48M | $76.14K |
| 8 | ZEC | $631.68 | -4.09% | $25.52K | $16.95K | $91.86K | $1.41M | $5.07M | $2.43M | $23.46M | $3.34M |
| 9 | XRP | $0.7549 | -0.20% | $175.68 | $378.85 | $87.61K | $346.77K | $555.35K | $1.07M | $4.73M | $1.20M |
| 10 | BNB | $437.28 | -0.63% | $0 | $996.44 | $0 | $213.69K | $92.27K | $561.79K | $2.33M | $585.90K |
| 11 | SOXL | $30.55 | -3.51% | $952.39K | $13.21K | $1.12M | $369.24K | $2.91M | $1.26M | $3.82M | $1.47M |
| 12 | SPCX | $149.17 | +1.50% | $7.49K | $35.00K | $12.08K | $70.98K | $26.08K | $467.96K | $101.42K | $537.94K |
| 13 | NEAR | $2.361 | +1.16% | $6.08K | $0 | $6.87K | $172.12K | $344.57K | $396.89K | $3.12M | $451.62K |
| 14 | XAUT | $3691.74 | +1.23% | $273.39 | $0 | $273.39 | $19.97K | $10.39K | $38.45K | $26.41K | $58.28K |
| 15 | DOGE | $0.04494 | -3.27% | $1.87K | $0 | $14.59K | $74.28K | $433.37K | $167.40K | $3.00M | $261.74K |
| 16 | GOOGL | $263.18 | -1.79% | $76.29K | $0 | $100.58K | $0 | $200.23K | $0 | $360.31K | $3.41K |
| 17 | MU | $749.45 | -0.73% | $52.22K | $0 | $140.43K | $42.39K | $293.03K | $251.41K | $376.13K | $273.54K |
| 18 | SP500 | $6911 | -1.43% | $0 | $0 | $0 | $0 | $0 | $4.88K | $0 | $4.88K |
| 19 | XYZ100 | $25775 | -1.12% | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| 20 | XAG | $42.92 | +2.26% | $14.06K | $0 | $44.04K | $77.60K | $335.56K | $337.49K | $1.68M | $416.63K |

**Acciones tokenizadas 24h** (NVDA 5.556.140 + SOXL 5.290.000 + MU 649.670) = **$11.495.810**. Es un piso: SNDK y SKHYNIX figuran en el heatmap pero sin cifras en la tabla.

**Metales 24h** (XAU 4.280.000 + XAG 2.096.630) = **$6.376.630**

**Verificación cruzada A1 vs C1:** liquidaciones 24h $719.708.116 (A1, 21:35Z) vs $720,66M (C1, 21:42Z) → 0,13% de divergencia. Dentro de tolerancia.

**Top 10 Liquidation Events** del panel: "No matching data" (vacío, como estaba previsto).

## C2 · Liquidation Heatmap por precio

`https://www.coinglass.com/LiquidationHeatMap/BTC` · captura 2026-12-15T21:42Z

**Cabecera:** Binance BTCUSDT Liquidation Heatmap · **Model 1** · Pair BTCUSDT · Binance · Range **24 hour** · Updated 18:42 (sitio, UTC-3) = 2026-12-15T21:42 UTC

### Niveles clave

**Arriba · liquidaciones de cortos**

| Precio | Tamaño | Distancia |
|---|---|---|
| 47,443 | 12.9M | +4.82% |
| 47,319 | 8.0M | +4.54% |
| 47,152 | 14.6M | +4.18% |
| 46,903 | 7.9M | +3.63% |
| 46,737 | 14.0M | +3.26% |
| 46,529 | 32.8M | +2.80% |
| 46,238 | 40.0M | +2.16% |
| **45,864** | **27.7M** | **+1.33%** ← primero |

**Abajo · liquidaciones de largos**

| Precio | Tamaño | Distancia |
|---|---|---|
| **45,032** | **33.6M** | **-0.51%** ← primero |
| 44,866 | 30.0M | -0.87% |
| 44,575 | 40.7M | -1.52% |
| 44,409 | 21.8M | -1.89% |
| 44,118 | 16.1M | -2.53% |
| 43,453 | 36.8M | -4.00% |
| 43,286 | 19.6M | -4.36% |
| 43,037 | 25.3M | -4.92% |

### Market overview

- **Open liquidation levels (total): $949,3M**
- Longs (below price): $494,1M — **52%**
- Shorts (above price): $455,2M — **48%**
- **Liquidated in 24h: $90,2M**, de los cuales longs $56,0M / shorts $34,2M *(requiere sesión iniciada; la sesión estuvo activa)*
- Largest single level: **$47,4M** (el DOM no expone su precio)
- Price step / column period: 41,57 / 5m

**Verificaciones:** longs 494,1 + shorts 455,2 = 949,3 ✓ · liquidado 24h 56,0 + 34,2 = 90,2 ✓

**Derivado:** `liqmap_ratio_cercania` = |−0,51| / 1,33 = **0,38**. Menor a 1: el riesgo (primer nivel en contra del largo) está más cerca que el premio (primer nivel a favor).

## C3 · Top Liquidation Events

`https://www.coinglass.com/pro/futures/liquidation-events` · captura 2026-12-15T21:43Z

| # | Fecha | Liquidaciones | Long | Short | Liq. Traders | Amplitud BTC % | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| … | | | | | | | |
| 50 | 2021-03-30 | **$1.14B** | $843.07M | $293.42M | 173.46K | 5.1 | - |

**Piso del registro:** $1,14B. El total de 24 h de hoy ($720,66M) **no** lo supera → `liq_24h_entra_top50: false`.

## C4 · Liquidation Levels

`https://www.coinglass.com/liquidation-levels/BTC` · captura 2026-12-15T21:43Z

**Instrumento:** Binance BTCUSDT · vista por defecto **3D · 1m** · último precio 45.259,9 (−2,30% 24h)

### Zonas imán más cercanas

- **Nearest short magnet zone:** 46.152,1 – 46.462,7 · **+2,27%** · Strength **574**
- **Nearest long magnet zone:** 44.319,5 – 44.599,0 · **−1,77%** · Strength **358**

### CLLD · Cumulative Liquidation Levels Delta

- **CLLD: −279** ("More short levels") · cambio 1h: −11
- **Último giro: ▲ Bullish turn 12-14 12:52** (sitio, UTC-3) = **2026-12-14T15:52 UTC**
- Giro anterior: ▼ Bearish turn 12-13 22:03 (sitio) = 2026-12-14T01:03 UTC
- Giros alcistas 1 · Giros bajistas 1

> Frase del sitio, transcrita: "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." **El giro del CLLD no es señal.**

### Niveles clave dentro de ±2% (por fuerza)

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 46,167.6 | +2.01% | High leverage | 78.5 |
| Short | 46,043.4 | +1.73% | Mid leverage | 25.7 |
| Short | 45,981.3 | +1.59% | High leverage | 72.4 |
| Short | 45,950.2 | +1.53% | Mid leverage | 44.3 |
| Short | 45,919.1 | +1.46% | Mid leverage | 31.1 |
| — Last price 45,259.9 — | | | | |
| Long | 44,552.4 | -1.56% | Mid leverage | 45.1 |
| Long | 44,521.4 | -1.63% | High leverage | 43.8 |
| Long | 44,459.3 | -1.77% | High leverage | 78.9 |
| Long | 44,428.2 | -1.84% | High leverage | 47.4 |
| Long | 44,397.1 | -1.91% | High leverage | 39.4 |

### Strength by distance (cubre hasta ±10%)

**Shorts 3.456 · Longs 1.575**

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 1 | 89 |
| 1–2% | 347 | 385 |
| 2–3% | 615 | 298 |
| 3–5% | 824 | 534 |
| 5–10% | 1,668 | 269 |

### By leverage tier (cuenta todos los niveles)

**Shorts 3.488 · Longs 1.575 · Total 5.062**

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 1,339 | 566 |
| Mid leverage | 1,920 | 782 |
| Low leverage | 229 | 226 |

Que los totales de "Strength by distance" (3.456 / 1.575) y "By leverage tier" (3.488 / 1.575) no coincidan es esperable: tienen alcances distintos. **No es anomalía.**

### Magnet zones · top 3 por lado dentro de ±10%

**Shorts get liquidated**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 46,152.1 – 46,462.7 | +2.27% | 574 | 0.69% |
| 2 | 47,953.7 – 48,512.8 | +6.64% | 569 | 1.24% |
| 3 | 47,270.3 – 47,549.9 | +4.71% | 438 | 0.62% |

**Longs get liquidated**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 44,319.5 – 44,599.0 | -1.77% | 358 | 0.62% |
| 2 | 43,915.7 – 44,195.2 | -2.67% | 216 | 0.62% |
| 3 | 43,170.2 – 43,387.6 | -4.39% | 180 | 0.48% |

### Near-field balance (±3%)

- **Longs 44% · 772** · **Shorts 56% · 964**
- Lectura del sitio: "Heavier on shorts: an up-move would be amplified by short liquidations · short share +1 pts vs 24h ago"
