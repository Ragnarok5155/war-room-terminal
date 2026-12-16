---
schema: 3
doc: liquidaciones
fecha: 2026-12-16
captura_utc_inicio: 2026-12-16T21:42:50Z
captura_utc_fin: 2026-12-16T21:44:12Z
btc_precio: 43996.2
viewport: 1600x1200
liq_1h_total: 7310000
liq_4h_total: 72550000
liq_4h_long: 10700000
liq_4h_short: 61850000
liq_12h_total: 339370000
liq_24h_total: 513820000
liq_24h_long: 377660000
liq_24h_short: 136170000
liq_24h_long_pct: 73.5
liq_1h_share_24h: 1.42
liq_btc_24h: 244440000
liq_eth_24h: 124290000
liq_acciones_tokenizadas_24h: 30280000
liq_metales_24h: 7300000
liq_traders_24h: 108335
liq_orden_mayor_usd: 32620000
liq_orden_mayor_venue: "Bitget · BTCUSDT_UMCBL"
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 43079.00
liq_exchange_mayor_cuota: 34.7
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: "Model 1 · BTCUSDT · Binance · 24 hour"
liqmap_total_abierto: 661400000
liqmap_longs_abajo: 297700000
liqmap_longs_pct: 45
liqmap_shorts_arriba: 363800000
liqmap_shorts_pct: 55
liqmap_nivel_mayor_usd: 37900000
liqmap_nivel_mayor_precio: 42288
liqmap_liquidado_24h: null
liqmap_liquidado_24h_longs: null
liqmap_liquidado_24h_shorts: null
liqmap_primer_arriba_dist_pct: +0.96
liqmap_primer_abajo_dist_pct: -3.32
liqmap_ratio_cercania: 3.46
liqlevels_vista: "3D · 1m"
liqlevels_iman_short_rango: "44426.0-44979.0"
liqlevels_iman_short_dist_pct: +1.57
liqlevels_iman_short_fuerza: 598
liqlevels_iman_long_rango: "42244.6-42490.4"
liqlevels_iman_long_dist_pct: -3.66
liqlevels_iman_long_fuerza: 266
liqlevels_campo_cercano_longs_pct: 22
liqlevels_campo_cercano_short_cambio_24h_pts: +22
liqlevels_fuerza_shorts_total: 3658
liqlevels_fuerza_longs_total: 1111
liqlevels_fuerza_shorts_total_tier: 3709
liqlevels_fuerza_longs_total_tier: 1111
liqlevels_clld: -90
liqlevels_clld_ultimo_giro: "2026-12-16T18:17Z · Bullish turn"
anomalias:
  - "Sesion de CoinGlass cerrada: el campo 'Liquidated in 24h' de C2 devuelve 'Sign in' y su reparto longs/shorts muestra '— / —'. liqmap_liquidado_24h, liqmap_liquidado_24h_longs y liqmap_liquidado_24h_shorts van null. No intentar iniciar sesion desde la tarea; el usuario debe reiniciarla antes de la proxima corrida."
  - "liq_acciones_tokenizadas_24h = 30280000 es un PISO, no la suma completa. Solo se sumaron las entradas con cifra legible en la tabla por activo y ventana: NVDA 4.54M, SOXL 10.68M, MU 1.77M, SNDK 6.18M y XYZ:SP500 7.11M. SKHYNIX, MSTR, XYZ:SOXL, XYZ:ANT, XYZ:GOOGL, XYZ:NVDA y XYZ:XYZ100 aparecen en el heatmap por activo sin cifra legible (estan fuera del top 20 de la tabla numerica). Marcado como parcial."
  - "C3: la tabla de 'Top Liquidation Events' ahora trae 53 filas, no 50. liq_top50_piso usa la fila 50 ($1.14B) tal como pide el metodo; las filas 51-53 se transcriben en el cuerpo."
  - "C1: el bloque 'Top 10 Liquidation Events' de esta pagina viene vacio ('No matching data'), como estaba previsto por el metodo."
  - "C1: el panel 'Live Liquidations' declara explicitamente '30 minutes of data · May be below the market total' ($5.65M, 304 ordenes). No se usa para ningun agregado."
  - "El long% de BTC del heatmap (73.5%) coincide exactamente con el reparto long/short global de 24h (73.5%). Verificado contra la tabla por activo: BTC 24h long 179.69M / total 244.44M = 73.51%, por lo que la coincidencia es real y no un artefacto de panel."
