---
schema: 3
doc: liquidaciones
fecha: 2026-11-25
captura_utc_inicio: 2026-11-25T21:44:32
captura_utc_fin: 2026-11-25T21:45:54
btc_precio: 60304
viewport: 1600x1200
liq_1h_total: 10700000
liq_4h_total: 73710000
liq_4h_long: 8040000
liq_4h_short: 65670000
liq_12h_total: 496730000
liq_24h_total: 638320000
liq_24h_long: 406220000
liq_24h_short: 232100000
liq_24h_long_pct: 63.6
liq_1h_share_24h: 1.68
liq_btc_24h: 230840000
liq_eth_24h: 106840000
liq_acciones_tokenizadas_24h: 58641180
liq_metales_24h: 44930000
liq_traders_24h: 142496
liq_orden_mayor_usd: 11710000
liq_orden_mayor_venue: Binance
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 57693.01
liq_exchange_mayor_cuota: 40.9
liq_top50_piso: 1120000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1"
liqmap_total_abierto: 455600000
liqmap_longs_abajo: 294100000
liqmap_longs_pct: 65
liqmap_shorts_arriba: 161500000
liqmap_shorts_pct: 35
liqmap_nivel_mayor_usd: 46500000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: 73100000
liqmap_liquidado_24h_longs: 47300000
liqmap_liquidado_24h_shorts: 25800000
liqmap_primer_arriba_dist_pct: 0.49
liqmap_primer_abajo_dist_pct: -2.19
liqmap_ratio_cercania: 4.47
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "60678.7-61227.1"
liqlevels_iman_short_dist_pct: 1.15
liqlevels_iman_short_fuerza: 614
liqlevels_iman_long_rango: "56924.3-57430.5"
liqlevels_iman_long_dist_pct: -5.13
liqlevels_iman_long_fuerza: 232
liqlevels_campo_cercano_longs_pct: 9
liqlevels_campo_cercano_short_cambio_24h_pts: 37
liqlevels_fuerza_shorts_total: 2322
liqlevels_fuerza_longs_total: 599
liqlevels_fuerza_shorts_total_tier: 2344
liqlevels_fuerza_longs_total_tier: 599
liqlevels_clld: -602
liqlevels_clld_ultimo_giro: 2026-11-25T14:33
anomalias:
---


"C2: el panel 'Key liquidation levels' no expone el PRECIO del mayor nivel individual, solo su tamaño ($46.5M). liqmap_nivel_mayor_precio = null."

"C1: la tabla 'Exchange Liquidations' abre en la ventana 4h, no 24h. liq_exchange_mayor_cuota (40.9, Binance) se toma del panel '24h liquidation breakdown / Largest exchange share', que sí es de 24 h; la tabla por exchange transcrita abajo es de 4 h y está rotulada como tal."

"C1: el bloque 'Top 10 Liquidation Events' de esta página vino vacío (sin filas), como es habitual. El registro histórico se toma de C3."

# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D medía ~150 días);

# cvd_15m_* ahora tiene ventana explícita; se agregan cvd_1h_, cvd_4h_, footprint_4h_*,

# libro_agregado_, muros_por_venue, liqmap, liqlevels_, liq_1h_share_24h,

# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra

# oc_addresses_in_loss; libro_1pct pasa a llamarse libro_binance_1pct y se agregan las

# vistas libro_futagg_, libro_spotagg_, libro_coinbase_; entran liqmap_liquidado_24h,

# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter

# están en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.

# CoinGlass · Bloque C — Liquidaciones · 2026-11-25

Hora local del navegador (UTC-3): 18:44 – 18:45

Ventana UTC de captura: 2026-11-25T21:44:32 / 2026-11-25T21:45:54

Método: extracción por JavaScript sobre el DOM, viewport 1600×1200. Sesión de CoinGlass iniciada (C2 "Liquidated in 24h" disponible).

Anomalías: 3 (ver frontmatter).

## Síntesis de liquidaciones

La purga ya pasó y se está apagando. 24h $638,32M (63,6% long), 12h $496,73M, 4h $73,71M, 1h $10,70M. liq_1h_share_24h = 1,68 contra un reparto uniforme de 4,17: la última hora liquidó menos de la mitad del ritmo medio de la ventana.

El lado del daño se invirtió dentro del día. En 24 h mandaron los longs (63,6%); en las últimas 4 h el 89,1% de lo liquidado fue short ($65,67M de $73,71M) y en la última hora el 96% ($10,30M de $10,70M). El rebote a $60,3K está pagándose con shorts.

El mapa abierto sigue cargado contra los longs: $294,1M por debajo (65%) vs $161,5M por encima (35%), total $455,6M. Pero la asimetría de CERCANÍA va al revés: primer nivel arriba a +0,49%, primer nivel abajo a −2,19% → liqmap_ratio_cercania = 4,47. Lo cercano es combustible de short; el riesgo profundo es de long.

