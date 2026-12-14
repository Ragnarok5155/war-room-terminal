---
schema: 3
doc: liquidaciones
fecha: 2026-11-23
captura_utc_inicio: 2026-11-23T21:42:29
captura_utc_fin: 2026-11-23T21:43:45
btc_precio: 61274
viewport: 1600x1200
liq_1h_total: 4040000
liq_4h_total: 63760000
liq_4h_long: 55670000
liq_4h_short: 8090000
liq_12h_total: 645840000
liq_24h_total: 769850000
liq_24h_long: 250400000
liq_24h_short: 519450000
liq_24h_long_pct: 32.5
liq_1h_share_24h: 0.525
liq_btc_24h: 322760000
liq_eth_24h: 166820000
liq_acciones_tokenizadas_24h: 88158000
liq_metales_24h: 11612000
liq_traders_24h: 125107
liq_orden_mayor_usd: 17830000
liq_orden_mayor_venue: "Hyperliquid"
liq_orden_mayor_lado: "Short"
liq_orden_mayor_precio: 64255.00
liq_exchange_mayor_cuota: 38.1
liq_top50_piso: 1120000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1"
liqmap_total_abierto: 749300000
liqmap_longs_abajo: 273300000
liqmap_longs_pct: 36
liqmap_shorts_arriba: 476000000
liqmap_shorts_pct: 64
liqmap_nivel_mayor_usd: 60700000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: 97500000
liqmap_liquidado_24h_longs: 34100000
liqmap_liquidado_24h_shorts: 63300000
liqmap_primer_arriba_dist_pct: 0.98
liqmap_primer_abajo_dist_pct: -1.03
liqmap_ratio_cercania: 1.051
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "62431.2-62797.5"
liqlevels_iman_short_dist_pct: 2.20
liqlevels_iman_short_fuerza: 152
liqlevels_iman_long_rango: "59821.3-60370.7"
liqlevels_iman_long_dist_pct: -1.91
liqlevels_iman_long_fuerza: 659
liqlevels_campo_cercano_longs_pct: 76
liqlevels_campo_cercano_short_cambio_24h_pts: -18
liqlevels_fuerza_shorts_total: 1247
liqlevels_fuerza_longs_total: 2643
liqlevels_fuerza_shorts_total_tier: 1247
liqlevels_fuerza_longs_total_tier: 2887
liqlevels_clld: -71
liqlevels_clld_ultimo_giro: 2026-11-23T13:55
anomalias:
---


"C2 'Largest single level' declara 60.7M pero el nivel mas grande listado en el panel de niveles clave es 58.9M (63,978). El nivel mayor cae fuera del rango +-6% que muestra la lista: liqmap_nivel_mayor_usd se archiva en 60700000 y liqmap_nivel_mayor_precio en null porque el panel no expone su precio."

"C1 liq_acciones_tokenizadas_24h es suma parcial: solo incluye los activos con valor visible (NVDA 18.74M, SOXL 16.21M, SNDK 13.79M, XYZ:SOXL 14.53M, XYZ:NVDA 11.28M, XYZ:SP500 10.50M, MU 1.789M, SKHYNIX 1.319M). Otros XYZ:* del heatmap (XYZ:XYZ100, XYZ:BRENTOIL, XYZ:NBIS, XYZ:CRWV, XYZ:ANT) aparecen sin monto y quedan fuera."

"C1 la tabla Exchange Liquidations abre en la ventana 4h (All = 63.76M), no en 24h: las cuotas por exchange de esa tabla son de 4h. La cuota de 38.1% de Binance proviene del panel '24h liquidation breakdown', que si es de 24h."

"C1 el bloque 'Top 10 Liquidation Events' viene vacio ('No matching data'), como esta previsto. Los datos del top historico salen de C3."

# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días); cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_, libro_agregado_, muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi, viewport; oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance1pct y se agregan las vistas libro_futagg, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h, liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass · Liquidaciones · 2026-11-23

Fecha: lunes 23 de noviembre de 2026

Hora local de captura (UTC-3): 18:42 – 18:43

Ventana UTC: 2026-11-23T21:42:29 – 2026-11-23T21:43:45

Método: extracción por JavaScript sobre el DOM, viewport 1600×1200, sesión de CoinGlass iniciada (necesaria para "Liquidated in 24h" de C2, que se leyó correctamente).

Anomalías: 4 (nivel mayor de C2 fuera del rango listado; suma parcial de acciones tokenizadas; tabla de exchanges de C1 en ventana de 4 h; bloque Top 10 de C1 vacío, previsto).

