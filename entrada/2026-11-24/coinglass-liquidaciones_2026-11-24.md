---
schema: 3
doc: liquidaciones
fecha: 2026-11-24
captura_utc_inicio: 2026-11-24T21:44:16Z
captura_utc_fin: 2026-11-24T21:45:42Z
btc_precio: 59813.6
viewport: 1600x1200
liq_1h_total: 2630000
liq_4h_total: 15560000
liq_4h_long: 9000000
liq_4h_short: 6560000
liq_12h_total: 201140000
liq_24h_total: 388280000
liq_24h_long: 307880000
liq_24h_short: 80400000
liq_24h_long_pct: 79.3
liq_1h_share_24h: 0.68
liq_btc_24h: 130420000
liq_eth_24h: 66010000
liq_acciones_tokenizadas_24h: 53561000
liq_metales_24h: 9550000
liq_traders_24h: 102245
liq_orden_mayor_usd: 3630000
liq_orden_mayor_venue: Binance
liq_orden_mayor_lado: long
liq_orden_mayor_precio: 60752.24
liq_exchange_mayor_cuota: 42.5
liq_top50_piso: 1120000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1 / BTCUSDT / Binance / 24 hour"
liqmap_total_abierto: 1070000000
liqmap_longs_abajo: 346900000
liqmap_longs_pct: 33
liqmap_shorts_arriba: 719800000
liqmap_shorts_pct: 67
liqmap_nivel_mayor_usd: 40800000
liqmap_nivel_mayor_precio: 61233
liqmap_liquidado_24h: 43000000
liqmap_liquidado_24h_longs: 31800000
liqmap_liquidado_24h_shorts: 11200000
liqmap_primer_arriba_dist_pct: 2.37
liqmap_primer_abajo_dist_pct: -1.14
liqmap_ratio_cercania: 0.481
liqlevels_vista: "3D / 1m"
liqlevels_iman_short_rango: "60660.5-61215.8"
liqlevels_iman_short_dist_pct: 1.87
liqlevels_iman_short_fuerza: 501
liqlevels_iman_long_rango: "58479.0-59232.6"
liqlevels_iman_long_dist_pct: -1.63
liqlevels_iman_long_fuerza: 754
liqlevels_campo_cercano_longs_pct: 54
liqlevels_campo_cercano_short_cambio_24h_pts: 24
liqlevels_fuerza_shorts_total: 2224
liqlevels_fuerza_longs_total: 1131
liqlevels_fuerza_shorts_total_tier: 2248
liqlevels_fuerza_longs_total_tier: 1131
liqlevels_clld: -332
liqlevels_clld_ultimo_giro: 2026-11-24T13:09
anomalias:
---


"C1: la tabla 'Exchange Liquidations' se sirvio en su ventana por defecto de 4h, no 24h. liq_exchange_mayor_cuota (42.5, Binance) se toma del panel 'Largest exchange share', que si es de 24h; la tabla por exchange se transcribe rotulada como 4h."

"C1: la suma de acciones tokenizadas (liq_acciones_tokenizadas_24h) solo incluye los simbolos con valor visible (SOXL, NVDA, SNDK, SKHYNIX, MU, XYZ:SOXL, XYZ:ANT). El heatmap lista otros XYZ:* (NVDA, ORCL, SPCX, XYZ100, NBIS, SNDK, AMD) sin cifra: quedan fuera y la suma es un piso, no un total."

"C1: el bloque 'Top 10 Liquidation Events' de esta pagina viene vacio (solo cabecera 'Rank / Time / Liquidations / Event'), como en corridas anteriores. El dato se toma de C3."

# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);

# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_, libro_agregado_,

# muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi, viewport;

# oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance_1pct

# y se agregan las vistas libro_futagg_, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h,

# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC

# (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass · Liquidaciones · 2026-11-24

Fecha: martes 24 de noviembre de 2026