C4 confirma y cuantifica esa asimetría cercana: dentro de ±3%, shorts 91% (1.292 de fuerza) vs longs 9% (122), y la cuota short subió +37 puntos en 24 h. La zona imán de shorts más cercana está a +1,15% (60.678,7–61.227,1, fuerza 614); la de longs, a −5,13% (56.924,3–57.430,5, fuerza 232).

Por banda de distancia, la fuerza short domina en todas: 0–1% 339 vs 6 · 1–2% 604 vs 44 · 2–3% 351 vs 72 · 3–5% 437 vs 218 · 5–10% 592 vs 259.

$73,1M ya liquidados en 24 h en BTCUSDT Binance (longs $47,3M / shorts $25,8M) sobre un mapa abierto de $455,6M: queda mucho más por arriba y por abajo de lo que se consumió.

Dimensión: $638,32M es un día ordinario. El piso del top 50 histórico es $1,12B (2021-02-09) y el récord $19,16B (2025-10-10). Hoy no entra al registro.

CLLD −602 con giro alcista el 2026-11-25T14:33Z, 3 giros alcistas y 2 bajistas en la vista 3D. La propia página advierte que sus giros "acertaron más o menos la mitad de las veces": el giro del CLLD no es señal, es un registro de quién está agregando apalancamiento.

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations — captura 2026-11-25T21:44:32Z

### Totales por ventana

| Ventana | Total | Long | Short | Verificación |
|---|---|---|---|---|
| 1h Rekt | $10.70M | $391.88K | $10.30M | 0.39188 + 10.30 = 10.69 ✔ |
| 4h Rekt | $73.71M | $8.04M | $65.67M | 8.04 + 65.67 = 73.71 ✔ |
| 12h Rekt | $496.73M | $287.40M | $209.33M | 287.40 + 209.33 = 496.73 ✔ |
| 24h Rekt | $638.32M | $406.22M | $232.10M | 406.22 + 232.10 = 638.32 ✔ |

24h liquidation breakdown: Long 63,6% · Short 36,4% (verificación: 406,22/638,32 = 63,64% ✔) Largest exchange share (24h): Binance 40,9% Frase del sitio: "in the past 24 hours, 142.496 traders liquidated. Total liquidations were $638.32M. The largest observed liquidation order was on Binance - BTCUSDT, valued at $11.71M." Largest observed order · 24h: $11,71M · Binance · BTCUSDT · Long · $57.693,01

### Heatmap por activo (24h)

BTC $230,84M (Long 59,2%) · ETH $106,84M (Long 55,0%) · Other $54,55M (Long 76,5%) · XAU $33,02M · SOXL $27,85M · SOL $22,46M · ZEC $15,79M · SNDK $12,81M · XAG $11,91M · NVDA $9,64M

Verificación BTC long%: 136,72 / 230,84 = 59,23% vs 59,2% del heatmap ✔

### Exchange Liquidations — ventana 4h (la pestaña abre en 4h)

| Exchange | Liquidations | Long | Short | Market share | Long/Short |
|---|---|---|---|---|---|
| All | $73.71M | $8.04M | $65.67M | 100.0% | 89.1% Short |
| Binance | $30.05M | $3.62M | $26.42M | 40.8% | 87.9% Short |
| Hyperliquid | $13.37M | $65.35K | $13.30M | 18.1% | 99.5% Short |
| OKX | $11.43M | $1.85M | $9.59M | 15.5% | 83.8% Short |
| Gate | $7.62M | $451.48K | $7.17M | 10.3% | 94.1% Short |
| Bybit | $6.09M | $816.49K | $5.27M | 8.3% | 86.6% Short |
| Bitget | $2.56M | $323.73K | $2.23M | 3.5% | 87.3% Short |
| HTX | $1.78M | $885.89K | $893.41K | 2.4% | 50.2% Short |
| Aster | $672.99K | $7.51K | $665.49K | 0.9% | 98.9% Short |
| Lighter | $149.73K | $22.10K | $127.63K | 0.2% | 85.2% Short |
| Bitfinex | $0 | — | — | 0.0% | — |

### Tabla por activo y ventana (top 20, incluye acciones y metales tokenizados)