## Síntesis de liquidaciones

La purga está apagada. liq_1h_share_24h = 0,525 contra un reparto uniforme de 4,17: la última hora aportó una octava parte de lo que le correspondería. $4,04 M en 1 h frente a $769,85 M en 24 h.

El daño de las 24 h fue mayoritariamente de shorts: $519,45 M contra $250,40 M de longs (67,5% / 32,5%). Pero la secuencia importa: en las últimas 4 h se dio vuelta — $55,67 M de longs contra $8,09 M de shorts, 87,3% long. El short squeeze ocurrió temprano en la ventana; lo reciente es sangrado de longs.

En BTC específicamente: $322,76 M en 24 h, 69,7% shorts ($224,86 M contra $97,90 M de longs). ETH $166,82 M (65,6% shorts).

El mapa de niveles abiertos está cargado hacia arriba en dinero y hacia abajo en fuerza, y eso no es contradictorio: son dos medidas distintas. C2 (Model 1, BTCUSDT Binance, 24 h) tiene $476,0 M en shorts arriba contra $273,3 M en longs abajo (64/36). C4, que pondera por apalancamiento, da fuerza 2.643 a los longs contra 1.247 a los shorts, y un campo cercano ±3% con 76% de longs.

El premio está marginalmente más cerca que el riesgo: liqmap_ratio_cercania = 1,051 (primer nivel a favor del largo a +0,98%, primer nivel en contra a −1,03%). Prácticamente simétrico.

La zona imán de longs es el objeto más pesado del mapa: 59.821,3 – 60.370,7 a −1,91% con fuerza 659, más del cuádruple de la zona imán de shorts más cercana (62.431,2 – 62.797,5 a +2,20%, fuerza 152). Un movimiento a la baja se amplifica; uno al alza, menos.

El campo cercano se movió fuerte: la cuota de shorts cayó 18 puntos en 24 h, hasta 24%. El libro de niveles se re-llenó de longs mientras el precio no se movía.

Las $769,85 M de hoy no entran en el top-50 histórico: el piso de ese registro es $1,12 B (fila 50, 2021-02-09).

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations

Captura: 2026-11-23T21:42:29 UTC

### Totales por ventana

| Ventana | Total | Long | Short | Verificación long+short |
|---|---|---|---|---|
| 1h Rekt | $4.04M | $3.54M | $502.00K | 4.042 ✓ |
| 4h Rekt | $63.76M | $55.67M | $8.09M | 63.76 ✓ |
| 12h Rekt | $645.84M | $217.10M | $428.74M | 645.84 ✓ |
| 24h Rekt | $769.85M | $250.40M | $519.45M | 769.85 ✓ |

Derivado (fórmula en el cuerpo, valor en el frontmatter): liq_1h_share_24h = liq 1h / liq 24h × 100 = 4,04 / 769,85 × 100 = **0,525**. Reparto uniforme = 4,17. Por debajo: la purga se está apagando.

### Heatmap por activo (24 h)

BTC $322,76 M (Short 69,7%) · ETH $166,82 M (Short 65,6%) · Other $48,88 M · SOL $30,59 M · NVDA $18,74 M · SOXL $16,21 M · ZEC $16,03 M · XYZ:SOXL $14,53 M · SNDK $13,79 M · XRP $12,64 M · XYZ:NVDA $11,28 M · XYZ:SP500 $10,50 M. Siguen sin monto visible: XAU, HYPE, XYZ:XYZ100, SOXS, XAG, XYZ:BRENTOIL, NEAR, DOGE, KORU, XYZ:NBIS, ENA, SUI, ANT, 1000PEPE, BLESS, BNB, XYZ:CRWV, IO:NVDA, SNXX, MU, SPCX, PROM, PIEVERSE, BZ, UNI, TRUMP, PEPE, SKHYNIX, LINK, PUMP, BCH, WLD, ADA, ANTHROPIC, AAVE, ACE, ARIA, XYZ:ANT.

Verificación BTC long%: 97,90 / 322,76 = 30,33% → short 69,67%, contra el 69,7% que declara el heatmap ✓.

### Frase del sitio y orden mayor

"According to CoinGlass, in the past 24 hours, 125.107 traders liquidated. Total liquidations were $769.85M. The largest observed liquidation order was on Hyperliquid - BTC-USD, valued at $17.83M."

24h liquidation breakdown: Long 32,5% · Short 67,5%