Hora local de inicio (UTC-3): 18:44

Ventana UTC de este bloque: 2026-11-24T21:44:16Z / 2026-11-24T21:45:42Z

Método: extracción por JavaScript sobre el DOM, con sesión de CoinGlass iniciada (necesaria para "Liquidated in 24h" en C2). Viewport 1600x1200.

Anomalías: 3 (ver frontmatter).

## Síntesis de liquidaciones

$388,28M en 24h, de los cuales $307,88M son largos (79,3%). El día fue de largos liquidados, con amplio margen.

La purga se está apagando. liq_1h_share_24h = 0,68 contra un reparto uniforme de 4,17: la última hora aportó una sexta parte de lo que le correspondería. Las 12h concentran $201,14M (52% del total de 24h), es decir que el grueso ocurrió antes y la ventana de 24h lo sigue arrastrando.

Las últimas 4h cambian de signo en el detalle: $9,00M largos contra $6,56M cortos, pero en 1h los cortos dominan ($1,95M vs $679K). El último tramo liquidó cortos, no largos.

El mapa de C2 está claramente inclinado: $719,8M de niveles de cortos arriba (67%) contra $346,9M de largos abajo (33%). Hay el doble de combustible por encima del precio.

Pero el riesgo está más cerca que el premio: liqmap_ratio_cercania = 0,481. El primer nivel contra un largo está a −1,14% y el primero a favor a +2,37%. La asimetría de tamaño favorece al alza; la de distancia, a la baja.

C4 lo confirma desde otro modelo: la zona imán de largos (58.479–59.232, fuerza 754) está a −1,63% y es más fuerte que la de cortos (60.660–61.215, fuerza 501) a +1,87%. En campo cercano (±3%) los largos son 54% de la fuerza abierta.

Dos medidas del mapa discrepan en dirección y ninguna es anomalía: C2 dice más cortos arriba sobre todo el rango; C4 dice más largos en el entorno inmediato. Son alcances distintos (todo el libro vs ±3%) y se registran los dos.

Las acciones tokenizadas aportaron al menos $53,6M de liquidaciones en 24h, con SOXL ($18,95M) por delante de ETH-salvo-BTC en el ranking. Es un recordatorio de que el libro de perpetuos de CoinGlass ya es, en parte, un libro de equities apalancadas.

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations

Captura: 2026-11-24T21:44:16Z

Totales por ventana

| Ventana | Total | Long | Short | Verificación long+short |
|---|---|---|---|---|
| 1h Rekt | $2.63M | $679.43K | $1.95M | $2.63M ✓ |
| 4h Rekt | $15.56M | $9.00M | $6.56M | $15.56M ✓ |
| 12h Rekt | $201.14M | $154.02M | $47.12M | $201.14M ✓ |
| 24h Rekt | $388.28M | $307.88M | $80.40M | $388.28M ✓ |

Reparto 24h: Long 79,3% · Short 20,7% (verificación: 307,88/388,28 = 79,29% ✓)

Frase del sitio: "in the past 24 hours, 102.245 traders liquidated. Total liquidations were $388.28M. The largest observed liquidation order was on Binance - BTCUSDT, valued at $3.63M."

Traders liquidados 24h: 102.245

Orden mayor observada 24h: $3,63M · Binance · BTCUSDT · Long · $60.752,24

Mayor cuota por exchange (24h): Binance 42,5%

Heatmap por activo (24h)

| Activo | Liq 24h | Long% |
|---|---|---|
| BTC | $130.42M | 77.6% |
| ETH | $66.01M | 76.2% |
| Other | $36.56M | 82.4% |
| SOXL | $18.95M | - |
| SOL | $17.46M | - |
| ZEC | $13.77M | - |
| SNDK | $10.27M | - |
| NVDA | $8.29M | - |
| XYZ:SOXL | $6.89M | - |
| XAU | $5.50M | - |
| XYZ:ANT | $5.17M | - |
| HYPE | $4.06M | - |
| XAG | $4.05M | - |
| NEAR | $3.74M | - |
| ANT | $3.41M | - |

