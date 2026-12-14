---
schema: 3
doc: liquidaciones
fecha: 2026-12-03
captura_utc_inicio: 2026-12-03T21:43:55Z
captura_utc_fin: 2026-12-03T21:45:17Z
btc_precio: 53850
viewport: 1600x1200
liq_1h_total: 56780000
liq_4h_total: 243460000
liq_4h_long: 128190000
liq_4h_short: 115270000
liq_12h_total: 1490000000
liq_24h_total: 2800000000
liq_24h_long: 2220000000
liq_24h_short: 577920000
liq_24h_long_pct: 79.3
liq_1h_share_24h: 2.02
liq_btc_24h: 1761580000
liq_eth_24h: 521890000
liq_acciones_tokenizadas_24h: 48897060
liq_metales_24h: 9910000
liq_traders_24h: 326180
liq_orden_mayor_usd: 42110000
liq_orden_mayor_venue: Hyperliquid
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 54121.00
liq_exchange_mayor_cuota: 37.0
liq_top50_piso: 1120000000
liq_24h_entra_top50: true
liqmap_modelo: "Model 1 · BTCUSDT · Binance · 24 hour"
liqmap_total_abierto: 2300000000
liqmap_longs_abajo: 521600000
liqmap_longs_pct: 23
liqmap_shorts_arriba: 1780000000
liqmap_shorts_pct: 77
liqmap_nivel_mayor_usd: 122000000
liqmap_nivel_mayor_precio: 55880
liqmap_liquidado_24h: null
liqmap_liquidado_24h_longs: null
liqmap_liquidado_24h_shorts: null
liqmap_primer_arriba_dist_pct: 3.86
liqmap_primer_abajo_dist_pct: -0.85
liqmap_ratio_cercania: 0.22
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "55721.0-56185.2"
liqlevels_iman_short_dist_pct: 3.91
liqlevels_iman_short_fuerza: 129
liqlevels_iman_long_rango: "51125.9-51265.2"
liqlevels_iman_long_dist_pct: -4.89
liqlevels_iman_long_fuerza: 127
liqlevels_campo_cercano_longs_pct: 48
liqlevels_campo_cercano_short_cambio_24h_pts: 15
liqlevels_fuerza_shorts_total: 1180
liqlevels_fuerza_longs_total: 1067
liqlevels_fuerza_shorts_total_tier: 2266
liqlevels_fuerza_longs_total_tier: 1067
liqlevels_clld: 240
liqlevels_clld_ultimo_giro: 2026-12-03T19:29Z
anomalias:
  - "sesion de CoinGlass cerrada: en C2 el campo 'Liquidated in 24h' muestra 'Sign in' y su reparto longs/shorts aparece como '— / —'. liqmap_liquidado_24h, liqmap_liquidado_24h_longs y liqmap_liquidado_24h_shorts = null"
  - "liq_metales_24h cubre solo XAU ($3.23M long + $6.68M short = $9.91M): XAG no aparece en la pagina 1 del ranking por activo de C1 (la tabla tiene 50 paginas) aunque si figura en el heatmap por activo. Valor PARCIAL"
  - "la tabla de Exchange Liquidations de C1 viene en su ventana por defecto de 4h, no 24h; se transcribe como 4h. liq_exchange_mayor_cuota (Binance 37.0%) proviene del panel '24h liquidation breakdown', que si es de 24h"
  - "C3 Top Liquidation Events: la tabla renderiza 52 filas, no 50. liq_top50_piso usa la fila 50 (2021-02-09, $1.12B) como pide el metodo"
  - "el bloque 'Top 10 Liquidation Events' embebido en C1 viene vacio (sin filas); los datos se toman de C3"
# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass — Liquidaciones · 2026-12-03

- Fecha (America/New_York al inicio de la captura): 2026-12-03
- Hora local del sitio (UTC-3): 18:43 – 18:45
- Ventana UTC de captura: 2026-12-03T21:43:55Z – 2026-12-03T21:45:17Z
- Método: extracción por JavaScript sobre el DOM, viewport 1600x1200. La tabla de Liquidation Levels está armada con divs y se leyó con `__txt`.
- Anomalías: 5 (ver frontmatter). Lo liquidado efectivamente en 24 h según el mapa de precio no fue legible por sesión cerrada.

## Síntesis de liquidaciones

