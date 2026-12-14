---
schema: 3
doc: liquidaciones
fecha: 2026-12-07
captura_utc_inicio: 2026-12-07T21:43:51
captura_utc_fin: 2026-12-07T21:45:12
btc_precio: 47489.5
viewport: 1600x1200
liq_1h_total: 5110000
liq_4h_total: 35850000
liq_4h_long: 16320000
liq_4h_short: 19540000
liq_12h_total: 296550000
liq_24h_total: 546150000
liq_24h_long: 298780000
liq_24h_short: 247370000
liq_24h_long_pct: 54.7
liq_1h_share_24h: 0.94
liq_btc_24h: 300400000
liq_eth_24h: 87990000
liq_acciones_tokenizadas_24h: 28299180
liq_metales_24h: 5509520
liq_traders_24h: 121168
liq_orden_mayor_usd: 6480000
liq_orden_mayor_venue: Gate
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 45681.34
liq_exchange_mayor_cuota: 35.5
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1 · BTCUSDT · Binance · 24 hour"
liqmap_total_abierto: 713600000
liqmap_longs_abajo: 383500000
liqmap_longs_pct: 54
liqmap_shorts_arriba: 330100000
liqmap_shorts_pct: 46
liqmap_nivel_mayor_usd: 49700000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: null
liqmap_liquidado_24h_longs: null
liqmap_liquidado_24h_shorts: null
liqmap_primer_arriba_dist_pct: +2.05
liqmap_primer_abajo_dist_pct: -1.04
liqmap_ratio_cercania: 0.51
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "48271.3-48882.6"
liqlevels_iman_short_dist_pct: +2.30
liqlevels_iman_short_fuerza: 392
liqlevels_iman_long_rango: "46617.2-46904.8"
liqlevels_iman_long_dist_pct: -1.60
liqlevels_iman_long_fuerza: 275
liqlevels_campo_cercano_longs_pct: 58
liqlevels_campo_cercano_short_cambio_24h_pts: -2
liqlevels_fuerza_shorts_total: 736
liqlevels_fuerza_longs_total: 2407
liqlevels_fuerza_shorts_total_tier: 736
liqlevels_fuerza_longs_total_tier: 3734
liqlevels_clld: 882
liqlevels_clld_ultimo_giro: 2026-12-05T03:17
anomalias:
  - "sesión de CoinGlass cerrada: C2 muestra 'Sign in' en lugar de 'Liquidated in 24h'. liqmap_liquidado_24h, liqmap_liquidado_24h_longs y liqmap_liquidado_24h_shorts = null"
  - "C2 publica el tamaño del nivel individual mayor ($49.7M) pero no su precio, y ese nivel no aparece en las listas de ±6%: liqmap_nivel_mayor_precio = null"
  - "liq_acciones_tokenizadas_24h es PARCIAL: suma NVDA 6.32546M + SOXL 11.91M + SNDK 8.81M + MU 1.25372M. SKHYNIX y las series XYZ:* (XYZ:NVDA, XYZ:TSLA, XYZ:SOXL, XYZ:MU, XYZ:MINIMAX, XYZ:BE, XYZ:XYZ100, XYZ:SNXX, XYZ:ANT, XYZ:CRWV) aparecen en el heatmap por activo pero sin valor en el DOM (solo los 10 primeros traen cifra) y no están en la página 1 de la tabla por activo. No se estimaron"
  - "el bloque 'Top 10 Liquidation Events' de C1 vuelve a venir vacío ('No matching data'), como en corridas anteriores"
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass — Liquidaciones · 2026-12-07

- Hora local de captura: 18:43–18:45 (UTC-3)
- Ventana UTC: 2026-12-07T21:43:51 / 2026-12-07T21:45:12
- Método: extracción por JavaScript sobre el DOM. Viewport 1600×1200.
- Anomalías: 4 (ver frontmatter). La principal: la sesión de CoinGlass está cerrada y bloquea "Liquidated in 24h" en C2.

## Síntesis de liquidaciones