Verificación: BTC long% del heatmap (77,6%) contra la tabla por activo: $101,19M long / $130,42M total = 77,59% ✓.

Otros símbolos del heatmap sin cifra expuesta: XRP, SOXS, SNXX, XYZ:NVDA, SPCX, MU, LISTA, KORU, XYZ:ORCL, SKHYNIX, BLESS, XYZ:SPCX, DOGE, EVAA, MMT, XYZ:XYZ100, XYZ:NBIS, CL, SKHY, 1000PEPE, XYZ:SNDK, PUMP, ANTHROPIC, TRUMP, MON, BNB, MUU, SUI, UNI, INJ, AKE, WLD, ENA, PEPE, XYZ:AMD.

Exchange Liquidations — ventana 4h (la página se sirvió en su default de 4h, no 24h)

| Exchange | Liquidations | Long | Short | Market share | Long/Short |
|---|---|---|---|---|---|
| All | $15.56M | $9.00M | $6.56M | 100.0% | 57.9% Long |
| Binance | $7.92M | $4.41M | $3.51M | 50.9% | 55.7% Long |
| OKX | $3.05M | $2.45M | $599.30K | 19.6% | 80.3% Long |
| Hyperliquid | $1.50M | $411.75K | $1.09M | 9.7% | 72.6% Short |
| Bybit | $1.46M | $894.78K | $564.48K | 9.4% | 61.3% Long |
| Gate | $879.71K | $433.11K | $446.60K | 5.7% | 50.8% Short |
| Bitget | $462.31K | $259.37K | $202.94K | 3.0% | 56.1% Long |
| Aster | $130.96K | $91.54K | $39.42K | 0.8% | 69.9% Long |
| Lighter | $84.76K | $24.43K | $60.33K | 0.5% | 71.2% Short |
| HTX | $67.07K | $24.48K | $42.59K | 0.4% | 63.5% Short |
| Bitfinex | $710.68 | $710.68 | $0 | 0.0% | 100.0% Long |

Suma de cuotas: 100,0% ✓.