- $2.80B liquidados en 24 h, 79.3% del lado largo ($2.22B contra $577.92M). Es la purga más grande desde el 18-ago-2026 y entraría alrededor del puesto 8 del registro histórico, cuyo piso de top-50 es $1.12B.
- La purga ya se está apagando: la última hora aporta **$56.78M, el 2.02% del total de 24 h**, menos de la mitad del 4.17% que correspondería a un reparto uniforme. Y se dio vuelta de lado: en la última hora los cortos ($44.93M) pagaron casi cuatro veces más que los largos ($11.86M).
- El orden de magnitud por ventana lo confirma: 12 h acumulan $1.49B (de los cuales $994M de largos) y 4 h sólo $243M, ya casi equilibrados (long 52.6%). El grueso de la liquidación de largos ocurrió hace entre 4 y 12 horas.
- BTC concentra $1.76B (63% del total) con 82.9% de largos; ETH suma $521.89M. La orden individual mayor fue un **largo de $42.11M en Hyperliquid BTC-USD a $54,121**, y Binance se llevó el 37.0% de la cuota de 24 h.
- Las acciones tokenizadas aportan **$48.90M** en 24 h (SNDK $19.42M, SOXL $15.26M, SKHYNIX $6.29M, NVDA $5.86M, MU $2.06M) y en casi todas el lado liquidado fue el **corto**, consistente con el salto de precio de semis de hoy.
- El mapa de precio queda cargado hacia arriba: $2.30B de niveles abiertos, con **77% de cortos arriba ($1.78B)** contra 23% de largos abajo ($521.6M). El nivel individual mayor es $122.0M en 55,880, a +3.86%.
- Pero la cercanía es la contraria: el primer nivel de largos está a **−0.85%** (53,342, $54.4M) y el primer nivel de cortos a **+3.86%**, con `liqmap_ratio_cercania` en **0.22**. El riesgo inmediato está cuatro veces más cerca que el combustible de arriba.
- C4 matiza eso mismo en su propia escala: el campo cercano de ±3% está balanceado (longs 48%, shorts 52%), pero la cuota de cortos subió **+15 puntos en 24 h**. La asimetría hacia arriba es nueva, no estructural.

## C1 · Liquidaciones

- URL: https://www.coinglass.com/liquidations
- Captura: 2026-12-03T21:43:55Z (sitio 18:43)

Totales por ventana:

| Ventana | Total | Long | Short | Verificación long+short |
|---|---|---|---|---|
| 1h Rekt | $56.78M | $11.86M | $44.93M | $56.79M → **pasa** |
| 4h Rekt | $243.46M | $128.19M | $115.27M | $243.46M → **pasa** |
| 12h Rekt | $1.49B | $994.44M | $494.47M | $1.4889B → **pasa** |
| 24h Rekt | $2.80B | $2.22B | $577.92M | $2.798B → **pasa** |

Heatmap por activo (24h): BTC $1.76B (Long 82.9%) · ETH $521.89M (Long 79.3%) · Other $89.19M · SOL $76.27M · ZEC $62.15M · XRP $35.01M. Siguen en la grilla sin cifra propia: HYPE, SNDK, SOXL, NEAR, STRK, XAU, DOGE, BNB, EVAA, XYZ:SOXL, SKHYNIX, XYZ:ANT, 1000PEPE, NVDA, KORU, ANT, RIVER, SUI, TRUMP, ADA, ASTER, FIL, MEME, ENA, UNI, LINK, XAG, SOXS, XMR, SNXX, WLD, AVAX, PUMP, LTC, PEPE, ANTHROPIC, TAO, MSTR, FIGHT, AAVE, ALGO, MU, CL, BCH.

Frase del sitio: "in the past 24 hours, 326.180 traders liquidated. Total liquidations were $2.80B. The largest observed liquidation order was on Hyperliquid - BTC-USD, valued at $42.11M."

| Campo | Valor |
|---|---|
| Traders liquidados 24h | 326,180 |
| 24h breakdown | Long 79.3% · Short 20.7% |
| Largest exchange share (24h) | Binance 37.0% |
| Largest observed order (24h) | $42.11M · Hyperliquid · BTC-USD · **Long** · $54,121.00 |

Exchange Liquidations (**ventana por defecto 4h**, no 24h):

