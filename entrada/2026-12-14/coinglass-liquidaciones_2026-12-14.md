---
schema: 3
doc: liquidaciones
fecha: 2026-12-14
captura_utc_inicio: 2026-12-14T21:42:46Z
captura_utc_fin: 2026-12-14T21:43:57Z
btc_precio: 46338.5
viewport: 1600x1200
liq_1h_total: 85110000
liq_4h_total: 114980000
liq_4h_long: 105720000
liq_4h_short: 9260000
liq_12h_total: 241230000
liq_24h_total: 320740000
liq_24h_long: 256370000
liq_24h_short: 64380000
liq_24h_long_pct: 79.9
liq_1h_share_24h: 26.54
liq_btc_24h: 130220000
liq_eth_24h: 61760000
liq_acciones_tokenizadas_24h: 19416000
liq_metales_24h: 5318180
liq_traders_24h: 95635
liq_orden_mayor_usd: 12820000
liq_orden_mayor_venue: Gate
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 46691.22
liq_exchange_mayor_cuota: 36.2
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1"
liqmap_total_abierto: 549900000
liqmap_longs_abajo: 144700000
liqmap_longs_pct: 26
liqmap_shorts_arriba: 405200000
liqmap_shorts_pct: 74
liqmap_nivel_mayor_usd: 25300000
liqmap_nivel_mayor_precio: 47399
liqmap_liquidado_24h: 31800000
liqmap_liquidado_24h_longs: 24500000
liqmap_liquidado_24h_shorts: 7300000
liqmap_primer_arriba_dist_pct: 1.06
liqmap_primer_abajo_dist_pct: -0.79
liqmap_ratio_cercania: 0.75
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "47686.8-47955.7"
liqlevels_iman_short_dist_pct: 3.21
liqlevels_iman_short_fuerza: 462
liqlevels_iman_long_rango: "45777.9-46073.6"
liqlevels_iman_long_dist_pct: -0.88
liqlevels_iman_long_fuerza: 404
liqlevels_campo_cercano_longs_pct: 47
liqlevels_campo_cercano_short_cambio_24h_pts: 12
liqlevels_fuerza_shorts_total: 2878
liqlevels_fuerza_longs_total: 614
liqlevels_fuerza_shorts_total_tier: 2878
liqlevels_fuerza_longs_total_tier: 614
liqlevels_clld: -418
liqlevels_clld_ultimo_giro: 2026-12-14T15:52Z
anomalias:
  - "C1: SKHYNIX aparece en la lista del heatmap por activo sin cifra visible; queda excluido de liq_acciones_tokenizadas_24h, que suma NVDA 2.056M + SOXL 9.49M + MU 2.46M + SNDK 5.41M."
  - "C1: la tabla Exchange Liquidations venia con la ventana 4h seleccionada, no 24h; liq_exchange_mayor_cuota (36.2%, Binance) se toma del panel '24h liquidation breakdown / Largest exchange share', que si es de 24h."
  - "C2: el panel Key liquidation levels muestra 8 niveles arriba y solo 5 abajo (no 4 y 4). Se transcriben todos los que mostro."
  - "C3: la tabla de eventos historicos tiene 53 filas, no 50; liq_top50_piso se toma de la fila 50 (2021-03-30, $1.14B) segun lo pedido."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Liquidaciones — 2026-12-14

- **Hora local de captura (UTC-3):** 18:42 – 18:43
- **Ventana UTC:** 2026-12-14T21:42:46Z / 2026-12-14T21:43:57Z
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200, sesión de CoinGlass iniciada (C2 devolvió "Liquidated in 24h", que requiere sesión).
- **Anomalías:** 4 (ver frontmatter).

## Derivados calculados aquí

- **`liq_1h_share_24h` = liq 1h / liq 24h × 100 = 85,11M / 320,74M × 100 = 26,54.** Reparto uniforme = 4,17. **26,54 es 6,4× el reparto uniforme: la purga está acelerando fuerte, no apagándose.**
- **`liqmap_ratio_cercania` = distancia % del primer nivel en contra del largo (abajo) / distancia % del primer nivel a favor (arriba) = 0,79 / 1,06 = 0,75.** Menor a 1: **el riesgo está más cerca que el premio** para un largo.