Tabla por activo y ventana (incluye acciones y metales tokenizados) — top 20

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $59813.6 | -2.44% | $3.34K | $517.84K | $2.38M | $2.82M | $35.87M | $19.92M | $101.19M | $29.23M |
| 2 | ETH | $1678.49 | -2.49% | $7.33K | $281.25K | $966.80K | $618.54K | $17.11M | $8.70M | $50.31M | $15.70M |
| 3 | SOL | $69.28 | -4.38% | $0 | $42.22K | $264.00K | $51.93K | $7.56M | $407.78K | $16.44M | $1.01M |
| 4 | HYPE | $59.677 | -7.44% | $610.55 | $2.16K | $461.43K | $4.55K | $1.89M | $94.05K | $3.57M | $486.56K |
| 5 | XRP | $0.92 | -2.24% | $0 | $1.59K | $141.86K | $20.53K | $2.31M | $433.04K | $3.71M | $789.86K |
| 6 | XAU | $3559.8 | -2.21% | $17.79 | $604.56 | $487.57K | $625.94 | $3.23M | $328.90K | $4.91M | $589.31K |
| 7 | ZEC | $728.47 | -7.74% | $18.34K | $126.78K | $207.52K | $251.23K | $4.67M | $936.77K | $11.04M | $2.73M |
| 8 | NVDA | $153.92 | -6.78% | $5.40K | $142.08K | $41.36K | $148.44K | $4.12M | $1.21M | $6.28M | $2.01M |
| 9 | BNB | $549.44 | -1.69% | $2.70K | $0 | $3.46K | $5.84K | $125.25K | $74.57K | $896.31K | $95.25K |
| 10 | SOXL | $32.47 | -24.49% | $27.69K | $27.30K | $512.60K | $224.41K | $11.40M | $2.74M | $14.87M | $4.08M |
| 11 | DOGE | $0.05522 | -2.61% | $0 | $414.22 | $10.59K | $3.20K | $586.94K | $57.58K | $1.21M | $247.72K |
| 12 | SPCX | $126.59 | -5.39% | $22.75 | $0 | $64.60K | $8.23K | $2.37M | $37.84K | $2.55M | $41.09K |
| 13 | NEAR | $2.849 | -4.72% | $75.05 | $10.82K | $5.39K | $55.62K | $2.29M | $173.05K | $3.45M | $291.03K |
| 14 | SKHYNIX | $811.08 | -8.07% | $0 | $907.20 | $4.48K | $4.59K | $685.27K | $100.39K | $1.15M | $527.48K |
| 15 | ANT | $81.68 | -6.68% | $1.14K | $111.41K | $8.21K | $134.23K | $2.78M | $374.23K | $3.04M | $375.19K |
| 16 | XAUT | $3545.22 | -2.14% | $463.98 | $0 | $111.52K | $0 | $329.36K | $9.70K | $357.84K | $13.90K |
| 17 | MU | $628.12 | -11.26% | $974.47 | $0 | $16.14K | $1.28K | $1.15M | $198.83K | $1.66M | $643.80K |
| 18 | GOOGL | $279.66 | -1.31% | $1.42K | $0 | $1.42K | $582.48 | $134.76K | $4.34K | $150.36K | $12.36K |
| 19 | CL | $81.73 | +1.53% | $348.86 | $0 | $4.02K | $14.22K | $148.96K | $570.02K | $468.55K | $675.65K |
| 20 | SNDK | $77.46 | -11.99% | $13.15K | $92.22K | $228.80K | $204.37K | $5.66M | $1.13M | $8.18M | $2.10M |

Composición de liq_acciones_tokenizadas_24h (piso, no total): SOXL $18,95M + NVDA $8,29M + SNDK $10,28M + SKHYNIX $1,677M + MU $2,304M + XYZ:SOXL $6,89M + XYZ:ANT $5,17M = $53,561M. Los demás XYZ:* del heatmap no exponen cifra y quedan fuera.

Composición de liq_metales_24h: XAU $5,499M (4,91 long + 0,589 short, coincide con el heatmap $5,50M) + XAG $4,05M = $9,55M. XAUT ($371,74K) es oro tokenizado en formato de token, no un futuro de metal: queda fuera y se registra aquí para que la serie sea reproducible.

Live Liquidations (contexto): $554,00K en 30 minutos, 108 órdenes, actualizado 18:44:03 (sitio, UTC-3) = 2026-11-24T21:44:03Z. El propio panel advierte "30 minutes of data · May be below the market total".

Derivado · liq_1h_share_24h

liq_1h_share_24h = liq 1h / liq 24h × 100 = 2.630.000 / 388.280.000 × 100 = 0,677 → 0,68



Reparto uniforme = 4,17. Con 0,68, la purga se está apagando (la última hora aportó el 16% de lo que le tocaría por reparto uniforme).

## C2 · Liquidation Heatmap por precio

URL: https://www.coinglass.com/LiquidationHeatMap/BTC

Captura: 2026-11-24T21:44:52Z

Cabecera: Binance BTCUSDT Liquidation Heatmap · Model 1 · Pair BTCUSDT · Binance · Range 24 hour · Updated 18:44 (sitio, UTC-3) = 2026-11-24T21:44Z · Intensity ≥0% · 0 – ≤100% · 40,8M

Niveles clave — 4 arriba y 4 abajo

