---
schema: 3
doc: liquidaciones
fecha: 2026-11-27
captura_utc_inicio: 2026-11-27T21:44
captura_utc_fin: 2026-11-27T21:45
btc_precio: 59811.7
viewport: 1600x1200
liq_1h_total: 534450
liq_4h_total: 12520000
liq_4h_long: 5130000
liq_4h_short: 7400000
liq_12h_total: 319310000
liq_24h_total: 485550000
liq_24h_long: 287990000
liq_24h_short: 197560000
liq_24h_long_pct: 59.3
liq_1h_share_24h: 0.11
liq_btc_24h: 188330000
liq_eth_24h: 125320000
liq_acciones_tokenizadas_24h: 50513000
liq_metales_24h: 5080000
liq_traders_24h: 98839
liq_orden_mayor_usd: 9990000
liq_orden_mayor_venue: Binance
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 1640.50
liq_exchange_mayor_cuota: "Binance 42.7% (ventana 24h)"
liq_top50_piso: 1120000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1 · BTCUSDT · Binance · 24 hour"
liqmap_total_abierto: 453000000
liqmap_longs_abajo: 169500000
liqmap_longs_pct: 37
liqmap_shorts_arriba: 283500000
liqmap_shorts_pct: 63
liqmap_nivel_mayor_usd: 39000000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: 63000000
liqmap_liquidado_24h_longs: 30900000
liqmap_liquidado_24h_shorts: 32100000
liqmap_primer_arriba_dist_pct: 1.54
liqmap_primer_abajo_dist_pct: -1.18
liqmap_ratio_cercania: 0.766
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "60585.1-60844.7"
liqlevels_iman_short_dist_pct: 1.53
liqlevels_iman_short_fuerza: 284
liqlevels_iman_long_rango: "58211.4-58804.8"
liqlevels_iman_long_dist_pct: -2.16
liqlevels_iman_long_fuerza: 515
liqlevels_campo_cercano_longs_pct: 56
liqlevels_campo_cercano_short_cambio_24h_pts: -20
liqlevels_fuerza_shorts_total: 1758
liqlevels_fuerza_longs_total: 1689
liqlevels_fuerza_shorts_total_tier: 1758
liqlevels_fuerza_longs_total_tier: 1689
liqlevels_clld: -1090
liqlevels_clld_ultimo_giro: 2026-11-27T02:30
anomalias:
---


"C1 liq_acciones_tokenizadas_24h es PARCIAL: suma solo los activos con valor publicado (NVDA 7.46M, SOXL 18.70M, SNDK 10.66M, SKHYNIX 1.09535M, MU 2.0077M, XYZ:SOXL 10.59M = 50.513M). El heatmap lista además XYZ:TSLA, XYZ:NVDA, XYZ:NBIS, XYZ:ANT, XYZ:SILVER, XYZ:SP500 y SNXX sin cifra visible; no se estiman."

"C1 liq_metales_24h es PARCIAL: solo XAU (1.24M long + 3.84M short = 5.08M). XAG aparece en el heatmap sin valor visible; no se estima."

"C1 la verificación 'BTC long% del heatmap = long 24h / total BTC 24h' se pudo cerrar con la tabla por activo: 115.45M / 188.33M = 61.30% contra 61.3% declarado, OK."

"C2 'Largest single level 39.0M' no publica su precio: liqmap_nivel_mayor_precio va null."

"C1 la tabla Exchange Liquidations viene en la ventana 4h por defecto (All $12.52M = 4h Rekt); las cuotas por exchange corresponden a esa ventana, no a 24h. El 'Largest exchange share Binance 42.7%' sí es de 24h."

"C1 el bloque 'Top 10 Liquidation Events' de esta página viene vacío (sin filas), como es habitual."

# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_, libro_agregado_, muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance1pct y se agregan las vistas libro_futagg, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass — Liquidaciones · 2026-11-27

Fecha (America/New_York al inicio de la captura): 2026-11-27

Hora local del navegador: 18:44–18:45 (UTC-3)

Ventana UTC: 2026-11-27T21:44 – 2026-11-27T21:45

Método: extracción por JavaScript sobre el DOM (sin captura de pantalla ni OCR, sin llamadas a la API interna). Viewport 1600×1200.

