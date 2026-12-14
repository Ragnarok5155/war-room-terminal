---
schema: 3
doc: liquidaciones
fecha: 2026-11-30
captura_utc_inicio: 2026-11-30T21:44:04Z
captura_utc_fin: 2026-11-30T21:45:31Z
btc_precio: 58882.6
viewport: 1600x1200
liq_1h_total: 14040000
liq_4h_total: 78870000
liq_4h_long: 45030000
liq_4h_short: 33840000
liq_12h_total: 200320000
liq_24h_total: 331490000
liq_24h_long: 178720000
liq_24h_short: 152770000
liq_24h_long_pct: 53.9
liq_1h_share_24h: 4.24
liq_btc_24h: 116580000
liq_eth_24h: 49950000
liq_acciones_tokenizadas_24h: 48564280
liq_metales_24h: null
liq_traders_24h: 119668
liq_orden_mayor_usd: 9920000
liq_orden_mayor_venue: Hyperliquid
liq_orden_mayor_lado: short
liq_orden_mayor_precio: 41.385
liq_exchange_mayor_cuota: 38.8
liq_top50_piso: 1120000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1"
liqmap_total_abierto: 1200000000
liqmap_longs_abajo: 435100000
liqmap_longs_pct: 36
liqmap_shorts_arriba: 769100000
liqmap_shorts_pct: 64
liqmap_nivel_mayor_usd: 51200000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: null
liqmap_liquidado_24h_longs: null
liqmap_liquidado_24h_shorts: null
liqmap_primer_arriba_dist_pct: 0.22
liqmap_primer_abajo_dist_pct: -1.25
liqmap_ratio_cercania: 5.68
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "59362.8-59831.6"
liqlevels_iman_short_dist_pct: 1.20
liqlevels_iman_short_fuerza: 585
liqlevels_iman_long_rango: "57353.8-57822.6"
liqlevels_iman_long_dist_pct: -2.20
liqlevels_iman_long_fuerza: 783
liqlevels_campo_cercano_longs_pct: 38
liqlevels_campo_cercano_short_cambio_24h_pts: 44
liqlevels_fuerza_shorts_total: 3263
liqlevels_fuerza_longs_total: 1479
liqlevels_fuerza_shorts_total_tier: 3263
liqlevels_fuerza_longs_total_tier: 1479
liqlevels_clld: -1094
liqlevels_clld_ultimo_giro: 2026-11-30T20:10Z
anomalias:
---


"Sesion de CoinGlass cerrada: C2 muestra 'Sign in' en lugar de 'Liquidated in 24h'. liqmap_liquidado_24h, _longs y _shorts van null. El nav de todas las paginas muestra 'Login'"

"C2 no expone el precio del nivel individual mayor ($51.2M): liqmap_nivel_mayor_precio va null"

"liq_metales_24h null: XAU 24h = 3.18M (long 2.28M + short 902.01K) se lee en la tabla por activo, pero XAG solo aparece como tile sin valor en el heatmap y no esta en las 20 filas visibles de la tabla. No se suma un campo incompleto"

"La tabla 'Exchange Liquidations' abre en la ventana 4h ($78.85M), no en 24h; liq_exchange_mayor_cuota (38.8, Binance) sale del panel de 24h, no de esa tabla (que en 4h lidera Hyperliquid con 38.6%)"

"El bloque 'Top 10 Liquidation Events' de C1 viene vacio (tabla sin filas), como en corridas anteriores"

# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);

# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_, libro_agregado_,

# muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi, viewport;

# oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance_1pct

# y se agregan las vistas libro_futagg_, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h,

# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter están en UTC

# (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass — Liquidaciones · 2026-11-30

Fecha (America/New_York al inicio): 2026-11-30

Hora local del navegador (UTC-3): 18:44 – 18:45

Ventana UTC: 2026-11-30T21:44:04Z / 2026-11-30T21:45:31Z

Método: extracción por JavaScript sobre el DOM, viewport 1600×1200. Sin OCR, sin API interna.

Anomalías: 5 (ver frontmatter). El reparto de "Liquidated in 24h" no es citable: la sesión de CoinGlass está cerrada.

## Síntesis de liquidaciones