| Lado | Precio | Tamaño | Distancia |
|---|---|---|---|
| Arriba · short liq. | 61,233 | 40.8M | +2.37% |
| Arriba · short liq. | 61,083 | 34.7M | +2.12% |
| Arriba · short liq. | 60,933 | 37.8M | +1.87% |
| Arriba · short liq. | 60,633 | 31.0M | +1.37% |
| Abajo · long liq. | 59,133 | 35.7M | -1.14% |
| Abajo · long liq. | 58,984 | 17.0M | -1.39% |
| Abajo · long liq. | 58,734 | 13.0M | -1.81% |
| Abajo · long liq. | 58,534 | 13.9M | -2.14% |

Market overview

Open liquidation levels (total): $1,07B

Longs (below price): $346,9M · 33%

Shorts (above price): $719,8M · 67%

Liquidated in 24h: $43,0M, de los cuales longs $31,8M / shorts $11,2M (requiere sesión iniciada; la sesión estaba activa)

Largest single level: $40,8M (en 61.233)

Price step / column period: 49,99 / 5m

Verificaciones: longs + shorts = 346,9 + 719,8 = $1.066,7M ≈ $1,07B ✓ (0,3%). Reparto 32,5%/67,5% contra 33%/67% declarado ✓. Liquidado 24h: 31,8 + 11,2 = $43,0M ✓.

Derivado · liqmap_ratio_cercania

liqmap_ratio_cercania = dist% del primer nivel en contra del largo (abajo) / dist% del primer nivel a favor (arriba)

= 1,14 / 2,37 = 0,481



Menor a 1: el riesgo está más cerca que el premio. Para un largo, el primer imán adverso está a −1,14% y el primero favorable a +2,37%: hay que recorrer el doble de distancia hacia arriba para alcanzar el primer nivel de cortos.

Nota de contraste con C1: el "Liquidated in 24h" de este panel ($43,0M) mide solo BTCUSDT en Binance, mientras que liq_btc_24h de C1 ($130,42M) mide BTC en todos los venues y pares. No son la misma cifra y no se comparan.

## C3 · Top Liquidation Events

URL: https://www.coinglass.com/pro/futures/liquidation-events

Captura: 2026-11-24T21:45:21Z

Tabla histórica (52 filas servidas). Se transcriben las 3 primeras y la fila 50, según método.

| # | Fecha | Liquidaciones | Long | Short | Liq. Traders | Amplitud BTC (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 50 | 2021-02-09 | $1.12B | $908.31M | $208.38M | 186.62K | 8.18 | - |

liq_top50_piso = $1,12B (total de la fila 50, el piso del registro).

24h de hoy: $388,28M. $388,28M < $1,12B → liq_24h_entra_top50: false. El día de hoy no se acerca al registro histórico: está 2,9 veces por debajo del piso.

## C4 · Liquidation Levels

URL: https://www.coinglass.com/liquidation-levels/BTC

Captura: 2026-11-24T21:45:41Z

Vista: Binance BTCUSDT · 3D · 1m (por defecto) · Last price 59.828,4 (−2,14% 24h)

Zonas imán más cercanas

| Lado | Rango | Distancia | Fuerza |
|---|---|---|---|
| Nearest short magnet zone | 60.660,5 – 61.215,8 | +1,87% | 501 |
| Nearest long magnet zone | 58.479,0 – 59.232,6 | −1,63% | 754 |

CLLD · Cumulative Liquidation Levels Delta: −332 · ▲ Bullish turn 11-24 10:09 (sitio, UTC-3) = 2026-11-24T13:09Z · "More short levels · 1h change −3"

Giros recientes: ▲ Bullish 11-24 10:09 · ▼ Bearish 11-23 11:17 · ▲ Bullish 11-22 02:45 (horas del sitio, UTC-3; en UTC: 2026-11-24T13:09, 2026-11-23T14:17, 2026-11-22T05:45). ▲ Bullish turns 2 · ▼ Bearish turns 1.

Frase del sitio, transcrita según método: "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." El giro del CLLD no es señal.