Anomalías: 6 (ver frontmatter). Dos agregados sectoriales quedan parciales por falta de cifras publicadas.

## Síntesis de liquidaciones

Las 24 h acumulan $485,55M liquidados, 59,3% largos, con 98.839 operadores barridos. Pero el reparto en el tiempo dice que el evento ya pasó: $319,31M (66% del total) cayeron en la ventana de 12 h y solo $534,45K en la última hora.

liq_1h_share_24h = 0,11 contra un reparto uniforme de 4,17: la purga está apagada, no acelerando. Es el dato más importante del bloque.

El cambio de signo entre ventanas es claro: en 12 h los largos dominaron (263,23M contra 56,08M), en 4 h los cortos pasaron a dominar (7,40M contra 5,13M) y en 1 h vuelven a dominar los largos (352,71K contra 181,74K) sobre montos irrelevantes.

Concentración por activo: BTC $188,33M (61,3% largos) y ETH $125,32M (64,7% largos) explican el 65% del total. El bloque de acciones tokenizadas y semis suma al menos $50,5M, más que SOL, XRP y ZEC juntos.

El mapa de Binance BTCUSDT (Model 1, 24 h) tiene 453,0M abiertos con un claro sesgo arriba: 283,5M de cortos (63%) contra 169,5M de largos (37%). Pero la cercanía manda en contra: el primer nivel abajo está a −1,18% y el primero arriba a +1,54%, con liqmap_ratio_cercania 0,766 — el riesgo del largo está más cerca que el premio.

C4 confirma esa asimetría de cercanía con otra medida: la zona imán larga más próxima está a −2,16% con fuerza 515, contra +1,53% y fuerza 284 del lado corto. El campo cercano ±3% está 56% cargado de largos, y la cuota corta cayó 20 puntos en 24 h.

Lo liquidado en 24 h en ese par es $63,0M, casi simétrico ($30,9M largos / $32,1M cortos): el barrido del día no vació un lado en particular.

Nada de esto se acerca al registro histórico: el piso del top 50 son $1,12B (2021-02-09) y hoy quedamos en $485,55M, un 43% de ese piso.

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations — captura 2026-11-27T21:44 UTC

Totales por ventana:

| Ventana | Total | Long | Short | Verificación long+short |
|---|---|---|---|---|
| 1h Rekt | $534.45K | $352.71K | $181.74K | 534.45K OK |
| 4h Rekt | $12.52M | $5.13M | $7.40M | 12.53M vs 12.52M (redondeo) OK |
| 12h Rekt | $319.31M | $263.23M | $56.08M | 319.31M OK |
| 24h Rekt | $485.55M | $287.99M | $197.56M | 485.55M OK |

Reparto 24 h: Long 59,3% · Short 40,7% (verificación 287,99/485,55 = 59,31%, OK). Largest exchange share: Binance 42,7%. Largest observed order · 24h: $9,99M — Binance · ETHUSDT · Long · $1.640,50.

Frase del sitio: “According to CoinGlass, in the past 24 hours, 98.839 traders liquidated. Total liquidations were $485.55M. The largest observed liquidation order was on Binance - ETHUSDT, valued at $9.99M.” (98.839 = 98.839 operadores, con separador de miles del locale del sitio.)

Heatmap por activo (24 h): BTC $188,33M (Long 61,3%) · ETH $125,32M (Long 64,7%) · Other $29,18M · SOXL $18,70M · SOL $13,22M · ZEC $12,31M · SNDK $10,66M · XYZ:SOXL $10,59M · NVDA $7,45M. Luego, sin cifra visible: XRP, XAU, PORTAL, XAG, XYZ:TSLA, HYPE, SOXS, NEAR, MU, BNB, CL, SNXX, BULLA, MMT, INIT, XYZ:NVDA, SSV, 1000PEPE, XYZ:ANT, DOGE, XYZ:NBIS, SUI, KORU, ADA, PONS, SPCX, XYZ:SILVER, EVAA, XYZ:SP500, SKHYNIX, AKE, PIEVERSE, XMR, ANT, BIGTIME, WLFI, ANTHROPIC, HAEDAL, ENA, PEPE, DOT.