Largest exchange share: Binance 38,1%

Largest observed order · 24h: $17,83 M — Hyperliquid · BTC-USD · Short · $64.255,00

### Exchange Liquidations (la tabla abre en ventana 4h)

| Exchange | Liquidations | Long | Short | Cuota | Long/Short |
|---|---|---|---|---|---|
| All | $63.76M | $55.67M | $8.09M | 100.0% | 87.3% Long |
| Binance | $28.29M | $23.35M | $4.94M | 44.4% | 82.5% Long |
| Hyperliquid | $11.18M | $11.11M | $71.55K | 17.5% | 99.4% Long |
| OKX | $8.77M | $7.87M | $897.31K | 13.8% | 89.8% Long |
| Gate | $5.21M | $4.74M | $469.25K | 8.2% | 91.0% Long |
| Bybit | $5.20M | $4.60M | $592.25K | 8.2% | 88.6% Long |
| Bitget | $2.93M | $2.74M | $185.28K | 4.6% | 93.7% Long |
| Aster | $1.08M | $884.91K | $194.20K | 1.7% | 82.0% Long |
| HTX | $779.59K | $43.67K | $735.92K | 1.2% | 94.4% Short |
| Lighter | $168.48K | $160.74K | $7.74K | 0.3% | 95.4% Long |
| Bitfinex | $164.78K | $164.78K | $0 | 0.3% | 100.0% Long |

Suma de cuotas: 100,0% ✓. En las últimas 4 h, Hyperliquid liquidó 99,4% longs.

Top 10 Liquidation Events (bloque de C1): "No matching data" — vacío, como está previsto. El histórico se lee en C3.

### Total Liquidations · Liquidation Value (tabla por activo y ventana)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $61315.8 | +0.58% | $99.95K | $118.86K | $26.74M | $3.18M | $85.61M | $187.03M | $97.90M | $224.86M |
| 2 | ETH | $1721.68 | -0.08% | $565.77K | $41.53K | $10.78M | $2.67M | $50.10M | $86.40M | $57.47M | $109.35M |
| 3 | SOL | $72.49 | +2.97% | $102.35K | $11.24K | $2.78M | $216.53K | $7.97M | $17.94M | $8.70M | $21.89M |
| 4 | HYPE | $64.532 | +2.83% | $31.92K | $13.98K | $614.79K | $14.37K | $1.07M | $5.40M | $1.27M | $5.60M |
| 5 | XRP | $0.9412 | +1.54% | $176.64K | $11.74K | $1.28M | $37.32K | $4.91M | $6.48M | $5.51M | $7.13M |
| 6 | XAU | $3640.23 | +2.29% | $60.06K | $1.58K | $558.47K | $2.64K | $1.12M | $3.41M | $1.82M | $5.92M |
| 7 | ZEC | $789.95 | -0.36% | $463.66K | $25.41K | $1.82M | $96.36K | $4.90M | $9.15M | $5.57M | $10.46M |
| 8 | NVDA | $165.02 | +23.11% | $101.30K | $10.01K | $418.06K | $245.32K | $7.08M | $10.73M | $7.35M | $11.39M |
| 9 | SOXL | $43.03 | +27.39% | $47.01K | $68.27K | $234.87K | $239.71K | $5.67M | $7.85M | $6.82M | $9.39M |
| 10 | BNB | $558.97 | +0.16% | $102.41 | $0 | $176.12K | $0 | $549.76K | $1.13M | $729.33K | $1.21M |
| 11 | SPCX | $133.82 | +1.95% | $75.54K | $0 | $477.77K | $18.66K | $861.18K | $628.18K | $1.01M | $641.45K |
| 12 | DOGE | $0.05671 | +2.57% | $20.67K | $0 | $375.24K | $21.44K | $912.85K | $1.64M | $1.14M | $1.75M |
| 13 | NEAR | $2.991 | -0.20% | $54.42K | $0 | $262.20K | $1.61K | $851.64K | $1.74M | $1.05M | $1.90M |
| 14 | ANT | $87.59 | -2.81% | $798.23 | $13.36K | $132.44K | $26.13K | $1.28M | $483.85K | $1.34M | $743.70K |
| 15 | XAUT | $3622.6 | +2.21% | $326.34 | $0 | $3.46K | $101.70 | $43.83K | $106.10K | $44.37K | $178.33K |
| 16 | SKHYNIX | $882.54 | +11.59% | $295.41 | $547.48 | $11.20K | $556.29 | $202.87K | $572.27K | $524.53K | $794.55K |
| 17 | MU | $708.59 | +14.17% | $42.60 | $49.89 | $6.51K | $80.05K | $503.06K | $943.09K | $529.08K | $1.26M |
| 18 | GOOGL | $283.42 | +2.80% | $16.82K | $0 | $19.13K | $22.85 | $64.37K | $116.24K | $79.27K | $116.67K |
| 19 | XAG | $43.14 | +3.68% | $2.96K | $0 | $101.81K | $16.58K | $372.47K | $2.77M | $552.14K | $3.32M |
| 20 | CL | $80.44 | -4.24% | $63.52K | $0 | $174.59K | $5.48K | $618.78K | $25.32K | $674.89K | $64.08K |