| Exchange | Liquidations | Long | Short | Market share | Long/Short |
|---|---|---|---|---|---|
| All | $243.46M | $128.19M | $115.27M | 100.0% | 52.6% Long |
| Binance | $99.34M | $54.24M | $45.10M | 40.8% | 54.6% Long |
| Hyperliquid | $54.51M | $31.93M | $22.58M | 22.4% | 58.6% Long |
| Bybit | $26.19M | $14.30M | $11.88M | 10.8% | 54.6% Long |
| OKX | $20.18M | $9.79M | $10.39M | 8.3% | 51.5% Short |
| Gate | $16.70M | $7.17M | $9.53M | 6.9% | 57.0% Short |
| Bitget | $15.03M | $4.62M | $10.40M | 6.2% | 69.2% Short |
| HTX | $8.82M | $4.41M | $4.41M | 3.6% | 50.0% Short |
| Aster | $1.49M | $1.11M | $377.64K | 0.6% | 74.6% Long |
| Lighter | $1.18M | $585.01K | $594.32K | 0.5% | 50.4% Short |
| Bitfinex | $39.09K | $28.19K | $10.90K | 0.0% | 72.1% Long |

Live Liquidations (contexto, 30m): $17.04M en 1004 órdenes, 23 minutos de datos, "May be below the market total". Updated 18:43:41 (sitio) = 2026-12-03T21:43:41Z.

### Tabla por activo y ventana (Liquidation Value, página 1 de 50)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $53850 | -9.03% | $9.01M | $20.63M | $92.64M | $60.83M | $653.56M | $269.72M | $1.46B | $301.58M |
| 2 | ETH | $1640.63 | -1.10% | $1.42M | $12.11M | $13.00M | $24.56M | $178.43M | $94.33M | $414.05M | $107.84M |
| 3 | SOL | $69.54 | -3.04% | $80.59K | $1.23M | $2.56M | $2.59M | $32.05M | $9.06M | $65.83M | $10.43M |
| 4 | HYPE | $65.17 | -0.80% | $6.69K | $215.62K | $346.92K | $429.85K | $9.62M | $2.80M | $18.53M | $3.15M |
| 5 | ZEC | $934.11 | +19.95% | $292.44K | $2.52M | $1.70M | $9.78M | $13.08M | $28.56M | $31.74M | $30.42M |
| 6 | XRP | $0.8692 | -6.87% | $45.91K | $195.13K | $5.25M | $952.21K | $15.35M | $2.47M | $31.35M | $3.66M |
| 7 | XAU | $3738.95 | +1.97% | $186.18K | $619.30K | $265.93K | $810.43K | $1.21M | $5.53M | $3.23M | $6.68M |
| 8 | ANT | $121.34 | +7.57% | $14.81K | $165.80K | $47.92K | $251.58K | $358.50K | $2.81M | $451.66K | $4.87M |
| 9 | NVDA | $150.69 | -0.86% | $15.53K | $16.89K | $348.92K | $49.08K | $4.16M | $312.19K | $5.39M | $474.57K |
| 10 | SOXL | $47.96 | +14.31% | $20.72K | $290.88K | $327.44K | $525.98K | $2.85M | $7.26M | $4.72M | $10.54M |
| 11 | BNB | $523.56 | -6.91% | $3.28K | $37.65K | $555.52K | $178.86K | $5.25M | $371.53K | $8.91M | $475.87K |
| 12 | SPCX | $139.12 | -0.01% | $1.97K | $173.49 | $15.67K | $1.22K | $241.06K | $274.25K | $522.06K | $462.53K |
| 13 | NEAR | $3.461 | +5.46% | $12.94K | $53.59K | $549.05K | $224.04K | $1.98M | $2.60M | $10.19M | $3.45M |
| 14 | DOGE | $0.05704 | -2.50% | $8.84K | $193.18K | $446.70K | $240.51K | $3.40M | $969.23K | $8.59M | $1.24M |
| 15 | GOOGL | $292.49 | +0.28% | $3.93K | $0 | $5.30K | $5.87K | $203.88K | $6.86K | $349.40K | $8.51K |
| 16 | SP500 | $7408.3 | +0.13% | $0 | $3.60K | $0 | $3.60K | $415.06 | $3.60K | $415.06 | $4.44K |
| 17 | XAUT | $3715 | +1.76% | $4.26K | $4.43K | $14.62K | $7.21K | $166.77K | $353.09K | $209.69K | $386.50K |
| 18 | MU | $771.43 | +7.30% | $55.24K | $252.72K | $87.45K | $303.34K | $381.00K | $826.65K | $694.11K | $1.37M |
| 19 | SKHYNIX | $1067.04 | +9.71% | $0 | $1.05M | $11.12K | $1.24M | $114.33K | $3.64M | $358.38K | $5.93M |
| 20 | SNDK | $105.68 | +18.59% | $37.72K | $2.48M | $612.17K | $4.42M | $2.01M | $14.55M | $2.67M | $16.75M |

Agregados calculados de esta tabla:

- `liq_btc_24h` = $1.46B + $301.58M = **$1,761,580,000** (coincide con el $1.76B del heatmap).
- `liq_eth_24h` = $414.05M + $107.84M = **$521,890,000** (coincide con el heatmap).
- `liq_acciones_tokenizadas_24h` = NVDA $5.86M + SOXL $15.26M + SNDK $19.42M + SKHYNIX $6.29M + MU $2.06M = **$48,897,060**. No hay filas `XYZ:*` en la página 1.
- `liq_metales_24h` = XAU $3.23M + $6.68M = **$9,910,000**. **Parcial**: XAG no aparece en la página 1.

## C2 · Liquidation Heatmap por precio

- URL: https://www.coinglass.com/LiquidationHeatMap/BTC
- Captura: 2026-12-03T21:44:32Z
- Cabecera: **Model 1 · BTCUSDT · Binance · Range 24 hour** · Updated 18:44 (sitio) = 2026-12-03T21:44Z · Intensity ≥0% · 0 – ≤100% · 122.0M

Niveles clave, cuatro arriba y cuatro abajo:

| Lado | Precio | Tamaño | Distancia |
|---|---|---|---|
| Above · short liquidations | 57,838 | $66.3M | +7.50% |
| Above · short liquidations | 57,548 | $59.1M | +6.96% |
| Above · short liquidations | 56,460 | $61.0M | +4.94% |
| Above · short liquidations | **55,880** | **$122.0M** | **+3.86%** ← primero arriba |
| Below · long liquidations | **53,342** | **$54.4M** | **−0.85%** ← primero abajo |
| Below · long liquidations | 52,254 | $50.9M | −2.88% |
| Below · long liquidations | 50,804 | $47.6M | −5.57% |
| Below · long liquidations | 50,514 | $29.6M | −6.11% |

Market overview:

| Campo | Valor |
|---|---|
| Open liquidation levels (total) | $2.30B |
| Longs (below price) | $521.6M — 23% |
| Shorts (above price) | $1.78B — 77% |
| **Liquidated in 24h** | **"Sign in"** → `null` (sesión cerrada) |
| of which longs / shorts | "— / —" → `null` |
| Largest single level | $122.0M |
| Price step / column period | 72.52 / 5m |

## C3 · Top Liquidation Events

- URL: https://www.coinglass.com/pro/futures/liquidation-events
- Captura: 2026-12-03T21:44:55Z
- Tabla histórica de los mayores eventos; casi no cambia entre corridas.