### Por exchange — ventana 4h (la que trae la página por defecto)

| Exchange | Liquidaciones | Long | Short | Cuota | Long/Short |
|---|---|---|---|---|---|
| All | $12.52M | $5.13M | $7.40M | 100.0% | 59.1% Short |
| Binance | $6.58M | $2.66M | $3.92M | 52.6% | 59.5% Short |
| OKX | $2.31M | $598.57K | $1.72M | 18.5% | 74.1% Short |
| Hyperliquid | $1.03M | $779.80K | $249.61K | 8.2% | 75.8% Long |
| Bybit | $991.00K | $459.65K | $531.35K | 7.9% | 53.6% Short |
| Bitget | $552.02K | $159.90K | $392.13K | 4.4% | 71.0% Short |
| HTX | $541.89K | $270.95K | $270.95K | 4.3% | 50.0% Long |
| Gate | $442.51K | $164.86K | $277.65K | 3.5% | 62.7% Short |
| Aster | $63.40K | $24.55K | $38.85K | 0.5% | 61.3% Short |
| Lighter | $3.18K | $2.28K | $902.33 | 0.0% | 71.6% Long |
| Bitfinex | $0 | — | — | 0.0% | — |

Verificación: suma de cuotas = 99,9% (OK).

### Por activo y ventana (incluye acciones tokenizadas y metales)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $59811.7 | -1.74% | $6.28K | $0 | $1.59M | $1.10M | $111.17M | $14.08M | $115.45M | $72.88M |
| 2 | ETH | $1664.67 | -2.49% | $4.38K | $0 | $770.15K | $665.99K | $75.72M | $13.71M | $81.10M | $44.22M |
| 3 | SOL | $71.95 | +0.36% | $30.18 | $0 | $94.70K | $108.55K | $6.23M | $1.82M | $6.57M | $6.65M |
| 4 | HYPE | $63.925 | +0.98% | $17.25 | $0 | $1.81K | $19.67K | $1.15M | $183.24K | $1.27M | $1.41M |
| 5 | XRP | $0.9484 | -0.59% | $0 | $0 | $14.41K | $17.93K | $2.97M | $285.87K | $3.35M | $2.14M |
| 6 | ZEC | $736.13 | +1.98% | $112.30K | $7.79K | $207.49K | $443.29K | $3.56M | $2.69M | $5.84M | $6.47M |
| 7 | SOXL | $35.89 | +4.42% | $13.57 | $75.83 | $194.00K | $1.03M | $8.31M | $3.34M | $10.55M | $8.15M |
| 8 | XAU | $3659.13 | +2.16% | $0 | $3.66K | $966.92 | $442.59K | $1.15M | $612.93K | $1.24M | $3.84M |
| 9 | NVDA | $150.02 | -1.45% | $0 | $21.08 | $9.96K | $66.33K | $4.61M | $695.32K | $4.91M | $2.55M |
| 10 | SPCX | $132.62 | +2.20% | $0 | $608.18 | $40.45 | $139.73K | $593.77K | $335.40K | $637.29K | $521.17K |
| 11 | BNB | $553.87 | -0.63% | $0 | $1.56K | $0 | $1.94K | $838.10K | $91.45K | $858.80K | $918.75K |
| 12 | DOGE | $0.05762 | +1.11% | $15.08 | $0 | $9.65K | $5.39K | $724.84K | $122.96K | $809.82K | $522.60K |
| 13 | NEAR | $3.038 | -2.03% | $1.49K | $0 | $3.77K | $24.29K | $1.74M | $73.98K | $1.85M | $546.18K |
| 14 | ANT | $91.31 | +8.34% | $0 | $198.51 | $11.78K | $4.28K | $211.17K | $489.08K | $245.54K | $692.18K |
| 15 | MU | $645.46 | +5.03% | $0 | $6.46 | $0 | $9.44K | $1.28M | $258.83K | $1.36M | $647.70K |
| 16 | GOOGL | $275.92 | -0.17% | $0 | $11.07 | $0 | $11.07 | $424.30K | $5.73K | $426.07K | $11.93K |
| 17 | XAUT | $3647.59 | +2.20% | $0 | $22.05 | $7.29 | $5.83K | $11.16K | $8.76K | $16.91K | $58.78K |
| 18 | SNDK | $85.13 | +12.21% | $0 | $8.54 | $57.44K | $894.27K | $3.85M | $3.65M | $4.96M | $5.70M |
| 19 | SKHYNIX | $832.74 | +4.33% | $0 | $89.06 | $0 | $37.31K | $420.54K | $69.26K | $593.27K | $502.08K |
| 20 | CL | $83.33 | -1.81% | $0 | $5.59K | $10.50K | $10.58K | $1.02M | $14.86K | $1.06M | $678.29K |