- La purga **se está apagando**: `liq_1h_share_24h = 0,94` contra un reparto uniforme de 4,17. La última hora aportó $5,11 M de los $546,15 M de 24 h; las 12 h previas concentraron $296,55 M.
- El reparto de 24 h sigue inclinado a largos (**54,7% long / 45,3% short**, $298,78 M vs $247,37 M), pero en la ventana de 4 h se dio vuelta: **shorts 19,54 M vs longs 16,32 M**, coherente con el rebote de precio.
- BTC absorbió $300,40 M (55% del total), con el reparto invertido respecto del agregado: **short 55,9% / long 44,1%**.
- El mapa de liquidaciones de Binance (C2, Model 1, 24 h) tiene **$713,6 M de niveles abiertos**, 54% longs abajo y 46% shorts arriba, y el **riesgo está más cerca que el premio**: `liqmap_ratio_cercania = 0,51` — el primer nivel en contra del largo está a −1,04% y el primero a favor a +2,05%.
- C4 confirma la asimetría por el otro lado y la cuantifica: el **campo cercano ±3% es 58% longs / 42% shorts** (637 vs 458 de fuerza), con la cuota short cayendo 2 puntos en 24 h. Una caída se amplificaría con liquidaciones de largos.
- Pero los imanes no están simétricos: la **zona imán short más cercana está a +2,30% con fuerza 392** y la **long más cercana a −1,60% con fuerza 275**; la zona long de mayor fuerza (462) está a −4,29%. Arriba hay un imán más fuerte y más cerca.
- El contexto histórico pesa: el evento del **2026-12-03 ($3,67 B)** es el 5.º mayor de la historia registrada por CoinGlass. El piso del Top 50 es **$1,14 B** y el total de hoy ($546,15 M) no lo alcanza.
- Toda la aritmética de ventanas cierra (ver verificaciones en C1); nada de lo marcado como anomalía se usa como evidencia arriba.

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations · Captura: 2026-12-07T21:43:51 UTC

### Totales por ventana

| Ventana | Total | Long | Short | Verificación long+short |
|---|---|---|---|---|
| 1h Rekt | $5.11M | $4.25M | $856.50K | 5.1065 ≈ 5.11 ✓ |
| 4h Rekt | $35.85M | $16.32M | $19.54M | 35.86 ≈ 35.85 ✓ |
| 12h Rekt | $296.55M | $203.23M | $93.33M | 296.56 ≈ 296.55 ✓ |
| 24h Rekt | $546.15M | $298.78M | $247.37M | 546.15 ✓ |

- Reparto 24 h: Long **54,7%** · Short 45,3%. Verificación: 298,78/546,15 = 54,71% ✓
- `liq_1h_share_24h` = 5,11 / 546,15 × 100 = **0,94** (reparto uniforme = 4,17 → la purga se está apagando)
- Frase del sitio: "in the past 24 hours, **121.168 traders** liquidated. Total liquidations were **$546.15M**. The largest observed liquidation order was on **Gate - BTC_USDT, valued at $6.48M**."
- Largest observed order · 24h: **$6,48 M · Gate · BTC_USDT · Long · $45.681,34**
- Largest exchange share: **Binance 35,5%** (ventana 24 h)

### Heatmap por activo (ventana 24h)

| Activo | Liquidación 24h | Sesgo |
|---|---|---|
| BTC | $300.40M | Short 55.9% |
| ETH | $87.99M | Long 53.7% |
| Other | $24.05M | Long 74.3% |
| SOL | $15.16M | - |
| ZEC | $14.57M | - |
| SOXL | $11.92M | - |
| STRK | $9.13M | - |
| SNDK | $8.81M | - |
| NVDA | $6.33M | - |
| XRP | $5.46M | - |

Verificación BTC long%: 132,62 / 300,39 = **44,15%** → el heatmap declara Short 55,9% (= long 44,1%). ✓

Resto del heatmap sin cifra en el DOM (solo nombres, por orden de tamaño): POWER, XAU, HYPE, XYZ:NVDA, XYZ:TSLA, ZETA, DOGE, SPCX, BNB, SKHYNIX, TSLA, NEAR, XYZ:SOXL, SNXX, 1000PEPE, PEPE, XAG, PIEVERSE, AVAAI, XYZ:MU, MU, KORU, BLESS, SOXS, ANT, MINIMAX, BTW, XYZ:MINIMAX, CKB, CL, XYZ:BE, AZTEC, ALGO, XYZ:XYZ100, XYZ:SNXX, XYZ:ANT, XYZ:CRWV, ESP, ANTHROPIC, SUI.

### Exchange Liquidations (ventana 4h, la que trae la tabla por defecto)