## Síntesis de liquidaciones

- **$320,74M en 24 h, 79,9% largos**, con 95.635 traders liquidados. Pero la concentración temporal es el dato: **$85,11M en la última hora, el 26,5% del total de 24 h** contra un 4,17% de reparto uniforme, y 96,3% de eso son largos ($81,93M).
- La escalada es monótona en las cuatro ventanas: 1h $85,11M → 4h $114,98M → 12h $241,23M → 24h $320,74M. Las últimas 4 horas aportaron el 36% del día y la última hora el 74% de esas 4 horas.
- La proporción de largos **empeora al acercarse al presente**: 79,9% en 24h, 81,7% en 12h, 92,0% en 4h, **96,3% en 1h**. Es una purga de largos en curso, no un evento cerrado.
- **BTC $130,22M (87,1% largos) y ETH $61,76M (85,1% largos)** son el 60% del total. ZEC $12,12M con el precio −9,37% y SOXL $9,49M con −8,95% completan el cuadro.
- Las **acciones tokenizadas suman $19,42M** (SOXL 9,49 + SNDK 5,41 + MU 2,46 + NVDA 2,06) y los **metales $5,32M** (XAU 3,60 + XAG 1,72): el estrés no es solo cripto, cruza a semis y a oro/plata tokenizados.
- El mapa de C2 está **asimétrico a favor del alza**: $405,2M de shorts arriba (74%) contra $144,7M de longs abajo (26%). Pero el **`liqmap_ratio_cercania` = 0,75** dice que el primer nivel en contra (−0,79%) está más cerca que el primero a favor (+1,06%).
- C4 lo refina y lo contradice en parte: **el imán de shorts más cercano está a +3,21%** (fuerza 462) mientras el de longs está a **−0,88%** (fuerza 404). Las bandas de distancia muestran que dentro de 0–1% **los longs dominan 317 a 26**, y recién de 2% para arriba los shorts barren (517·42, 1164·2, 993·0). Cerca manda el riesgo de largos; lejos, el combustible de shorts.
- El día no entra en el registro histórico: **$320,74M contra un piso de top-50 de $1,14B.** Está a 3,6× de distancia.

## C1 · Liquidaciones

- **URL:** https://www.coinglass.com/liquidations
- **Captura:** 2026-12-14T21:42:46Z

**Totales por ventana:**

| Ventana | Total | Long | Short | Verificación long+short |
|---|---|---|---|---|
| 1h Rekt | $85,11M | $81,93M | $3,18M | ✓ exacta |
| 4h Rekt | $114,98M | $105,72M | $9,26M | ✓ exacta |
| 12h Rekt | $241,23M | $197,04M | $44,19M | ✓ exacta |
| 24h Rekt | $320,74M | $256,37M | $64,38M | ✓ (320,75 por redondeo) |

**24h liquidation breakdown:** Long 79,9% · Short 20,1%. Verificación: 256,37 / 320,74 = 79,93% ✓
**Largest exchange share:** Binance 36,2%
**Largest observed order · 24h:** $12,82M — Gate · BTC_USDT · **Long** · $46.691,22

Frase del sitio: "in the past 24 hours, 95.635 traders liquidated. Total liquidations were $320.74M. The largest observed liquidation order was on Gate - BTC_USDT, valued at $12.82M." (95.635 en formato europeo = **95.635 traders**).

**Heatmap por activo (24h):** BTC $130,22M (Long 87,1%) · ETH $61,76M (Long 85,1%) · Other $29,57M · ZEC $12,12M · SOXL $9,49M · SOL $8,68M · SNDK $5,41M · XRP $4,36M · NEAR $4,34M · XAU $3,60M · EDEN $3,32M · TRUMP $3,26M · ANT $2,94M · XYZ:ANT $2,73M. El resto de la lista (MU, MIRA, NVDA, ANTHROPIC, TAIKO, STRK, XAG, DOGE, INIT, XYZ:IREN, HYPE, XYZ:SOXL, **SKHYNIX**, SOXS, XYZ:SP500, ADA, ICNT, AT, BNB, MINIMAX, RIVER, FIGHT, DOT, 1000PEPE, KORU, SAPIEN, BTW, SNXX, O, TAO, TRUTH, SPCX, FIL, SUI, PUMP, LINK) aparece **sin cifra visible**.