Verificación BTC: 115,45M + 72,88M = 188,33M = total BTC del heatmap, y 115,45/188,33 = 61,30% contra el 61,3% declarado — OK.

Derivado (fórmula): liq_1h_share_24h = liq 1h / liq 24h × 100 = 534.450 / 485.550.000 × 100 = 0,11. Reparto uniforme = 4,17; por debajo significa que la purga se está apagando.

Verificación cruzada A1 vs C1 (liquidaciones 24 h): $485,61M (barra de A1, 21:36 UTC) vs $485,55M (C1, 21:44 UTC) → 0,01%, dentro de tolerancia.

Live Liquidations (30 m, ventana del panel): $145,60K en 48 órdenes; última actualización 18:43:49 (sitio, UTC-3) = 2026-11-27T21:43:49 UTC.

## C2 · Liquidation Heatmap por precio

URL: https://www.coinglass.com/LiquidationHeatMap/BTC — captura 2026-11-27T21:44 UTC Cabecera: Binance BTCUSDT Liquidation Heatmap · Model 1 · Pair BTCUSDT · Binance · Range 24 hour · Updated 18:44 (sitio, UTC-3) = 2026-11-27T21:44 UTC.

Niveles clave (4 arriba y 4 abajo), con tamaño y distancia desde el precio:

| Lado | Precio | Tamaño | Distancia |
|---|---|---|---|
| Arriba · liquidación de cortos | 62,829 | 19.5M | +5.08% |
| Arriba · liquidación de cortos | 62,233 | 33.0M | +4.08% |
| Arriba · liquidación de cortos | 62,016 | 21.9M | +3.72% |
| Arriba · liquidación de cortos | 60,715 | 18.9M | +1.54% |
| Abajo · liquidación de largos | 59,089 | 18.5M | -1.18% |
| Abajo · liquidación de largos | 58,763 | 21.3M | -1.72% |
| Abajo · liquidación de largos | 58,492 | 29.0M | -2.18% |
| Abajo · liquidación de largos | 57,896 | 18.8M | -3.17% |

Market overview: Open liquidation levels (total) 453,0M · Longs (below price) 169,5M (37%) · Shorts (above price) 283,5M (63%) · Liquidated in 24h $63,0M, de los cuales largos $30,9M / cortos $32,1M (dato que requiere sesión iniciada; la sesión estaba activa) · Largest single level 39,0M (precio no publicado) · Price step / column period 54,21 / 5m.

Verificación: 169,5 + 283,5 = 453,0 (OK) · 169,5/453,0 = 37,4% y 283,5/453,0 = 62,6% contra 37%/63% declarados (OK) · 30,9 + 32,1 = 63,0 (OK).

Derivado (fórmula): liqmap_ratio_cercania = distancia del primer nivel en contra del largo (abajo, 1,18%) / distancia del primer nivel a favor (arriba, 1,54%) = 0,766. Menor a 1: el riesgo está más cerca que el premio.

## C3 · Top Liquidation Events

URL: https://www.coinglass.com/pro/futures/liquidation-events — captura 2026-11-27T21:45 UTC Tabla histórica de los mayores eventos (la página lista 52 filas; casi no cambia entre días).

| Rank | Fecha | Liquidaciones | Long | Short | Liq. Traders | BTC Amplitude (%) | Evento |
|---|---|---|---|---|---|---|---|
| 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 50 | 2021-02-09 | $1.12B | $908.31M | $208.38M | 186.62K | 8.18 | - |

Piso del registro (fila 50): $1,12B. El total de 24 h de hoy ($485,55M) no lo supera: liq_24h_entra_top50 = false.