| Exchange | Liquidaciones | Long | Short | Cuota | Long/Short |
|---|---|---|---|---|---|
| All | $35.85M | $16.32M | $19.54M | 100.0% | 54.5% Short |
| Binance | $13.77M | $6.92M | $6.85M | 38.4% | 50.3% Long |
| Hyperliquid | $7.69M | $3.15M | $4.54M | 21.4% | 59.1% Short |
| Gate | $4.56M | $1.65M | $2.91M | 12.7% | 63.9% Short |
| OKX | $3.92M | $2.29M | $1.63M | 10.9% | 58.5% Long |
| Bybit | $3.38M | $1.39M | $1.99M | 9.4% | 58.9% Short |
| Bitget | $1.76M | $544.49K | $1.22M | 4.9% | 69.1% Short |
| HTX | $417.03K | $208.51K | $208.51K | 1.2% | 50.0% Long |
| Aster | $218.20K | $89.40K | $128.80K | 0.6% | 59.0% Short |
| Lighter | $130.23K | $71.67K | $58.56K | 0.4% | 55.0% Long |
| Bitfinex | $0 | — | — | 0.0% | — |

Verificación: suma de cuotas = 99,9% ✓

### Tabla por activo y ventana (incluye acciones tokenizadas y metales)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47489.5 | +1.91% | $1.31M | $287.62K | $4.34M | $12.82M | $90.60M | $61.23M | $132.62M | $167.77M |
| 2 | ETH | $1448.06 | +0.40% | $1.77M | $88.86K | $2.53M | $2.97M | $25.67M | $13.39M | $47.25M | $40.75M |
| 3 | SOL | $59.24 | -4.14% | $355.72K | $31.68 | $1.76M | $231.22K | $10.31M | $1.11M | $12.54M | $2.63M |
| 4 | HYPE | $57.92 | -7.84% | $4.82K | $7.41K | $676.01K | $147.99K | $2.96M | $338.49K | $3.15M | $513.58K |
| 5 | XAU | $3782.18 | -0.51% | $45.40 | $8.70 | $898.42 | $202.38K | $1.41M | $631.18K | $2.06M | $2.11M |
| 6 | ZEC | $737.62 | -9.91% | $48.13K | $197.84K | $3.32M | $368.09K | $8.69M | $1.67M | $11.25M | $3.31M |
| 7 | XRP | $0.7874 | +1.50% | $4.71K | $4.16K | $70.11K | $147.44K | $2.67M | $756.57K | $3.28M | $2.19M |
| 8 | NVDA | $130.08 | -7.08% | $20.83 | $5.25 | $202.88K | $118.58 | $4.83M | $249.41K | $6.00M | $325.46K |
| 9 | ANT | $112.98 | -9.86% | $110.23K | $136.58 | $114.13K | $7.30K | $658.16K | $58.61K | $817.98K | $159.01K |
| 10 | BNB | $450.49 | -2.57% | $198.09 | $10.02K | $42.74K | $12.79K | $988.98K | $160.08K | $1.63M | $272.17K |
| 11 | SOXL | $33.14 | -16.78% | $19.58K | $787.24 | $178.21K | $38.27K | $6.12M | $1.05M | $10.32M | $1.59M |
| 12 | SPCX | $127.86 | -4.97% | $3.10K | $0 | $9.30K | $72.39 | $1.76M | $212.78K | $1.86M | $217.44K |
| 13 | XAUT | $3752.56 | -0.35% | $0 | $200.44 | $276.11 | $554.09 | $12.48K | $8.69K | $31.26K | $17.73K |
| 14 | NEAR | $2.859 | -2.79% | $660.86 | $21.73K | $5.09K | $111.81K | $616.02K | $182.73K | $1.48M | $298.34K |
| 15 | DOGE | $0.04893 | -0.71% | $4.22K | $980.20 | $23.02K | $12.50K | $1.39M | $212.54K | $1.70M | $583.00K |
| 16 | GOOGL | $287.92 | +0.06% | $5.93K | $0 | $5.93K | $20.26 | $45.44K | $78.48 | $127.17K | $438.06 |
| 17 | MU | $673.58 | -9.64% | $3.42 | $3.42 | $7.10K | $440.76 | $1.04M | $12.90K | $1.24M | $13.72K |
| 18 | SP500 | $7217.2 | -1.16% | $0 | $0 | $0 | $0 | $71.75 | $0 | $71.75 | $0 |
| 19 | CL | $81.1 | -3.12% | $5.94K | $0 | $87.30K | $124.08 | $686.77K | $5.62K | $824.66K | $17.93K |
| 20 | XAG | $45.4 | -2.26% | $0 | $5.04 | $16.89 | $2.99K | $402.99K | $6.52K | $1.08M | $259.52K |