| Ranking | Fecha | Liquidaciones | Long | Short | Liq. Traders | BTC Amplitude (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 50 | 2021-02-09 | **$1.12B** | $908.31M | $208.38M | 186.62K | 8.18 | - |

El total de 24 h de hoy ($2.80B) **supera** el piso de la fila 50 ($1.12B) → `liq_24h_entra_top50: true`. Por tamaño quedaría alrededor del puesto 8, entre 2026-08-18 ($2.99B) y la fila siguiente.

Filas de referencia del tramo medio-alto del registro, para contexto del tamaño de hoy: 4 · 2021-02-21 $4.10B · 5 · 2021-09-06 $3.65B · 6 · 2025-09-21 $3.62B · 7 · 2021-02-22 $3.15B · 8 · 2026-08-18 $2.99B ($248.10M long / $2.74B short, 175.06K traders, amplitud 9.76).

La tabla renderiza 52 filas, no 50: las filas 51 (2021-04-12, $1.12B) y 52 (2024-12-04, $1.10B) también se muestran. El piso declarado se toma de la fila 50 como pide el método.

## C4 · Liquidation Levels

- URL: https://www.coinglass.com/liquidation-levels/BTC
- Captura: 2026-12-03T21:45:17Z
- Vista por defecto: **3D · 1m** · Binance BTCUSDT · Last price 53,837.3 (−8.77% 24h)

Zonas imán más cercanas:

| Lado | Rango | Distancia | Fuerza |
|---|---|---|---|
| Nearest short magnet zone | 55,721.0 – 56,185.2 | +3.91% | 129 |
| Nearest long magnet zone | 51,125.9 – 51,265.2 | −4.89% | 127 |

CLLD · Cumulative Liquidation Levels Delta:

| Campo | Valor |
|---|---|
| CLLD | **+240** |
| Último giro | ▲ Bullish turn · 12-03 16:29 (sitio) = **2026-12-03T19:29Z** |
| Giro previo | ▼ Bearish turn · 12-01 09:20 (sitio) = 2026-12-01T12:20Z |
| Lectura del sitio | "More long levels · 1h change +290" |
| Giros en la vista | ▲ 1 · ▼ 1 |

Frase del sitio, transcrita: "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." **El giro del CLLD no es señal.**

Niveles clave ±2% (ordenados por fuerza):

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 54,815.9 | +1.82% | High leverage | 3.1 |
| Short | 54,676.7 | +1.56% | Mid leverage | 6.8 |
| Short | 54,630.3 | +1.47% | High leverage | 22.4 |
| Short | 54,583.8 | +1.39% | Mid leverage | 4.2 |
| Short | 54,444.6 | +1.13% | High leverage | 4.7 |
| **Last price 53,837.3** | | | | |
| Long | 53,237.8 | −1.11% | High leverage | 24.1 |
| Long | 53,005.7 | −1.54% | Mid leverage | 23.1 |
| Long | 52,773.7 | −1.98% | High leverage | 50.6 |

Strength by distance (cubre solo hasta ±10%) — Shorts **1,180** · Longs **1,067**:

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 0 | 0 |
| 1–2% | 49 | 98 |
| 2–3% | 141 | 75 |
| 3–5% | 231 | 209 |
| 5–10% | 759 | 686 |

By leverage tier (cuenta todos los niveles) — Shorts **2,266** · Longs **1,067** · Total 3,333:

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 903 | 353 |
| Mid leverage | 1,245 | 507 |
| Low leverage | 117 | 207 |

Que los totales de "Strength by distance" (1,180 / 1,067) y de "By leverage tier" (2,266 / 1,067) no coincidan del lado short **es esperable**: tienen alcances distintos (±10% contra todos los niveles). **No es anomalía.**

Magnet zones, top 3 por lado dentro de ±10%:

| Lado | # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|---|
| Shorts get liquidated | 1 | 56,324.4 – 56,835.0 | +5.12% | 200 | 0.95% |
| Shorts get liquidated | 2 | 55,721.0 – 56,185.2 | +3.91% | 129 | 0.86% |
| Shorts get liquidated | 3 | 57,624.0 – 57,902.5 | +7.30% | 127 | 0.52% |
| Longs get liquidated | 1 | 50,522.5 – 50,754.6 | −5.94% | 247 | 0.43% |
| Longs get liquidated | 2 | 51,125.9 – 51,265.2 | −4.89% | 127 | 0.26% |
| Longs get liquidated | 3 | 50,012.0 – 50,197.6 | −6.94% | 82 | 0.34% |

Near-field balance (fuerza abierta dentro de ±3% del precio):

| Campo | Valor |
|---|---|
| Longs | 48% · 173 |
| Shorts | 52% · 190 |
| Lectura del sitio | "Balanced: neither side adds much fuel to a move" |
| Cambio vs 24h | **short share +15 pts** |

## Verificaciones y derivados

Aritmética:

- 1h: $11.86M + $44.93M = $56.79M vs $56.78M → **pasa**.
- 4h: $128.19M + $115.27M = $243.46M → **pasa** (exacto).
- 12h: $994.44M + $494.47M = $1.4889B vs $1.49B → **pasa**.
- 24h: $2.22B + $577.92M = $2.798B vs $2.80B → **pasa**.
- BTC long% del heatmap: $1.46B / $1.7616B = **82.86%** vs 82.9% declarado → **pasa**.
- 24h long%: $2.22B / $2.80B = **79.3%** vs 79.3% declarado → **pasa**.
- C2 longs + shorts: $521.6M + $1.78B = **$2.3016B** vs total $2.30B declarado → **pasa**. Porcentajes 23% + 77% = 100% → **pasa**.
- C4 Strength by distance, shorts: 0+49+141+231+759 = **1,180** → **pasa**. Longs: 0+98+75+209+686 = **1,068** vs 1,067 → **pasa**.
- C4 By leverage tier, shorts: 903+1,245+117 = **2,265** vs 2,266 → **pasa**. Longs: 353+507+207 = **1,067** → **pasa** (exacto).

Cruzada entre páginas:

- Liquidaciones 24h: A1 barra superior $2,805,445,693 (21:36Z) vs C1 $2.80B (21:43Z) → divergencia ~0.2%, por debajo del 5%. **Sin anomalía.**

Derivados:

- `liq_1h_share_24h` = liq 1h / liq 24h × 100 = $56.78M / $2,805,445,693 × 100 = **2.02**. El reparto uniforme sería 4.17: por debajo de ese valor, **la purga se está apagando**.
- `liqmap_ratio_cercania` = distancia % del primer nivel en contra del largo (abajo) / distancia % del primer nivel a favor (arriba) = 0.85 / 3.86 = **0.22**. Menor a 1: **el riesgo está más cerca que el premio**.