Derivados: acciones y semis tokenizados 24 h = 18,74 + 16,21 + 13,79 + 14,53 + 11,28 + 10,50 + 1,789 + 1,319 = $88,158 M (suma parcial, ver anomalías). Metales 24 h = XAU 7,74 + XAG 3,872 = $11,612 M.

Live Liquidations (30 m): $1,06 M · 116 órdenes. Ventana del sitio 18:12 – 18:42 (UTC-3) = 21:12 – 21:42 UTC. El panel advierte "may be below the market total".

## C2 · Liquidation Heatmap por precio

URL: https://www.coinglass.com/LiquidationHeatMap/BTC

Captura: 2026-11-23T21:43:02 UTC

Cabecera: Binance BTCUSDT Liquidation Heatmap · Model 1 · Pair BTCUSDT · Binance · Range 24 hour · Updated 18:42 (hora del sitio, UTC-3) = 21:42 UTC

Intensity: ≥ 0% · 0 — ≤ 100% · 58,9 M

Niveles clave (4 arriba y 4 abajo, más los que el panel lista):

| Lado | Precio | Tamaño | Distancia |
|---|---|---|---|
| Above · short liq | 64,858 | 17.9M | +5.76% |
| Above · short liq | 64,447 | 28.5M | +5.09% |
| Above · short liq | 64,213 | 22.5M | +4.71% |
| Above · short liq | 63,978 | 58.9M | +4.33% |
| Above · short liq | 63,333 | 45.0M | +3.28% |
| Above · short liq | 62,513 | 30.9M | +1.94% |
| Above · short liq | 62,161 | 32.2M | +1.36% |
| Above · short liq (primero) | 61,926 | 45.7M | +0.98% |
| Below · long liq (primero) | 60,695 | 40.3M | -1.03% |
| Below · long liq | 60,460 | 12.9M | -1.41% |
| Below · long liq | 60,109 | 25.4M | -1.98% |
| Below · long liq | 59,464 | 7.7M | -3.03% |
| Below · long liq | 59,112 | 8.0M | -3.61% |
| Below · long liq | 58,819 | 7.5M | -4.09% |

Market overview:

Open liquidation levels (total): $749,3 M

Longs (below price): $273,3 M · 36%

Shorts (above price): $476,0 M · 64%

Liquidated in 24h: $97,5 M — de los cuales longs / shorts: $34,1 M / $63,3 M (dato que requiere sesión iniciada; se leyó correctamente)

Largest single level: $60,7 M (su precio no lo expone el panel; ver anomalías)

Price step / column period: 58,63 / 5m

Verificaciones: longs + shorts = 273,3 + 476,0 = $749,3 M = total de niveles abiertos ✓. Liquidado 24 h: 34,1 + 63,3 = $97,4 M vs $97,5 M declarado (0,1% ✓).

Derivado: liqmap_ratio_cercania = distancia del primer nivel en contra del largo (abajo) / distancia del primer nivel a favor (arriba) = 1,03 / 0,98 = **1,051**. Mayor a 1: el premio está más cerca que el riesgo, aunque por muy poco.

Nota de escala: el "Liquidated in 24h" de BTCUSDT Binance ($97,5 M) es una fracción del total de BTC de C1 ($322,76 M), que agrega todos los venues y pares. No son el mismo universo.

## C3 · Top Liquidation Events

URL: https://www.coinglass.com/pro/futures/liquidation-events

Captura: 2026-11-23T21:43:26 UTC

Tabla histórica de los mayores eventos; casi no cambia entre días, por eso se transcriben solo las 3 primeras filas y la fila 50.

| # | Fecha | Liquidaciones | Long | Short | Liq.Traders | BTC Amplitud (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 50 | 2021-02-09 | $1.12B | $908.31M | $208.38M | 186.62K | 8.18 | - |