**Derivados calculados aquí (fórmulas):**
- `liq_acciones_tokenizadas_24h` = NVDA (6,00M + 325,46K = 6.325.460) + SOXL (10,32M + 1,59M = 11.910.000) + SNDK (8.810.000, del heatmap, sin desglose) + MU (1,24M + 13,72K = 1.253.720) = **28.299.180**. PARCIAL: SKHYNIX y las series XYZ:* no publican valor.
- `liq_metales_24h` = XAU (2,06M + 2,11M = 4.170.000) + XAG (1,08M + 259,52K = 1.339.520) = **5.509.520**
- `liq_1h_share_24h` = liq 1h / liq 24h × 100 = 5,11 / 546,15 × 100 = **0,94**

**Verificación cruzada con A1:** liquidaciones 24 h A1 = $545,56 M (21:36 UTC) vs C1 = $546,15 M (21:43 UTC) → 0,1%, por debajo del umbral de 5%.

El bloque "Top 10 Liquidation Events" de esta página vuelve a venir vacío ("No matching data").

## C2 · Liquidation Heatmap por precio

URL: https://www.coinglass.com/LiquidationHeatMap/BTC · Captura: 2026-12-07T21:44:27 UTC

**Cabecera: Binance BTCUSDT Liquidation Heatmap · Model 1 · Pair BTCUSDT · Binance · Range 24 hour.**

### Niveles clave desde el precio

| Lado | Precio | Tamaño | Distancia |
|---|---|---|---|
| Arriba · short liq | 50,458 | 8.8M | +6.27% |
| Arriba · short liq | 49,880 | 8.5M | +5.05% |
| Arriba · short liq | 49,479 | 12.5M | +4.21% |
| Arriba · short liq | 49,168 | 13.2M | +3.55% |
| Arriba · short liq | 49,034 | 32.0M | +3.27% |
| Arriba · short liq | 48,901 | 25.9M | +2.99% |
| Arriba · short liq | 48,678 | 15.3M | +2.52% |
| **Arriba · short liq (1.º)** | **48,456** | **25.7M** | **+2.05%** |
| **Abajo · long liq (1.º)** | **46,988** | **12.8M** | **−1.04%** |
| Abajo · long liq | 46,676 | 41.9M | −1.70% |
| Abajo · long liq | 46,276 | 13.0M | −2.54% |
| Abajo · long liq | 46,053 | 21.2M | −3.01% |
| Abajo · long liq | 45,698 | 21.4M | −3.76% |
| Abajo · long liq | 45,253 | 10.4M | −4.70% |
| Abajo · long liq | 45,119 | 11.5M | −4.98% |
| Abajo · long liq | 44,808 | 12.4M | −5.63% |

### Market overview

- Open liquidation levels (total): **$713,6 M**
- Longs (below price): **$383,5 M — 54%**
- Shorts (above price): **$330,1 M — 46%**
- **Liquidated in 24h: "Sign in"** — requiere sesión iniciada; la sesión de CoinGlass está cerrada. Campo `null`, igual que su reparto longs/shorts ("— / —").
- Largest single level: **$49,7 M** (el sitio no publica su precio y ese nivel no aparece en las listas de ±6%: precio `null`)
- Price step / column period: **44,49 / 5m**

Verificación: longs + shorts = 383,5 + 330,1 = **713,6 M** = total de niveles abiertos ✓ · 383,5/713,6 = 53,7% ≈ 54% declarado ✓

**Derivado:** `liqmap_ratio_cercania` = distancia del primer nivel en contra del largo (abajo, −1,04%) / distancia del primer nivel a favor (arriba, +2,05%) = 1,04 / 2,05 = **0,51**. Menor a 1: el riesgo está más cerca que el premio.

## C3 · Top Liquidation Events

URL: https://www.coinglass.com/pro/futures/liquidation-events · Captura: 2026-12-07T21:44:48 UTC

Tabla histórica de los 50 mayores eventos; casi no cambia entre corridas. Se transcriben las 3 primeras filas, la 50 y, por excepción, la 5 (es de esta semana):

| # | Fecha | Liquidaciones | Long | Short | Liq. Traders | Amplitud BTC % | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 5 | **2026-12-03** | **$3.67B** | $3.14B | $532.86M | 503.29K | 22.58 | Market fears over quantum risk spark crypto sell-off |
| 50 | 2021-03-30 | **$1.14B** | $843.07M | $293.42M | 173.46K | 5.1 | - |