La purga se está apagando. liq_1h_share_24h = 4,24 contra un reparto uniforme de 4,17: la última hora está apenas por encima del ritmo medio del día. La hora en curso ($14,04M) es chica frente a las 4h ($78,87M) y las 12h ($200,32M).

Pero la última hora cambió de lado: en 1h el 91,2% de lo liquidado fue de shorts ($12,81M vs $1,23M), mientras en 24h los longs pagaron el 53,9%. El rebote de BTC desde 57.831 hacia 58.880 en la barra 4H en formación está barriendo shorts.

En BTC el día fue claramente de longs: $83,96M contra $32,62M (72,0% long sobre $116,58M), pero la última hora fue 94,6% short ($3,50M vs $200,76K). Giro limpio de lado dentro del mismo día.

El mapa de niveles está cargado arriba: $769,1M de shorts por encima del precio (64%) contra $435,1M de longs abajo (36%), sobre $1,20B abiertos. Con liqmap_ratio_cercania = 5,68, el primer nivel a favor del largo está a +0,22% y el primero en contra a −1,25%.

C4 confirma y cuantifica la asimetría: fuerza total shorts 3.263 vs longs 1.479, y en el campo cercano ±3% el 62% de la fuerza es de shorts, con la cuota short +44 puntos vs 24 h atrás. El movimiento del día desplazó el peso del mapa de forma violenta.

Ojo con la escala: el total de 24h ($331,49M) está muy lejos del piso del registro histórico ($1,12B, fila 50 de C3). Esto no es un evento de liquidación masiva, es un día de desgaste.

Las acciones tokenizadas y los metales pesan más que las alts: $48,56M entre NVDA/SOXL/SNDK/SKHYNIX/MU/XYZ:*, con la orden individual mayor del día ($9,92M) en XYZ:SOXL-USD de Hyperliquid, no en cripto.

## C1 · Liquidaciones

https://www.coinglass.com/liquidations · captura 2026-11-30T21:44:04Z

### Totales por ventana

| Ventana | Total | Long | Short | Verificación long+short |
|---|---|---|---|---|
| 1h Rekt | $14,04M | $1,23M | $12,81M | $14,04M ✔ |
| 4h Rekt | $78,87M | $45,03M | $33,84M | $78,87M ✔ |
| 12h Rekt | $200,32M | $112,41M | $87,91M | $200,32M ✔ |
| 24h Rekt | $331,49M | $178,72M | $152,77M | $331,49M ✔ |

24h liquidation breakdown: Long 53,9% · Short 46,1% — verificación: 178,72/331,49 = 53,91% ✔ Largest exchange share: Binance 38,8% Largest observed order · 24h: $9,92M — Hyperliquid · XYZ:SOXL-USD · Short · $41,385

Frase del sitio: "According to CoinGlass, in the past 24 hours, 119.668 traders liquidated. Total liquidations were $331.49M. The largest observed liquidation order was on Hyperliquid - XYZ:SOXL-USD, valued at $9.92M." (119.668 en formato europeo = 119.668 traders).

### Heatmap por activo (24h)

| Activo | Liquidaciones 24h | Sesgo |
|---|---|---|
| BTC | $116,57M | Long 72,0% |
| ETH | $49,95M | Long 59,3% |
| Other | $28,33M | Long 62,7% |
| EVAA | $16,27M | Short 86,0% |
| XYZ:ANT | $13,36M | - |
| XYZ:SOXL | $12,77M | - |
| ZEC | $11,76M | - |
| FIGHT | $10,16M | - |
| SNDK | $7,66M | - |
| SOXL | $6,66M | - |
| SOL | $6,24M | - |
| WLFI | $3,57M | - |

Tiles sin valor renderizado (demasiado chicos): SKHYNIX, XAU, NVDA, ANT, EUL, XAG, HYPE, XRP, TRUMP, SNXX, ANTHROPIC, BTW, KORU, MU, VANA, XYZ:KORU, PIEVERSE, RIVER, SPCX, NEAR, UNITREE, XYZ:SILVER, SKHY, SWARMS, BNB, DOGE, AKE, XYZ:UNITREE, SOXS, RE, XMR, CASHCAT, ASTER, CL, ZHONGJI, XYZ:KIOXIA, ENA, ZHIPU.

Verificación BTC long%: (long 24h BTC $83,96M) / (total BTC 24h $116,58M) = 72,02% vs 72,0% declarado ✔