# --- Cambios de schema 2 -> 3 ---
# cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D media ~150 dias);
# cvd_15m_* ahora tiene ventana explicita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*,
# libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h,
# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra
# oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan
# las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter
# estan en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Liquidaciones — 2026-12-16

- **Fecha:** 2026-12-16 (America/New_York al inicio de la captura)
- **Hora local de captura:** 18:42–18:44 (UTC-3)
- **Ventana UTC:** 2026-12-16T21:42:50Z / 2026-12-16T21:44:12Z
- **Método:** extracción por JavaScript sobre el DOM. La tabla de Liquidation Levels no es `<table>`: leída con `__txt`.
- **Viewport:** 1600×1200
- **Anomalías:** 6 (ver frontmatter). Las dos que condicionan la lectura: la sesión cerrada bloquea "Liquidated in 24h", y la suma de acciones tokenizadas es un piso.

## Síntesis de liquidaciones

- **La purga se está apagando.** `liq_1h_share_24h` = 7,31M / 513,82M × 100 = **1,42**, muy por debajo del reparto uniforme de 4,17. En la última hora se liquidó un tercio de lo que correspondería si el flujo fuera parejo.
- **Y cambió de lado mientras se apagaba.** En 24 h el 73,5% de lo liquidado fueron largos ($377,66M contra $136,17M). Pero en las últimas 4 h se invirtió: **85,3% shorts** ($61,85M contra $10,70M), y en la última hora **79,8% shorts**. La ola de largos ya pasó; lo que se está liquidando ahora son cortos, consistente con el rebote desde 43.694 a 44.030 del footprint de 4H.
- **El mapa está inclinado al alza por dos medidas independientes.** C2: shorts arriba $363,8M (55%) contra longs abajo $297,7M (45%). C4: campo cercano ±3% con **78% de la fuerza del lado short** (874 contra 241), y el reparto se movió **+22 puntos a favor de shorts en 24 h**.
- **El premio está más cerca que el riesgo.** `liqmap_ratio_cercania` = 3,32 / 0,96 = **3,46**. El primer nivel de liquidación de cortos está a +0,96% (44.416, $11,2M) y el primero de largos a −3,32% (42.534, $22,3M). Hay un hueco de más de 3% hacia abajo sin un solo nivel.
- **El imán de arriba es más del doble de fuerte que el de abajo.** Zona short más cercana 44.426–44.979 (+1,57%, fuerza 598) contra zona long más cercana 42.244,6–42.490,4 (−3,66%, fuerza 266).
- **Nada de esto es grande en términos históricos.** $513,82M en 24 h contra un piso de $1,14B para entrar al top 50 de eventos: `liq_24h_entra_top50` = false. Está a menos de la mitad del umbral.
- **El CLLD giró a alcista hace poco más de 3 h** (−90, giro el 12-16 18:17 UTC) y acumula +36 de cambio en 1 h. Transcripción obligatoria de la frase del sitio: *"CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals."* **El giro del CLLD no es señal.**
- Advertencia de dato: el reparto de liquidados en 24 h por lado desde el mapa de precio (C2) no se pudo leer por sesión cerrada, así que el contraste entre "lo que ya se liquidó" y "lo que queda abierto" no se puede cerrar hoy.

## C1 · Liquidaciones

`https://www.coinglass.com/liquidations` · captura 2026-12-16T21:42:50Z y 21:43:01Z

**Totales por ventana**

| Ventana | Total | Long | Short | Verificación L+S |
|---|---|---|---|---|
| 1h Rekt | $7.31M | $1.48M | $5.83M | 7.31 ✓ |
| 4h Rekt | $72.55M | $10.70M | $61.85M | 72.55 ✓ |
| 12h Rekt | $339.37M | $239.58M | $99.79M | 339.37 ✓ |
| 24h Rekt | $513.82M | $377.66M | $136.17M | 513.83 ✓ |