| # | Asset | Price | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $60304 | +0.81% | $41.23K | $5.93M | $1.67M | $20.61M | $101.04M | $86.54M | $136.72M | $94.12M |
| 2 | ETH | $1690.2 | +0.68% | $726.80 | $349.32K | $1.95M | $8.74M | $36.49M | $44.46M | $58.74M | $48.10M |
| 3 | SOL | $70.83 | +2.24% | $2.56K | $43.38K | $95.55K | $4.06M | $7.43M | $7.44M | $14.22M | $8.24M |
| 4 | HYPE | $61.879 | +3.69% | $12.21 | $133.06K | $20.56K | $278.13K | $3.90M | $886.66K | $5.22M | $922.95K |
| 5 | XRP | $0.943 | +2.48% | $196.71 | $96.18K | $57.28K | $999.80K | $3.48M | $1.91M | $4.38M | $2.10M |
| 6 | ZEC | $766.1 | +5.16% | $8.63K | $363.46K | $141.65K | $3.38M | $5.51M | $7.93M | $7.08M | $8.70M |
| 7 | XAU | $3582.21 | +0.64% | $7.46K | $111.95K | $22.02K | $4.27M | $22.09M | $6.44M | $26.27M | $6.75M |
| 8 | SOXL | $32 | -1.42% | $11.82K | $480.52K | $820.32K | $3.09M | $10.62M | $8.39M | $17.66M | $10.18M |
| 9 | NVDA | $149.65 | -2.77% | $5.19K | $851.64K | $19.06K | $2.82M | $3.12M | $3.83M | $5.75M | $3.89M |
| 10 | SPCX | $127.99 | +1.11% | $0 | $3.28K | $33.22K | $298.97K | $3.44M | $594.76K | $4.13M | $720.81K |
| 11 | BNB | $554.45 | +0.89% | $0 | $20.00K | $265.03 | $283.41K | $971.10K | $505.88K | $1.41M | $512.07K |
| 12 | NEAR | $3.047 | +6.76% | $677.11 | $96.91K | $5.79K | $619.80K | $1.17M | $953.87K | $1.39M | $904.56K |
| 13 | DOGE | $0.05601 | +1.41% | $0 | $20.12K | $3.12K | $1.17M | $2.10M | $1.92M | $2.78M | $1.93M |
| 14 | SKHYNIX | $791.4 | -2.44% | $0 | $55.86K | $19.96K | $430.43K | $1.50M | $700.88K | $2.71M | $798.60K |
| 15 | MU | $601.94 | -4.17% | $311.81 | $28.17K | $188.26K | $286.67K | $2.71M | $595.38K | $4.22M | $622.58K |
| 16 | XAUT | $3571.96 | +0.75% | $0 | $6.84K | $581.48 | $53.03K | $842.14K | $115.16K | $972.34K | $116.93K |
| 17 | ANT | $82.99 | +1.59% | $0 | $7.62K | $92.02K | $322.36K | $869.22K | $1.15M | $1.09M | $1.21M |
| 18 | XAG | $41.26 | +0.73% | $0 | $24.90K | $29.69K | $942.59K | $5.25M | $5.11M | $6.73M | $5.18M |
| 19 | GOOGL | $273.76 | -2.11% | $547.10 | $0 | $1.39K | $5.33K | $718.75K | $10.18K | $776.98K | $10.25K |
| 20 | SNDK | $73.93 | -4.57% | $9.82K | $163.44K | $344.67K | $799.06K | $6.70M | $2.53M | $10.03M | $2.78M |

Derivados calculados:

liq_acciones_tokenizadas_24h = NVDA (5,75+3,89) + SOXL (17,66+10,18) + SNDK (10,03+2,78) + SKHYNIX (2,71+0,7986) + MU (4,22+0,62258) = $58.641.180. No aparecen tickers XYZ:* en las 20 primeras filas.

liq_metales_24h = XAU (26,27+6,75) + XAG (6,73+5,18) = $44.930.000

liq_1h_share_24h = 10,70 / 638,32 × 100 = 1,68 (reparto uniforme = 4,17 → la purga se está apagando)

## C2 · Liquidation Heatmap por precio

URL: https://www.coinglass.com/LiquidationHeatMap/BTC — captura 2026-11-25T21:45:01Z

Cabecera: Binance BTCUSDT Liquidation Heatmap · Model 1 · Pair BTCUSDT · Binance · Range 24 hour · Updated 18:44 (hora del sitio, UTC-3) = 2026-11-25T21:44Z

### Key liquidation levels

| Lado | Precio | Tamaño | Distancia |
|---|---|---|---|
| Above · short liq. | 61,593 | 11.6M | +2.14% |
| Above · short liq. | 60,967 | 10.1M | +1.10% |
| Above · short liq. | 60,810 | 8.2M | +0.84% |
| Above · short liq. | 60,601 | 14.4M | +0.49% ← primero a favor del largo |
| Below · long liq. | 58,984 | 15.1M | -2.19% ← primero en contra del largo |
| Below · long liq. | 58,619 | 34.1M | -2.80% |
| Below · long liq. | 58,045 | 17.0M | -3.75% |
| Below · long liq. | 57,210 | 26.0M | -5.13% |

### Market overview

Open liquidation levels (total): $455,6M

Longs (below price): $294,1M · 65%