- `liq_top50_piso` = **$1.140.000.000** (total de la fila 50)
- `liq_24h_entra_top50` = **false** ($546,15 M de hoy está muy por debajo del piso)
- Contexto: el evento del 2026-12-03, hace cuatro días, es el **5.º mayor de la historia registrada** y explica el nivel de precio actual.

## C4 · Liquidation Levels

URL: https://www.coinglass.com/liquidation-levels/BTC · Captura: 2026-12-07T21:45:12 UTC

**Vista por defecto: Binance BTCUSDT · 3D · 1m.** Last price 47.497,8 (+1,99% 24h).

### Zonas imán más cercanas

- **Nearest short magnet zone: 48.271,3 – 48.882,6 · +2,30% · Strength 392** (width 1,29%)
- **Nearest long magnet zone: 46.617,2 – 46.904,8 · −1,60% · Strength 275** (width 0,61%)

### CLLD · Cumulative Liquidation Levels Delta

- **CLLD: +882** · ▲ Bullish turn `12-05 00:17` (hora del sitio, UTC-3) = **2026-12-05T03:17 UTC**
- "More long levels · 1h change +5"
- Giros recientes: ▲ Bullish turns 1 · ▼ Bearish turns 0
- Frase del sitio, transcrita: *"CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals."* **El giro del CLLD no es señal.**

### Niveles clave ±2% (ordenados por fuerza)

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 48,433.1 | +1.97% | Mid leverage | 9.1 |
| Short | 48,397.1 | +1.89% | High leverage | 24.9 |
| Short | 48,361.2 | +1.82% | High leverage | 12.1 |
| Short | 48,325.2 | +1.74% | High leverage | 29.5 |
| Short | 48,253.3 | +1.59% | High leverage | 12.0 |
| *Last price 47,497.8* | | | | |
| Long | 46,850.9 | -1.36% | Mid leverage | 41.6 |
| Long | 46,743.0 | -1.59% | High leverage | 32.1 |
| Long | 46,707.1 | -1.66% | Mid leverage | 36.4 |
| Long | 46,671.1 | -1.74% | High leverage | 72.1 |
| Long | 46,635.1 | -1.82% | High leverage | 33.6 |

### Strength by distance (alcance: solo hasta ±10%)

Totales: **Shorts 736 · Longs 2.407**

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 0 | 69 |
| 1–2% | 131 | 366 |
| 2–3% | 334 | 209 |
| 3–5% | 248 | 747 |
| 5–10% | 23 | 1,016 |

Verificación interna: 0+131+334+248+23 = 736 ✓ · 69+366+209+747+1.016 = 2.407 ✓

### By leverage tier (cuenta todos los niveles)

Totales: **Shorts 736 · Longs 3.734 · Total 4.469**

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 211 | 1,205 |
| Mid leverage | 415 | 2,010 |
| Low leverage | 109 | 519 |

Verificación interna: 211+415+109 = 735 ≈ 736 ✓ · 1.205+2.010+519 = 3.734 ✓

Que los totales de "Strength by distance" (longs 2.407) y "By leverage tier" (longs 3.734) no coincidan es **esperable**: el primero cubre solo hasta ±10% y el segundo cuenta todos los niveles. **No es anomalía.**

### Magnet zones (top 3 por lado, dentro de ±10%)

**Shorts get liquidated:**

| # | Rango | Distancia | Fuerza | Width |
|---|---|---|---|---|
| 1 | 48,271.3 – 48,882.6 | +2.30% | 392 | 1.29% |
| 2 | 48,882.6 – 49,242.1 | +3.30% | 191 | 0.76% |
| 3 | — | — | — | No significant zone on this side |

**Longs get liquidated:**

| # | Rango | Distancia | Fuerza | Width |
|---|---|---|---|---|
| 1 | 45,250.7 – 45,682.2 | -4.29% | 462 | 0.91% |
| 2 | 46,617.2 – 46,904.8 | -1.60% | 275 | 0.61% |
| 3 | 44,711.3 – 45,070.9 | -5.46% | 225 | 0.76% |

El sitio lo rotula como "a risk map, not a forecast".

### Near-field balance (fuerza abierta dentro de ±3%)

- **Longs 58% · 637** · **Shorts 42% · 458**
- Frase del sitio: "Heavier on longs: a down-move would be amplified by long liquidations · **short share −2 pts vs 24h ago**"