**Reparto 24 h**: Long 73.5% · Short 26.5% · Largest exchange share **Binance 34.7%**

**Frase del sitio**: "According to CoinGlass, in the past 24 hours, 108.335 traders liquidated. Total liquidations were $513.82M. The largest observed liquidation order was on Bitget - BTCUSDT_UMCBL, valued at $32.62M."

**Orden mayor observada · 24h**: $32.62M · Bitget · BTCUSDT_UMCBL · **Long** · $43,079.00

**Heatmap por activo (24h)**

| Activo | Liquidaciones | Long % |
|---|---|---|
| BTC | $244.44M | 73.5% |
| ETH | $124.29M | 84.1% |
| Other | $30.20M | — |
| SOL | $12.55M | — |
| SOXL | $10.68M | — |
| ZEC | $7.22M | — |
| XYZ:SP500 | $7.11M | — |
| SNDK | $6.18M | — |
| XAU | $5.21M | — |
| NVDA | $4.55M | — |
| FRAX | $4.54M | — |
| XRP | $4.49M | — |

Resto del heatmap, sin cifra legible (orden descendente tal como lo lista el panel): NEAR, DOGE, ANT, HYPE, XYZ:SOXL, POWER, SOXS, XAG, MU, XYZ:ANT, BNB, KORU, STRK, EDEN, XYZ:GOOGL, ANTHROPIC, XYZ:NVDA, SKHYNIX, LTC, WLD, SPCX, TRUMP, ENA, CLO, SUI, SNXX, MSTR, TIA, O, GOOGL, BTW, 1000PEPE, ADA, XYZ:XYZ100, IO:NVDA, VVV, CRCL, LYN.

**Verificación BTC long%**: long 24h $179.69M / total BTC 24h $244.44M = **73,51%** contra 73,5% del heatmap ✓

**Liquidaciones por exchange (ventana 4h, la vista por defecto)**

| Exchange | Liquidaciones | Long | Short | Cuota | Long/Short |
|---|---|---|---|---|---|
| All | $72.55M | $10.70M | $61.85M | 100.0% | 85.3% Short |
| Binance | $28.07M | $3.99M | $24.08M | 38.7% | 85.8% Short |
| Hyperliquid | $19.57M | $1.29M | $18.27M | 27.0% | 93.4% Short |
| OKX | $9.86M | $1.71M | $8.15M | 13.6% | 82.7% Short |
| Bybit | $5.74M | $1.88M | $3.86M | 7.9% | 67.3% Short |
| Gate | $4.39M | $602.96K | $3.78M | 6.0% | 86.3% Short |
| Bitget | $3.20M | $643.15K | $2.56M | 4.4% | 79.9% Short |
| HTX | $989.43K | $494.57K | $494.87K | 1.4% | 50.0% Short |
| Aster | $421.94K | $46.57K | $375.37K | 0.6% | 89.0% Short |
| Lighter | $245.66K | $45.00K | $200.67K | 0.3% | 81.7% Short |
| Bitfinex | $68.69K | $0 | $68.69K | 0.1% | 100.0% Short |