## C4 · Liquidation Levels

URL: https://www.coinglass.com/liquidation-levels/BTC — captura 2026-11-27T21:45 UTC Vista por defecto: Binance · BTCUSDT · 3D · 1m. Last price 59.803,6 (−1,73% 24h).

Nearest short magnet zone: 60.585,1 – 60.844,7 · +1,53% · Strength 284

Nearest long magnet zone: 58.211,4 – 58.804,8 · −2,16% · Strength 515

CLLD (Cumulative Liquidation Levels Delta): −1.090 · ▼ Bearish turn 11-26 23:30 (sitio, UTC-3) = 2026-11-27T02:30 UTC · “More short levels · 1h change +8”

Frase del sitio sobre el CLLD, transcripta: “CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals.” El giro del CLLD no es señal.

Giros recientes: ▼ Bearish 11-26 23:30 (= 2026-11-27T02:30 UTC) · ▲ Bullish 11-26 19:12 (= 2026-11-26T22:12 UTC) · ▼ Bearish 11-25 02:53 (= 2026-11-25T05:53 UTC). En la ventana: 1 giro alcista, 2 bajistas.

### Niveles clave ±2% (ordenados por fuerza)

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 60,826.1 | +1.71% | Mid leverage | 65.7 |
| Short | 60,714.9 | +1.52% | Mid leverage | 37.1 |
| Short | 60,677.8 | +1.46% | Mid leverage | 68.6 |
| Short | 60,640.7 | +1.40% | Mid leverage | 49.0 |
| Short | 60,232.7 | +0.72% | High leverage | 39.4 |
| — Last price 59,803.6 — |  |  |  |  |
| Long | 59,008.8 | -1.33% | High leverage | 21.4 |
| Long | 58,749.2 | -1.76% | Mid leverage | 22.0 |
| Long | 58,712.1 | -1.83% | Mid leverage | 34.4 |
| Long | 58,675.0 | -1.89% | High leverage | 80.4 |
| Long | 58,600.8 | -2.01% | High leverage | 75.2 |

### Fuerza por banda de distancia (cubre hasta ±10%)

Totales: Shorts 1.758 · Longs 1.689

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 85 | 92 |
| 1–2% | 371 | 330 |
| 2–3% | 226 | 448 |
| 3–5% | 713 | 635 |
| 5–10% | 363 | 184 |

Verificación: 85+371+226+713+363 = 1.758 (OK) · 92+330+448+635+184 = 1.689 (OK).

### Por tier de apalancamiento (cuenta todos los niveles)

Totales: Shorts 1.758 · Longs 1.689 · Total 3.447

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 619 | 675 |
| Mid leverage | 903 | 915 |
| Low leverage | 237 | 99 |

Verificación: 619+903+237 = 1.759 vs 1.758 (redondeo, OK) · 675+915+99 = 1.689 (OK). Hoy los totales de los dos paneles coinciden; que no coincidan es esperable por sus alcances distintos y no sería anomalía.

### Top 3 zonas imán por lado (±10%, bandas de niveles abiertos adyacentes fusionados)

Shorts se liquidan:

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 62,105.7 – 62,402.4 | +4.12% | 289 | 0.50% |
| 2 | 60,585.1 – 60,844.7 | +1.53% | 284 | 0.43% |
| 3 | 62,773.3 – 63,181.2 | +5.30% | 227 | 0.68% |

Longs se liquidan:

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 58,211.4 – 58,804.8 | -2.16% | 515 | 0.99% |
| 2 | 57,655.1 – 58,137.2 | -3.18% | 376 | 0.81% |
| 3 | 57,061.6 – 57,247.1 | -4.42% | 212 | 0.31% |

### Balance de campo cercano (±3%)

Longs 56% · 858 · Shorts 44% · 682. Texto del sitio: “Heavier on longs: a down-move would be amplified by long liquidations · short share −20 pts vs 24h ago”.

Nota de consistencia: sumando las bandas 0–1%, 1–2% y 2–3%, los shorts dan 682 (coincide exacto) y los longs 870 contra los 858 del panel de campo cercano (1,4% de diferencia, dentro de tolerancia; las dos vistas recortan el ±3% de forma ligeramente distinta).