### Exchange Liquidations (la tabla abre en la ventana 4h)

| Exchange | Liquidaciones | Long | Short | Cuota | Long/Short |
|---|---|---|---|---|---|
| All | $78,85M | $45,01M | $33,84M | 100,0% | 57,1% Long |
| Hyperliquid | $30,45M | $9,28M | $21,16M | 38,6% | 69,5% Short |
| Binance | $19,61M | $12,91M | $6,70M | 24,9% | 65,8% Long |
| OKX | $14,11M | $11,38M | $2,73M | 17,9% | 80,6% Long |
| Bybit | $5,44M | $4,39M | $1,05M | 6,9% | 80,7% Long |
| Bitget | $3,59M | $2,55M | $1,04M | 4,6% | 71,1% Long |
| Gate | $2,98M | $2,37M | $613,67K | 3,8% | 79,4% Long |
| Aster | $1,76M | $1,66M | $91,10K | 2,2% | 94,8% Long |
| HTX | $899,25K | $449,63K | $449,63K | 1,1% | 50,0% Long |
| Bitfinex | $8,26K | $3,34K | $4,93K | 0,0% | 59,6% Short |
| Lighter | $6,40K | $4,36K | $2,04K | 0,0% | 68,2% Long |

Verificación: suma de cuotas = 100,0% ✔

### Tabla por activo y ventana (Total Liquidations · Liquidation Value)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $58832,6 | -0,84% | $200,76K | $3,50M | $35,47M | $4,27M | $59,03M | $13,92M | $83,96M | $32,62M |
| 2 | ETH | $1641,01 | +0,15% | $35,84K | $593,41K | $4,81M | $1,13M | $18,02M | $9,49M | $29,60M | $20,35M |
| 3 | SOL | $71,11 | +0,75% | $105,83 | $72,30K | $691,85K | $111,10K | $2,62M | $581,61K | $4,98M | $1,26M |
| 4 | HYPE | $65,183 | +1,95% | $1,63K | $10,76K | $69,89K | $16,46K | $850,89K | $135,91K | $1,06M | $836,71K |
| 5 | ZEC | $776,96 | +6,51% | $15,97K | $345,21K | $316,19K | $854,58K | $1,60M | $4,29M | $3,61M | $8,15M |
| 6 | XRP | $0,9315 | +0,06% | $776,82 | $20,01K | $121,10K | $20,82K | $719,62K | $131,07K | $1,43M | $436,54K |
| 7 | XAU | $3634,37 | -0,80% | $2,03K | $1,10K | $89,34K | $4,02K | $1,56M | $255,93K | $2,28M | $902,01K |
| 8 | SOXL | $39,34 | +3,25% | $212,02K | $179,60K | $341,23K | $454,94K | $1,52M | $2,30M | $2,94M | $3,72M |
| 9 | NVDA | $151,46 | +0,93% | $6,39K | $311,91K | $37,17K | $314,48K | $1,33M | $695,52K | $2,16M | $726,36K |
| 10 | SPCX | $136,85 | +2,79% | $61,78 | $65,54K | $2,32K | $86,45K | $376,80K | $321,21K | $634,48K | $361,48K |
| 11 | BNB | $550,47 | +0,04% | $0 | $3,57K | $116,66K | $3,57K | $219,87K | $12,07K | $348,09K | $390,10K |
| 12 | ANT | $105,27 | +13,69% | $54,65K | $1,04M | $64,32K | $1,26M | $160,68K | $2,17M | $180,52K | $2,33M |
| 13 | DOGE | $0,05806 | +2,25% | $0 | $48,28 | $87,12K | $1,11K | $263,22K | $274,98K | $398,20K | $305,83K |
| 14 | NEAR | $2,978 | +1,88% | $115,34 | $5,04K | $51,37K | $10,01K | $513,47K | $83,50K | $776,30K | $137,78K |
| 15 | GOOGL | $294,17 | +5,30% | $1,99K | $6,09K | $2,00K | $12,25K | $12,23K | $22,68K | $30,42K | $23,44K |
| 16 | SKHYNIX | $933,77 | +7,11% | $12,01K | $116,84K | $16,44K | $1,23M | $265,24K | $1,81M | $792,31K | $3,27M |
| 17 | MU | $689,95 | +4,24% | $33,71K | $6,48K | $33,71K | $75,25K | $180,20K | $409,89K | $383,22K | $782,39K |
| 18 | EVAA | $16,3827 | +126,19% | $91,56K | $8,93K | $122,05K | $519,11K | $651,34K | $6,30M | $2,28M | $13,98M |
| 19 | XAUT | $3617,99 | -0,83% | $245,84 | $61,49 | $971,24 | $101,45 | $104,99K | $21,25K | $161,79K | $47,26K |
| 20 | SNDK | $88,89 | +0,42% | $110,69K | $6,77K | $199,49K | $83,94K | $3,38M | $1,78M | $4,51M | $3,15M |