**Verificación BTC long%:** del detalle por activo, BTC 24h = $113,43M long + $16,79M short = $130,22M, idéntico al heatmap. 113,43 / 130,22 = **87,11%** ✓ coincide con el 87,1% declarado.

**Exchange Liquidations — ventana 4h (la que venía seleccionada):**

| Exchange | Liquidations | Long | Short | Market share | Long/Short |
|---|---|---|---|---|---|
| All | $114,98M | $105,72M | $9,26M | 100,0% | 92,0% Long |
| Binance | $37,07M | $34,26M | $2,81M | 32,2% | 92,4% Long |
| Gate | $27,34M | $26,75M | $583,92K | 23,8% | 97,9% Long |
| Hyperliquid | $22,26M | $20,27M | $2,00M | 19,4% | 91,0% Long |
| Bybit | $8,61M | $7,65M | $957,58K | 7,5% | 88,9% Long |
| OKX | $8,51M | $7,34M | $1,17M | 7,4% | 86,2% Long |
| Bitget | $4,47M | $4,10M | $363,87K | 3,9% | 91,9% Long |
| Aster | $2,66M | $2,66M | $6,33K | 2,3% | 99,8% Long |
| HTX | $2,65M | $1,33M | $1,32M | 2,3% | 50,0% Long |
| Lighter | $1,40M | $1,35M | $46,85K | 1,2% | 96,7% Long |
| Bitfinex | $14,54K | $14,54K | $0 | 0,0% | 100,0% Long |

**Top 10 Liquidation Events (en C1):** "No matching data" — bloque vacío, como es esperable.

**Liquidation Value por activo y ventana (top 20):**

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $46338,5 | -3,28% | $37,01M | $684,21K | $42,13M | $1,16M | $79,47M | $8,92M | $113,43M | $16,79M |
| 2 | ETH | $1423,4 | -3,66% | $25,86M | $862,41K | $29,33M | $1,31M | $44,98M | $5,38M | $52,58M | $9,18M |
| 3 | SOL | $56,38 | -2,41% | $2,56M | $35,54K | $3,67M | $51,23K | $6,47M | $392,59K | $7,87M | $804,90K |
| 4 | HYPE | $61,844 | +0,39% | $75,83K | $3,81K | $132,01K | $82,55K | $229,01K | $797,98K | $338,81K | $814,29K |
| 5 | ANT | $125,3 | +3,79% | $101,33K | $5,90K | $151,63K | $1,33M | $163,26K | $2,72M | $187,95K | $2,75M |
| 6 | XAU | $3667,1 | -1,74% | $215,89K | $744,53 | $538,19K | $7,98K | $2,36M | $276,86K | $3,07M | $525,75K |
| 7 | ZEC | $659,68 | -9,36% | $509,17K | $72,39K | $6,94M | $224,92K | $10,14M | $503,28K | $11,36M | $764,63K |
| 8 | NVDA | $124,95 | -2,63% | $838,93K | $16,51K | $979,32K | $23,01K | $1,68M | $121,88K | $1,92M | $136,33K |
| 9 | XRP | $0,7561 | -4,33% | $1,75M | $2,96K | $1,90M | $9,19K | $3,55M | $78,29K | $4,19M | $162,48K |
| 10 | BNB | $440,09 | -2,43% | $624,55K | $16,16K | $667,68K | $17,50K | $706,68K | $30,53K | $857,09K | $36,91K |
| 11 | SOXL | $31,65 | -9,18% | $1,44M | $11,67K | $1,87M | $170,01K | $5,52M | $1,68M | $7,07M | $2,42M |
| 12 | SPCX | $146,9 | +1,57% | $121,39K | $23,02K | $123,40K | $37,89K | $171,07K | $329,07K | $182,31K | $352,34K |
| 13 | NEAR | $2,337 | -6,93% | $275,65K | $4,88K | $1,41M | $37,13K | $4,11M | $63,43K | $4,22M | $121,31K |
| 14 | XAUT | $3646,94 | -1,63% | $558,10 | $14,69 | $3,12K | $1,08K | $30,93K | $7,84K | $34,98K | $9,81K |
| 15 | DOGE | $0,04643 | -3,13% | $679,64K | $16,71K | $755,16K | $17,14K | $1,20M | $24,70K | $1,47M | $213,10K |
| 16 | GOOGL | $268,01 | -1,23% | $55,48K | $0 | $87,89K | $0 | $139,82K | $17,27K | $140,62K | $17,27K |
| 17 | XYZ100 | $26066 | -1,34% | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| 18 | SP500 | $7013,9 | -1,19% | $0 | $4,88K | $0 | $4,88K | $0 | $4,88K | $0 | $4,88K |
| 19 | MU | $754,12 | -2,21% | $606,00K | $12,93K | $635,53K | $18,01K | $802,33K | $1,26M | $1,09M | $1,37M |
| 20 | XAG | $41,99 | -4,26% | $128,24K | $215,18 | $161,85K | $217,28 | $1,18M | $59,77K | $1,65M | $72,43K |