**Tabla por activo y ventana (top 20 por OI; incluye acciones tokenizadas y metales)**

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $44005.7 | -2.74% | $252.49K | $4.11M | $5.01M | $34.20M | $109.55M | $49.64M | $179.69M | $64.75M |
| 2 | ETH | $1351.62 | -3.80% | $347.45K | $204.36K | $607.45K | $9.15M | $78.27M | $14.71M | $104.58M | $19.72M |
| 3 | SOL | $54.06 | -2.96% | $7.53K | $15.02K | $1.27M | $219.23K | $9.25M | $544.13K | $11.69M | $861.56K |
| 4 | HYPE | $62.325 | -1.96% | $20.05K | $1.25K | $38.28K | $183.77K | $1.49M | $295.84K | $2.09M | $426.22K |
| 5 | ANT | $132.98 | +2.22% | $813.52 | $2.87K | $3.18K | $386.30K | $620.06K | $775.18K | $654.94K | $2.06M |
| 6 | XAU | $3665.91 | -1.23% | $32.99 | $88.33K | $4.97K | $676.39K | $3.48M | $767.10K | $4.41M | $795.45K |
| 7 | NVDA | $123.86 | +3.88% | $3.32K | $203.25K | $5.96K | $851.97K | $904.88K | $1.00M | $3.38M | $1.16M |
| 8 | ZEC | $627.93 | -0.62% | $145.98K | $653.04 | $238.10K | $1.30M | $2.52M | $1.76M | $5.07M | $2.14M |
| 9 | XRP | $0.7289 | -3.44% | $21.31K | $3.46K | $275.65K | $152.02K | $3.04M | $185.99K | $4.23M | $256.29K |
| 10 | SOXL | $36.7 | +19.99% | $92.29K | $242.48K | $129.34K | $2.45M | $1.51M | $5.78M | $3.83M | $6.85M |
| 11 | BNB | $427.78 | -2.21% | $50.87 | $21.41 | $1.16K | $29.58K | $1.24M | $36.93K | $1.53M | $64.27K |
| 12 | SPCX | $147.7 | -0.99% | $0 | $896.06 | $36.43K | $37.28K | $817.51K | $107.85K | $825.92K | $303.99K |
| 13 | DOGE | $0.0436 | -3.00% | $83.09 | $61.85 | $7.60K | $178.40K | $1.13M | $210.71K | $2.69M | $277.31K |
| 14 | XAUT | $3644.96 | -1.26% | $0 | $1.11K | $0 | $2.22K | $66.89K | $4.55K | $102.46K | $4.98K |
| 15 | NEAR | $2.228 | -5.67% | $781.42 | $17.96K | $5.11K | $163.49K | $2.19M | $172.09K | $3.48M | $187.55K |
| 16 | GOOGL | $267.06 | +1.47% | $830.06 | $0 | $835.34 | $2.68K | $187.38K | $2.68K | $672.24K | $14.60K |
| 17 | MU | $811.57 | +8.24% | $0 | $301.60K | $0 | $810.43K | $153.54K | $1.09M | $530.36K | $1.24M |
| 18 | SP500 | $6984.8 | +1.09% | $0 | $13.45K | $0 | $13.45K | $0 | $13.45K | $0 | $13.45K |
| 19 | XAG | $42.51 | -0.96% | $0.04 | $91.18K | $2.51K | $148.30K | $1.36M | $158.55K | $1.89M | $204.58K |
| 20 | XYZ100 | $26279 | +1.95% | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |

**Derivados calculados aquí**

- `liq_1h_share_24h` = liq 1h / liq 24h × 100 = 7,31 / 513,82 × 100 = **1,42** (reparto uniforme = 4,17 → la purga se está apagando).
- `liq_acciones_tokenizadas_24h` = NVDA (3,38+1,16=4,54M) + SOXL (3,83+6,85=10,68M) + MU (0,53+1,24=1,77M) + SNDK (6,18M, del heatmap) + XYZ:SP500 (7,11M, del heatmap) = **$30,28M**. **Es un piso**: SKHYNIX, MSTR y el resto de las XYZ:* no tienen cifra legible.
- `liq_metales_24h` = XAU (4,41+0,795=5,21M) + XAG (1,89+0,205=2,09M) = **$7,30M** ✓ coincide con el heatmap.

**Verificación cruzada A1 ↔ C1**: barra superior de A1 $514,472,910 (21:35:47Z) contra C1 $513.82M (21:42:50Z) → 0,13% de diferencia, muy por debajo del 5% ✓

**Bloques no usados**: "Top 10 Liquidation Events" de esta página viene vacío ("No matching data"). "Live Liquidations" declara 30 minutos de datos ($5.65M, 304 órdenes) y "May be below the market total": no se usa para ningún agregado.

## C2 · Liquidation Heatmap por precio

`https://www.coinglass.com/LiquidationHeatMap/BTC` · captura 2026-12-16T21:43:27Z

**Cabecera**: Model 1 · Pair **BTCUSDT** · **Binance** · Range **24 hour** · Layout Single chart · **Updated 18:43 (sitio, UTC-3) = 21:43Z** · Intensity ≥0% · 0 – ≤100% · 37.9M