Shorts (above price): $161,5M · 35%

Liquidated in 24h: $73,1M — longs $47,3M / shorts $25,8M (requiere sesión iniciada; disponible)

Largest single level: $46,5M (el panel no expone su precio → null)

Price step / column period: 52,18 / 5m

Verificaciones: 294,1 + 161,5 = 455,6 ✔ · 294,1/455,6 = 64,6% → 65% ✔ · 47,3 + 25,8 = 73,1 ✔ Derivado: liqmap_ratio_cercania = 2,19 / 0,49 = 4,47 (el premio está 4,5× más cerca que el riesgo para un largo)

## C3 · Top Liquidation Events

URL: https://www.coinglass.com/pro/futures/liquidation-events — captura 2026-11-25T21:45:29Z

| Rank | Fecha | Liquidations | Long | Short | Liq.Traders | BTC Amplitude (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| … |  |  |  |  |  |  |  |
| 50 | 2021-02-09 | $1.12B | $908.31M | $208.38M | 186.62K | 8.18 | — |

Piso del registro (fila 50): $1,12B. Total de 24 h de hoy: $638,32M → no entra al top 50 (liq_24h_entra_top50: false).

(La tabla lista 52 filas de datos; las filas 51 y 52 son 2021-04-12 $1.12B y 2024-12-04 $1.10B.)

## C4 · Liquidation Levels

URL: https://www.coinglass.com/liquidation-levels/BTC — captura 2026-11-25T21:45:54Z Vista por defecto: Binance BTCUSDT · 3D · 1m · Last price 60.256,2 (+0,72% 24h)

### Zonas imán más cercanas

Nearest short magnet zone: 60.678,7 – 61.227,1 · +1,15% · Strength 614

Nearest long magnet zone: 56.924,3 – 57.430,5 · −5,13% · Strength 232

### CLLD · Cumulative Liquidation Levels Delta

CLLD −602 · ▲ Bullish turn 11-25 11:33 (hora del sitio) = 2026-11-25T14:33Z · "More short levels · 1h change +16"

Giros recientes: ▲ 11-25 11:33 → 2026-11-25T14:33Z · ▼ 11-25 02:53 → 2026-11-25T05:53Z · ▲ 11-24 10:09 → 2026-11-24T13:09Z · ▼ 11-23 10:55 → 2026-11-23T13:55Z

Conteo en la vista: ▲ 3 giros alcistas · ▼ 2 bajistas

Frase del sitio (se transcribe íntegra): "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals."

### Niveles clave ±2% (ordenados por fuerza)

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 61,374.7 | +1.86% | Mid leverage | 100.0 |
| Short | 61,163.8 | +1.51% | Mid leverage | 52.6 |
| Short | 61,079.4 | +1.37% | Low leverage | 61.7 |
| Short | 61,037.2 | +1.30% | High leverage | 80.7 |
| Short | 60,784.1 | +0.88% | High leverage | 86.1 |
| Last price 60,256.2 |  |  |  |  |
| Long | 59,560.8 | -1.15% | High leverage | 9.1 |
| Long | 59,349.9 | -1.50% | High leverage | 5.4 |
| Long | 59,265.5 | -1.64% | High leverage | 8.4 |
| Long | 59,181.1 | -1.78% | Mid leverage | 3.8 |
| Long | 59,054.6 | -1.99% | High leverage | 5.3 |

### Strength by distance (alcance: solo hasta ±10%)

Shorts 2.322 · Longs 599

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 339 | 6 |
| 1–2% | 604 | 44 |
| 2–3% | 351 | 72 |
| 3–5% | 437 | 218 |
| 5–10% | 592 | 259 |

### By leverage tier (cuenta todos los niveles)

Shorts 2.344 · Longs 599 · Total 2.943

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 823 | 239 |
| Mid leverage | 1,262 | 303 |
| Low leverage | 259 | 57 |

Que los totales de "Strength by distance" (2.322 shorts) y "By leverage tier" (2.344 shorts) no coincidan es esperable: tienen alcances distintos (±10% vs todos los niveles). No es anomalía.

### Magnet zones (top 3 por lado, ±10%)

Shorts get liquidated:

60.678,7 – 61.227,1 · +1,15% · fuerza 614 · width 0,91%

61.522,4 – 62.112,9 · +2,57% · fuerza 345 · width 0,98%

62.281,7 – 62.745,7 · +3,80% · fuerza 265 · width 0,77%

Longs get liquidated:

56.924,3 – 57.430,5 · −5,13% · fuerza 232 · width 0,84%

— "No significant zone on this side"

— "No significant zone on this side"

### Near-field balance (±3% del precio)

Longs 9% · 122 · Shorts 91% · 1.292

Texto del sitio: "Heavier on shorts: an up-move would be amplified by short liquidations · short share +37 pts vs 24h ago"