**Acciones tokenizadas 24h:** NVDA $2,056M + SOXL $9,49M + MU $2,46M + SNDK $5,41M (del heatmap) = **$19,416M**. SKHYNIX sin cifra visible, excluido.
**Metales 24h:** XAU $3,59575M + XAG $1,72243M = **$5,31818M**.

## C2 · Liquidation Heatmap por precio

- **URL:** https://www.coinglass.com/LiquidationHeatMap/BTC
- **Captura:** 2026-12-14T21:43:19Z
- **Cabecera:** Model 1 · Pair **BTCUSDT** · **Binance** · Range **24 hour** · Updated 18:43 (hora del sitio, UTC-3) = **21:43 UTC** ✓
- Intensity ≥ 0% · 0 – ≤ 100% · 25,3M

**Niveles clave arriba (short liquidations):**

| Precio | Tamaño | Distancia |
|---|---|---|
| 48.801 | 13,0M | +5,35% |
| 48.295 | 14,1M | +4,26% |
| 48.139 | 9,8M | +3,92% |
| 47.827 | 14,4M | +3,25% |
| 47.555 | 9,7M | +2,66% |
| **47.399** | **25,3M** | **+2,32%** |
| 47.126 | 19,4M | +1,73% |
| **46.815** | **10,2M** | **+1,06%** ← primero a favor |

**Niveles clave abajo (long liquidations):**

| Precio | Tamaño | Distancia |
|---|---|---|
| **45.958** | **16,4M** | **−0,79%** ← primero en contra |
| 45.724 | 10,6M | −1,29% |
| 45.451 | 5,7M | −1,88% |
| 45.023 | 8,1M | −2,81% |
| 44.789 | 5,8M | −3,31% |

**Market overview:**
- Open liquidation levels (total) **$549,9M**
- Longs (below price) **$144,7M · 26%**
- Shorts (above price) **$405,2M · 74%**
- **Liquidated in 24h $31,8M**, de los cuales longs/shorts **$24,5M / $7,3M**
- Largest single level **25,3M** (precio 47.399)
- Price step / column period **38,95 / 5m**

**Verificaciones:** longs + shorts = 144,7 + 405,2 = **549,9M** = total abierto ✓ · liquidado 24,5 + 7,3 = **31,8M** ✓

## C3 · Top Liquidation Events

- **URL:** https://www.coinglass.com/pro/futures/liquidation-events
- **Captura:** 2026-12-14T21:43:38Z
- Tabla histórica de los mayores eventos; casi no cambia. La tabla servida hoy tiene **53 filas**.