**Niveles clave — arriba (liquidación de cortos)**

| Precio | Tamaño | Distancia |
|---|---|---|
| 45,889 | $9.1M | +4.31% |
| 45,603 | $14.7M | +3.66% |
| 45,439 | $27.3M | +3.28% |
| 45,235 | $9.7M | +2.82% |
| 44,825 | $20.9M | +1.89% |
| 44,703 | $17.4M | +1.61% |
| 44,580 | $18.1M | +1.33% |
| **44,416** | **$11.2M** | **+0.96%** ← primer nivel a favor |

**Niveles clave — abajo (liquidación de largos)**

| Precio | Tamaño | Distancia |
|---|---|---|
| **42,534** | **$22.3M** | **−3.32%** ← primer nivel en contra |
| 42,288 | $37.9M | −3.88% |
| 42,084 | $15.1M | −4.34% |
| 41,838 | $22.5M | −4.90% |
| 41,224 | $7.4M | −6.30% |
| 40,979 | $7.5M | −6.85% |

El panel solo muestra 6 niveles abajo contra 8 arriba, y el primero hacia abajo está a 3,32%: por debajo del precio no hay nada hasta 42.534.

**Market overview**

| Campo | Valor |
|---|---|
| Open liquidation levels (total) | $661.4M |
| Longs (below price) | $297.7M · **45%** |
| Shorts (above price) | $363.8M · **55%** |
| Liquidated in 24h | **Sign in** → null (sesión cerrada) |
| of which longs / shorts | — / — → null |
| Largest single level | $37.9M (en 42,288) |
| Price step / column period | 40.92 / 5m |

**Verificaciones**: longs + shorts = 297,7 + 363,8 = $661,5M contra total declarado $661,4M → 0,015% ✓ · 297,7/661,4 = 45,01% ✓ · 363,8/661,4 = 55,00% ✓

**Derivado calculado aquí**: `liqmap_ratio_cercania` = distancia del primer nivel en contra del largo / distancia del primer nivel a favor = 3,32 / 0,96 = **3,46**. Mayor a 1: el premio está más cerca que el riesgo.

## C3 · Top Liquidation Events

`https://www.coinglass.com/pro/futures/liquidation-events` · captura 2026-12-16T21:43:53Z

Tabla histórica que casi no cambia. **La tabla ahora trae 53 filas, no 50.**

| Rank | Fecha | Liquidaciones | Long | Short | Liq.Traders | Amplitud BTC % | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| 4 | 2021-02-21 | $4.10B | $3.69B | $403.31M | 427.14K | 14.88 | Overheated rally correction |
| … | | | | | | | |
| **50** | **2021-03-30** | **$1.14B** | $843.07M | $293.42M | 173.46K | 5.1 | - |
| 51 | 2021-02-09 | $1.12B | $908.31M | $208.38M | 186.62K | 8.18 | - |
| 52 | 2021-04-12 | $1.12B | $397.23M | $719.20M | 153.15K | 6.74 | - |
| 53 | 2024-12-04 | $1.10B | $816.82M | $279.63M | 208.19K | 14.62 | - |

**Piso del registro** (`liq_top50_piso`): **$1.14B**. El total de 24 h de hoy es $513,82M, un 45% de ese piso → **`liq_24h_entra_top50` = false**. No se transcriben más filas porque el total de hoy no lo supera.

## C4 · Liquidation Levels

`https://www.coinglass.com/liquidation-levels/BTC` · captura 2026-12-16T21:44:12Z

**Cabecera**: Binance · BTCUSDT · vista por defecto **3D · 1m** · Last price 43,996.2 (−2.82% 24 h)

| Campo | Valor |
|---|---|
| Nearest short magnet zone | **44,426.0 – 44,979.0** · +1.57% · Strength **598** |
| Nearest long magnet zone | **42,244.6 – 42,490.4** · −3.66% · Strength **266** |
| CLLD | **−90** · ▲ Bullish turn **12-16 15:17 (sitio) = 18:17Z** · More short levels · 1h change **+36** |