Niveles clave dentro de ±2%, ordenados por fuerza

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 61,037.3 | +2.02% | High leverage | 71.2 |
| Short | 60,997.6 | +1.95% | High leverage | 45.6 |
| Short | 60,958.0 | +1.89% | High leverage | 31.0 |
| Short | 60,878.6 | +1.76% | High leverage | 50.4 |
| Short | 60,799.3 | +1.62% | High leverage | 55.4 |
| — Last price 59,828.4 — |  |  |  |  |
| Long | 59,133.5 | -1.16% | High leverage | 79.0 |
| Long | 59,093.8 | -1.23% | Mid leverage | 54.1 |
| Long | 58,895.5 | -1.56% | Mid leverage | 44.8 |
| Long | 58,736.8 | -1.82% | Mid leverage | 60.3 |
| Long | 58,657.5 | -1.96% | Mid leverage | 49.5 |

Los cinco niveles de cortos son todos High leverage; cuatro de los cinco de largos son Mid leverage. El combustible de arriba es más frágil (mayor apalancamiento, se dispara con menos movimiento); el de abajo, más resistente.

Strength by distance (solo hasta ±10%) — Shorts 2.224 · Longs 1.131

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 43 | 60 |
| 1–2% | 416 | 585 |
| 2–3% | 423 | 351 |
| 3–5% | 597 | 134 |
| 5–10% | 744 | 0 |

Verificación: shorts 43+416+423+597+744 = 2.223 vs 2.224 ✓ · longs 60+585+351+134+0 = 1.130 vs 1.131 ✓.

Lectura: hasta el 2%, los largos tienen más fuerza que los cortos (645 vs 459). Recién a partir del 3% los cortos dominan de forma aplastante, y entre 5% y 10% los largos no tienen nada (0). El mapa de arriba es grande pero lejano.

By leverage tier (cuenta todos los niveles) — Shorts 2.248 · Longs 1.131 · Total 3.379

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 876 | 315 |
| Mid leverage | 1,206 | 614 |
| Low leverage | 166 | 202 |

Verificación: shorts 876+1.206+166 = 2.248 ✓ · longs 315+614+202 = 1.131 ✓ · total 3.379 ✓.

Que los totales de "Strength by distance" (2.224/1.131) y "By leverage tier" (2.248/1.131) no coincidan es esperable (alcances distintos: el primero cubre solo hasta ±10%) y no es anomalía.

Magnet zones · top 3 por lado dentro de ±10%

| Lado | # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|---|
| Shorts get liquidated | 1 | 60,660.5 – 61,215.8 | +1.87% | 501 | 0.93% |
| Shorts get liquidated | 2 | 61,255.4 – 62,009.1 | +2.97% | 489 | 1.26% |
| Shorts get liquidated | 3 | 62,366.0 – 62,762.7 | +4.61% | 258 | 0.66% |
| Longs get liquidated | 1 | 58,479.0 – 59,232.6 | -1.63% | 754 | 1.26% |
| Longs get liquidated | 2 | 58,082.4 – 58,479.0 | -2.56% | 191 | 0.66% |
| Longs get liquidated | 3 | — | — | — | No significant zone on this side |

La zona de largos #1 (fuerza 754) es la zona individual más fuerte del mapa en cualquiera de los dos lados, y es también la más cercana.

Near-field balance (±3% del precio)

Longs 54% · 988 · Shorts 46% · 845

Texto del sitio: "Balanced: neither side adds much fuel to a move · short share +24 pts vs 24h ago"

Short share, últimas 24h: referencia 50% = balanceado

El campo cercano se inclinó fuertemente hacia los cortos en 24 horas (+24 puntos de cuota short) pero sigue con mayoría de largos. Los totales del campo cercano (845/988) no coinciden exactamente con la suma de las bandas 0–3% de "Strength by distance" (882/996) porque el campo cercano usa el ±3% exacto y las bandas son discretas: diferencia de frontera, no anomalía.