| Rank | Fecha | Liquidaciones | Long | Short | Liq. Traders | BTC Amplitude (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19,16B | $16,70B | $2,46B | 1,63M | 17,26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9,94B | $9,03B | $911,75M | 1,03M | 15,33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9,01B | $7,87B | $1,15B | 838,42K | 25,64 | Tesla stance reversal + regulatory tightening |
| **50** | **2021-03-30** | **$1,14B** | $843,07M | $293,42M | 173,46K | 5,1 | - |

**Piso del registro (fila 50): $1,14B.** El total de 24 h de hoy ($320,74M) está muy por debajo: **`liq_24h_entra_top50` = false**.

## C4 · Liquidation Levels

- **URL:** https://www.coinglass.com/liquidation-levels/BTC
- **Captura:** 2026-12-14T21:43:57Z
- **Vista por defecto:** Binance · BTCUSDT · **3D · 1m** · LIVE
- Last price 46.334,3 (−3,30% 24h)

**Zonas imán más cercanas:**
- **Nearest short magnet zone: 47.686,8 – 47.955,7 · +3,21% · Strength 462**
- **Nearest long magnet zone: 45.777,9 – 46.073,6 · −0,88% · Strength 404**

**CLLD · Cumulative Liquidation Levels Delta: −418** · ▲ **Bullish turn 12-14 12:52** (hora del sitio, UTC-3) = **2026-12-14T15:52Z** · "More short levels · 1h change −92"

Giros recientes: ▲ Bullish 12-14 12:52 · ▼ Bearish 12-13 22:03 · ▲ Bullish 12-13 09:50 · ▼ Bearish 12-12 01:08 (2 alcistas, 2 bajistas). Frase del sitio, transcrita: "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." **El giro del CLLD no es señal.**

**Niveles clave dentro de ±2%, ordenados por fuerza:**

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 47.270,1 | +2,02% | Mid leverage | 17,3 |
| Short | 47.216,3 | +1,90% | Mid leverage | 39,3 |
| Short | 47.028,1 | +1,50% | High leverage | 26,5 |
| Short | 46.813,0 | +1,03% | High leverage | 15,3 |
| Short | 46.759,2 | +0,92% | High leverage | 26,0 |
| — Last price 46.334,3 — | | | | |
| Long | 46.033,3 | −0,65% | Low leverage | 37,7 |
| Long | 45.979,5 | −0,77% | Mid leverage | 39,7 |
| **Long** | **45.925,7** | **−0,88%** | **Mid leverage** | **80,1** |
| Long | 45.791,3 | −1,17% | Mid leverage | 40,6 |
| Long | 45.710,7 | −1,35% | Mid leverage | 43,4 |

**Strength by distance** (alcance: solo hasta ±10%) — **Shorts 2.878 · Longs 614**:

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 26 | **317** |
| 1–2% | 179 | 253 |
| 2–3% | 517 | 42 |
| 3–5% | 1.164 | 2 |
| 5–10% | 993 | 0 |

**By leverage tier** (cuenta todos los niveles) — **Shorts 2.878 · Longs 614 · Total 3.492**:

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 1.143 | 60 |
| Mid leverage | 1.540 | 426 |
| Low leverage | 196 | 128 |

Que los totales de ambos paneles coincidan hoy (2.878 / 614) es casual; que no coincidan es esperable por alcances distintos y **no es anomalía**. Verificación interna: bandas shorts 26+179+517+1164+993 = 2.879 ≈ 2.878 ✓, longs 317+253+42+2+0 = 614 ✓; tiers shorts 1143+1540+196 = 2.879 ≈ 2.878 ✓, longs 60+426+128 = 614 ✓.

**Magnet zones (top 3 por lado, dentro de ±10%):**

Shorts get liquidated:
1. 47.955,7 – 48.547,2 · +4,19% · fuerza 699 · width 1,28%
2. 48.708,5 – 49.084,9 · +5,54% · fuerza 624 · width 0,81%
3. 47.686,8 – 47.955,7 · +3,21% · fuerza 462 · width 0,58%

Longs get liquidated:
1. 45.777,9 – 46.073,6 · −0,88% · fuerza 404 · width 0,64%
2. — No significant zone on this side
3. — No significant zone on this side

**Near-field balance (fuerza abierta dentro de ±3% del precio):**
**Longs 47% · 608 — Shorts 53% · 699.** "Balanced: neither side adds much fuel to a move · **short share +12 pts vs 24h ago**".