**Niveles clave dentro de ±2%, ordenados por fuerza**

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 44,871.5 | +1.99% | High leverage | 37.5 |
| Short | 44,687.2 | +1.57% | Mid leverage | 37.5 |
| Short | 44,564.3 | +1.29% | Mid leverage | 41.5 |
| Short | 44,502.8 | +1.15% | High leverage | **72.7** |
| Short | 44,441.4 | +1.01% | Mid leverage | 44.1 |
| *Last price 43,996.2* | | | | |
| Long | 43,519.6 | -1.08% | High leverage | 8.4 |
| Long | 43,366.0 | -1.43% | High leverage | 14.5 |
| Long | 43,335.3 | -1.50% | High leverage | 20.3 |
| Long | 43,181.7 | -1.85% | High leverage | 18.5 |
| Long | 43,150.9 | -1.92% | High leverage | 13.5 |

Dentro de ±2% los cinco niveles short suman 233,3 de fuerza y los cinco long 75,2: tres veces más densidad arriba. Además, **todos los niveles long dentro de ±2% son de alto apalancamiento**, los más frágiles.

**Strength by distance** (cubre solo hasta ±10%) — Shorts **3,658** · Longs **1,111**

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 151 | 7 |
| 1–2% | 446 | 97 |
| 2–3% | 281 | 136 |
| 3–5% | 775 | 777 |
| 5–10% | 2,005 | 93 |

Verificación de bandas: shorts 151+446+281+775+2005 = 3.658 ✓ · longs 7+97+136+777+93 = 1.110 contra 1.111 declarado (redondeo) ✓

La banda 3–5% es la única equilibrada (775 contra 777). Por encima de 5% el mapa es casi todo short (2.005 contra 93).

**By leverage tier** (cuenta todos los niveles) — Shorts **3,709** · Longs **1,111** · Total **4,819**

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 1,282 | 409 |
| Mid leverage | 2,157 | 523 |
| Low leverage | 270 | 178 |

Que los totales de "Strength by distance" (3.658/1.111) y "By leverage tier" (3.709/1.111) no coincidan **es esperable y no es anomalía**: el primero cubre hasta ±10% y el segundo todos los niveles abiertos.

**Magnet zones — top 3 por lado dentro de ±10%**

| Lado | # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|---|
| Shorts get liquidated | 1 | 44,426.0 – 44,979.0 | +1.57% | 598 | 1.26% |
| Shorts get liquidated | 2 | 46,146.6 – 46,423.1 | +5.17% | 562 | 0.63% |
| Shorts get liquidated | 3 | 47,283.4 – 47,529.2 | +7.72% | 398 | 0.56% |
| Longs get liquidated | 1 | 42,244.6 – 42,490.4 | -3.66% | 266 | 0.56% |
| Longs get liquidated | 2 | 42,091.0 – 42,244.6 | -4.16% | 218 | 0.35% |
| Longs get liquidated | 3 | 41,660.8 – 41,937.3 | -4.98% | 147 | 0.63% |

El sitio rotula estas zonas como "a risk map, not a forecast".

**Near-field balance (±3% del precio)**

| Campo | Valor |
|---|---|
| Longs | 22% · 241 |
| Shorts | 78% · 874 |
| Frase del sitio | "Heavier on shorts: an up-move would be amplified by short liquidations" |
| Cambio 24 h | **short share +22 pts vs 24h ago** |

Es el dato más fuerte del bloque: el campo cercano pasó de ~56% a 78% de peso short en 24 horas.

**CLLD history — giros recientes**

| Giro | Hora del sitio (UTC-3) | UTC |
|---|---|---|
| ▲ Bullish turn | 12-16 15:17 | 2026-12-16T18:17Z |
| ▼ Bearish turn | 12-16 07:16 | 2026-12-16T10:16Z |
| ▲ Bullish turn | 12-15 01:07 | 2026-12-15T04:07Z |
| ▼ Bearish turn | 12-14 04:36 | 2026-12-14T07:36Z |

Bullish turns 2 · Bearish turns 2 en la ventana mostrada.

> **Transcripción obligatoria del sitio:** "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." **El giro del CLLD no es señal.**