Piso del registro: $1,12 B. El total de 24 h de hoy ($769,85 M) no lo supera, así que no entra en el top-50 (liq_24h_entra_top50: false) y no hace falta transcribir más filas.

## C4 · Liquidation Levels

URL: https://www.coinglass.com/liquidation-levels/BTC

Captura: 2026-11-23T21:43:45 UTC

Vista por defecto: Binance · BTCUSDT · 3D · 1m · Last price 61.274,0 (+0,49% 24 h)

Zonas imán más cercanas:

Nearest short magnet zone: 62.431,2 – 62.797,5 · +2,20% · Strength 152

Nearest long magnet zone: 59.821,3 – 60.370,7 · −1,91% · Strength 659

CLLD · Cumulative Liquidation Levels Delta: −71 · ▼ Bearish turn 11-23 10:55 (hora del sitio, UTC-3) = 2026-11-23T13:55 UTC · "More short levels · 1h change −15".

Giros recientes: ▼ Bearish turn 11-23 10:55 · ▲ Bullish turn 11-22 02:45 · ▼ Bearish turn 11-21 11:02 (horas del sitio, UTC-3). Totales de la vista: ▲ 1 bullish, ▼ 2 bearish.

Transcripción obligatoria de la advertencia del sitio: "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." El giro del CLLD no es señal.

Niveles clave dentro de ±2% (ordenados por fuerza):

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 62,499.9 | +2.00% | High leverage | 23.2 |
| Short | 62,225.2 | +1.55% | Mid leverage | 14.5 |
| Short | 62,087.8 | +1.33% | High leverage | 15.3 |
| Short | 62,042.0 | +1.25% | High leverage | 40.3 |
| Short | 61,584.1 | +0.51% | High leverage | 21.2 |
| — Last price 61,274.0 — |  |  |  |  |
| Long | 60,485.2 | -1.29% | High leverage | 65.2 |
| Long | 60,210.5 | -1.74% | Mid leverage | 93.8 |
| Long | 60,164.7 | -1.81% | High leverage | 100.0 |
| Long | 60,073.1 | -1.96% | Mid leverage | 64.7 |
| Long | 60,027.3 | -2.03% | Mid leverage | 63.0 |

Strength by distance (alcance: solo hasta ±10% desde el último precio) — Shorts 1.247 · Longs 2.643:

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 37 | 60 |
| 1–2% | 164 | 676 |
| 2–3% | 162 | 457 |
| 3–5% | 391 | 607 |
| 5–10% | 493 | 844 |

By leverage tier (cuenta todos los niveles abiertos) — Shorts 1.247 · Longs 2.887 · Total 4.134:

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 492 | 984 |
| Mid leverage | 666 | 1,623 |
| Low leverage | 89 | 280 |

Que los totales de "Strength by distance" (longs 2.643) y "By leverage tier" (longs 2.887) no coincidan es esperable y no es anomalía: el primero cubre solo hasta ±10%, el segundo cuenta todos los niveles. La diferencia (244 de fuerza long) es lo que vive más allá del ±10%. En shorts coinciden exactamente (1.247), así que del lado corto no hay nada abierto más allá del ±10%.

Magnet zones (top 3 por lado, dentro de ±10%, bandas de niveles contiguos fusionados):

| Lado | # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|---|
| Shorts get liquidated | 1 | 65,041.2 – 65,178.5 | +6.28% | 185 | 0.22% |
| Shorts get liquidated | 2 | 63,118.0 – 63,530.1 | +3.35% | 153 | 0.67% |
| Shorts get liquidated | 3 | 62,431.2 – 62,797.5 | +2.20% | 152 | 0.60% |
| Longs get liquidated | 1 | 59,821.3 – 60,370.7 | -1.91% | 659 | 0.90% |
| Longs get liquidated | 2 | 58,035.5 – 58,813.9 | -4.63% | 490 | 1.27% |
| Longs get liquidated | 3 | 59,317.6 – 59,821.3 | -2.78% | 339 | 0.82% |

El sitio rotula estas zonas como "a risk map, not a forecast".

Near-field balance (fuerza abierta dentro de ±3% del precio):

Longs 76% · 1.182 · Shorts 24% · 363

Texto del sitio: "Heavier on longs: a down-move would be amplified by long liquidations · short share −18 pts vs 24h ago"

La cuota de shorts cayó 18 puntos en 24 h. Es la medida directa de la asimetría del mapa.