La tabla tiene 50 páginas; se transcriben las 20 filas visibles.

Cálculo de liq_acciones_tokenizadas_24h (suma long+short 24h de NVDA, SOXL, SNDK, SKHYNIX, MU más los XYZ:* con valor en el heatmap):

| Componente | 24h |
|---|---|
| NVDA | $2.886.360 |
| SOXL | $6.660.000 |
| SNDK | $7.660.000 |
| SKHYNIX | $4.062.310 |
| MU | $1.165.610 |
| XYZ:ANT | $13.360.000 |
| XYZ:SOXL | $12.770.000 |
| Total | $48.564.280 |

XYZ:ANT (Anthropic pre-IPO tokenizado) entra por la regla de incluir todo XYZ:* que aparezca, aunque no sea un semiconductor. Los demás XYZ:* del heatmap (KORU, SILVER, UNITREE, KIOXIA) no renderizaron valor.

## C2 · Liquidation Heatmap por precio

https://www.coinglass.com/LiquidationHeatMap/BTC · captura 2026-11-30T21:44:48Z

Cabecera: Binance BTCUSDT Liquidation Heatmap · Model 1 (de Model 1/2/3) · Pair · Range 24 hour · Layout Single chart · Updated 18:44 (sitio, UTC-3) = 2026-11-30T21:44Z

### Key liquidation levels

| Lado | Precio | Tamaño | Distancia |
|---|---|---|---|
| Above · short liquidations | 59.886 | 31,7M | +1,77% |
| Above · short liquidations | 59.480 | 37,6M | +1,08% |
| Above · short liquidations | 59.277 | 44,9M | +0,73% |
| Above · short liquidations | 58.973 | 43,2M | +0,22% |
| Below · long liquidations | 58.110 | 44,9M | −1,25% |
| Below · long liquidations | 57.704 | 31,8M | −1,94% |
| Below · long liquidations | 57.451 | 42,1M | −2,37% |
| Below · long liquidations | 57.197 | 12,8M | −2,80% |

### Market overview

Open liquidation levels (total): $1,20B

Longs (below price): $435,1M — 36%

Shorts (above price): $769,1M — 64%

Liquidated in 24h: "Sign in" · of which longs/shorts: — / — → requiere sesión iniciada; va null

Largest single level: $51,2M (el precio de ese nivel no está en el DOM)

Price step / column period: 50,74 / 5m

Verificación: longs $435,1M + shorts $769,1M = $1.204,2M vs total declarado $1,20B ✔ · 36% + 64% = 100% ✔

### Derivado

liqmap_ratio_cercania = distancia del primer nivel en contra del largo (abajo, 1,25%) / distancia del primer nivel a favor (arriba, 0,22%) = 5,68. Mayor a 1: el premio está mucho más cerca que el riesgo para un largo, con el precio casi pegado al primer cúmulo de shorts (+0,22%).

## C3 · Top Liquidation Events

https://www.coinglass.com/pro/futures/liquidation-events · captura 2026-11-30T21:45:13Z

| # | Fecha | Liquidaciones | Long | Short | Liq. Traders | Amplitud BTC (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19,16B | $16,70B | $2,46B | 1,63M | 17,26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9,94B | $9,03B | $911,75M | 1,03M | 15,33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9,01B | $7,87B | $1,15B | 838,42K | 25,64 | Tesla stance reversal + regulatory tightening |
| 50 | 2021-02-09 | $1,12B | $908,31M | $208,38M | 186,62K | 8,18 | - |

Piso del registro: $1,12B. El total de 24h de hoy ($331,49M) está un 70% por debajo: no entra en el top 50 (liq_24h_entra_top50: false). El bloque "Top 10 Liquidation Events" de C1 viene vacío.

## C4 · Liquidation Levels

https://www.coinglass.com/liquidation-levels/BTC · captura 2026-11-30T21:45:31Z

Cabecera: Binance BTCUSDT · Last price 58.882,6 (−0,78% 24h) · vista por defecto 3D · 1m

### Zonas imán más cercanas

Nearest short magnet zone: 59.362,8 – 59.831,6 · +1,20% · Strength 585

Nearest long magnet zone: 57.353,8 – 57.822,6 · −2,20% · Strength 783

### CLLD · Cumulative Liquidation Levels Delta

CLLD = −1.094 · ▲ Bullish turn 11-30 17:10 (sitio, UTC-3) = 2026-11-30T20:10Z

"More short levels · 1h change +211"

Giros recientes: ▲ Bullish 11-30 17:10 · ▼ Bearish 11-30 11:35 · ▲ Bullish 11-30 06:30 · ▼ Bearish 11-29 15:28 (horas del sitio, UTC-3; en UTC: 20:10, 14:35, 09:30 del 30-nov y 18:28 del 29-nov) — 3 giros alcistas y 3 bajistas en la ventana.

Frase del sitio, transcrita: "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." El giro del CLLD no es señal.

### Niveles clave dentro de ±2% (ordenados por fuerza)

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 60.015,8 | +1,92% | Mid leverage | 75,5 |
| Short | 59.982,3 | +1,87% | Mid leverage | 51,4 |
| Short | 59.948,8 | +1,81% | Mid leverage | 76,5 |
| Short | 59.513,5 | +1,07% | High leverage | 100,0 |
| Short | 59.480,0 | +1,01% | High leverage | 58,8 |
| Last price 58.882,6 |  |  |  |  |
| Long | 58.040,2 | −1,43% | High leverage | 30,8 |
| Long | 57.805,8 | −1,83% | Mid leverage | 59,7 |
| Long | 57.772,3 | −1,89% | Mid leverage | 27,7 |
| Long | 57.738,9 | −1,94% | Mid leverage | 31,2 |
| Long | 57.705,4 | −2,00% | Mid leverage | 70,0 |

### Strength by distance (alcance: hasta ±10%)

Totales: Shorts 3.263 · Longs 1.479

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 416 | 0 |
| 1–2% | 718 | 313 |
| 2–3% | 606 | 736 |
| 3–5% | 1.162 | 414 |
| 5–10% | 361 | 16 |

Verificación: 416+718+606+1.162+361 = 3.263 ✔ · 0+313+736+414+16 = 1.479 ✔

### By leverage tier (cuenta todos los niveles)

Totales: Shorts 3.263 · Longs 1.479 · Total 4.742

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 1.018 | 256 |
| Mid leverage | 1.730 | 801 |
| Low leverage | 515 | 422 |

Verificación: 1.018+1.730+515 = 3.263 ✔ · 256+801+422 = 1.479 ✔ · total 4.742 ✔

Hoy los totales de "Strength by distance" y "By leverage tier" coinciden (3.263 / 1.479 en ambos), es decir que no hay fuerza abierta más allá de ±10%. Que no coincidan sería igualmente esperable por sus alcances distintos y no es anomalía.

### Magnet zones (top 3 por lado dentro de ±10%)

Shorts get liquidated:

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 60.903,1 – 61.371,9 | +3,82% | 613 | 0,80% |
| 2 | 59.362,8 – 59.831,6 | +1,20% | 585 | 0,80% |
| 3 | 59.898,6 – 60.266,9 | +2,02% | 567 | 0,63% |

Longs get liquidated:

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 57.353,8 – 57.822,6 | −2,20% | 783 | 0,80% |
| 2 | 56.885,0 – 57.085,9 | −3,21% | 189 | 0,34% |
| 3 | 57.085,9 – 57.353,8 | −2,80% | 142 | 0,45% |

### Near-field balance (±3% del precio)

Longs 38% · 1.039 · Shorts 62% · 1.710

Texto del sitio: "Heavier on shorts: an up-move would be amplified by short liquidations · short share +44 pts vs 24h ago"

Verificación: 1.039 / (1.039+1.710) = 37,8% ≈ 38% ✔
