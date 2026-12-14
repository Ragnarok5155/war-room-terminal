---
schema: 3
doc: liquidaciones
fecha: 2026-12-08
captura_utc_inicio: 2026-12-08T21:43:57Z
captura_utc_fin: 2026-12-08T21:45:14Z
btc_precio: 47527.5
viewport: 1600x1200
liq_1h_total: 2250000
liq_4h_total: 39860000
liq_4h_long: 7570000
liq_4h_short: 32290000
liq_12h_total: 165450000
liq_24h_total: 263400000
liq_24h_long: 151830000
liq_24h_short: 111560000
liq_24h_long_pct: 57.6
liq_1h_share_24h: 0.85
liq_btc_24h: 127910000
liq_eth_24h: 48510000
liq_acciones_tokenizadas_24h: 12701030
liq_metales_24h: 1597410
liq_traders_24h: 88668
liq_orden_mayor_usd: 2730000
liq_orden_mayor_venue: Binance
liq_orden_mayor_lado: Long
liq_orden_mayor_precio: 46349.32
liq_exchange_mayor_cuota: 41.7
liq_top50_piso: 1140000000
liq_24h_entra_top50: false
liqmap_modelo: Model 1
liqmap_total_abierto: 376400000
liqmap_longs_abajo: 185000000
liqmap_longs_pct: 49
liqmap_shorts_arriba: 191300000
liqmap_shorts_pct: 51
liqmap_nivel_mayor_usd: 25200000
liqmap_nivel_mayor_precio: null
liqmap_liquidado_24h: 44500000
liqmap_liquidado_24h_longs: 23200000
liqmap_liquidado_24h_shorts: 21200000
liqmap_primer_arriba_dist_pct: 1.17
liqmap_primer_abajo_dist_pct: -0.81
liqmap_ratio_cercania: 0.69
liqlevels_vista: 3D - 1m
liqlevels_iman_short_rango: 47910.6-48226.2
liqlevels_iman_short_dist_pct: 1.12
liqlevels_iman_short_fuerza: 128
liqlevels_iman_long_rango: 45828.1-46049.0
liqlevels_iman_long_dist_pct: -3.36
liqlevels_iman_long_fuerza: 311
liqlevels_campo_cercano_longs_pct: 19
liqlevels_campo_cercano_short_cambio_24h_pts: 39
liqlevels_fuerza_shorts_total: 1194
liqlevels_fuerza_longs_total: 1850
liqlevels_fuerza_shorts_total_tier: 1194
liqlevels_fuerza_longs_total_tier: 1919
liqlevels_clld: 880
liqlevels_clld_ultimo_giro: 2026-12-07T23:35
anomalias:
  - "C2: en la corrida principal (21:44:34Z) la sesion de CoinGlass estaba cerrada y 'Liquidated in 24h' mostraba 'Sign in'. El usuario relogueo y el campo se recapturo a las 21:58:27Z, 14 minutos despues del resto del bloque: liqmap_liquidado_24h = 44.5M, longs 23.2M, shorts 21.2M. Es un acumulado de 24h, asi que el desfasaje de 14 min no lo invalida, pero la hora propia (21:58:27Z) queda registrada solo en esta anomalia y en el cuerpo: no se agrego un campo nuevo al frontmatter para no alterar el schema 3. El resto de los campos de C2 son de la lectura de 21:44:34Z y NO se actualizaron, para que el bloque siga siendo una sola foto."
  - "C2: el panel no expone el precio del nivel individual mayor ($25.2M), solo su monto. liqmap_nivel_mayor_precio va null. El nivel mas grande de la lista de niveles clave es 23.5M en 45,970 (-3.29%), que es otro dato."
  - "C1 (tabla por activo): PARCIAL. Solo se lee la primera pagina (20 activos de 50+). liq_acciones_tokenizadas_24h suma NVDA + SOXL + SNDK + MU ($12,701,030); SKHYNIX y las variantes XYZ:* aparecen en el heatmap pero no en la primera pagina de la tabla, asi que quedan fuera. liq_metales_24h incluye solo XAU ($1,597,410): XAG figura en el heatmap y en A5 pero no en la primera pagina de esta tabla. Ambos campos son pisos, no totales."
  - "C1: la cuota de exchange mayor (Binance 41.7%) es de la ventana 24h, mientras la tabla por exchange transcripta esta en la ventana 4h (ahi Binance marca 45.2%). Son dos ventanas distintas, no una contradiccion."
  - "C1: el long% de BTC del heatmap (58.4%) no es verificable de forma independiente contra otra fuente de la misma pagina mas que contra la propia tabla por activo, que lo confirma (74.71/127.90 = 58.41%)."
# schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D media ~150 dias);
# cvd_15m_* ahora tiene ventana explicita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*,
# libro_agregado_*, muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h,
# etf_fila_hoy_publicada, options_oi*, viewport; oc_mvrv_zscore se elimina y entra
# oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct y se agregan las
# vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter
# estan en UTC (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass — Liquidaciones · 2026-12-08

- Fecha (America/New_York al inicio de la captura): 2026-12-08
- Hora local del navegador: 18:43–18:45 (UTC-3)
- Ventana UTC de este bloque: 2026-12-08T21:43:57Z – 2026-12-08T21:45:14Z
- Método: extracción por JavaScript sobre el DOM. Viewport 1600×1200.
- Anomalías: 5 (ver frontmatter). La sesión de CoinGlass estaba cerrada durante la corrida principal; el usuario relogueó y **"Liquidated in 24h" de C2 se recapturó a las 2026-12-08T21:58:27Z**. Ningún campo quedó en `null` por sesión.

## Síntesis de liquidaciones

- **La purga se está apagando.** `liq_1h_share_24h = 0,85` contra un reparto uniforme de 4,17: la última hora aportó una quinta parte de lo que le correspondería. Las liquidaciones de 24 h ($263,40M) cayeron 53,75% respecto del día anterior.
- **El lado que sangra cambió de signo dentro del día.** En 24 h manda el largo (long 57,6% / short 42,4%), pero en las ventanas recientes manda el corto: 4 h con $7,57M long contra **$32,29M short** (81% short), y 12 h con 100,82M long / 64,63M short. El flush de largos es de la primera mitad de la ventana; las últimas horas vinieron apretando a los cortos.
- **El mapa de niveles está cargado contra los cortos cerca del precio y contra los largos lejos.** Campo cercano ±3%: **shorts 81% (956 de fuerza) vs longs 19% (225)**, con la cuota de cortos **+39 puntos vs 24 h atrás**. Pero el imán más fuerte en términos absolutos está abajo: zona de largos 45.828–46.049 con fuerza 311, a −3,36%.
- **El riesgo inmediato está más cerca que el premio:** `liqmap_ratio_cercania = 0,69` (primer nivel abajo a −0,81% con $12,8M; primer nivel arriba a +1,17% con $12,4M). Por debajo de 1, el nivel en contra del largo está más cerca que el que lo favorece.
- Esto es coherente con los dos mapas pero en escalas distintas: C2 (24 h, Binance BTCUSDT) ve el total abierto casi equilibrado (longs 49% / shorts 51%, $376,4M), y C4 (3 días) ve 1.194 de fuerza short contra 1.850 long en ±10%, con la asimetría short concentrada en el primer 3%.
- El día de hoy ($263,40M) **no entra en el top 50 histórico**, cuyo piso es $1,14B. El 2026-12-03 ($3,67B, "quantum risk sell-off") sí está, en el puesto 5.
- **El CLLD está en +880 con giro bajista el 2026-12-07T23:35Z.** El propio sitio dice que sus giros aciertan "about half the time": **el giro del CLLD no es señal**.
- Datos que no se citan como evidencia: todo lo marcado como anomalía arriba, en particular `liq_acciones_tokenizadas_24h` y `liq_metales_24h`, que son pisos parciales.

## C1 · Liquidaciones

URL: https://www.coinglass.com/liquidations — capturas 2026-12-08T21:43:57Z y 2026-12-08T21:44:09Z

### Totales por ventana

| Ventana | Total | Long | Short | Verificación long+short |
|---|---|---|---|---|
| 1h Rekt | $2,25M | $1,89M | $360,01K | 2,250 ✔ |
| 4h Rekt | $39,86M | $7,57M | $32,29M | 39,86 ✔ |
| 12h Rekt | $165,45M | $100,82M | $64,63M | 165,45 ✔ |
| 24h Rekt | $263,40M | $151,83M | $111,56M | 263,39 vs 263,40 ✔ |

**Reparto 24 h:** Long 57,6% · Short 42,4% (verificación: 151,83/263,40 = 57,64% ✔)

**Derivado calculado acá:** `liq_1h_share_24h = liq 1h / liq 24h × 100 = 2,25 / 263,40 × 100 = **0,85**`. Reparto uniforme = 4,17 → muy por debajo: **la purga se está apagando**.

### Heatmap por activo (24h)

BTC **$127,91M** (Long 58,4%) · ETH **$48,51M** (Long 63,8%) · Other $13,79M · ZETA $13,52M · SOL $7,14M · SOXL $5,61M · SNDK $5,05M · ZEC $4,76M · STRK $4,54M · EDEN $2,52M · ENA $2,25M · SNXX $1,97M · luego (sin monto en el DOM, por orden descendente): POWER, XAU, XRP, NVDA, NEAR, XYZ:SOXL, 1000PEPE, ANT, BNB, RIVER, ALGO, BB, SOXS, XYZ:SNDK, BLESS, DOGE, AAVE, PEPE, HYPE, MU, KORU, XYZ:JIO, ANTHROPIC, XYZ:MINIMAX, SKHYNIX, MINIMAX, INIT, XYZ:TSLA, TRUMP, XYZ:ANT, XAG, PIEVERSE, FIGHT, FIL, XYZ:NBIS, APE, TRUST, XYZ:SNXX

**Verificación BTC long%:** (long 24h BTC) / (total BTC 24h) = 74,71 / 127,90 = **58,41%** vs 58,4% declarado ✔

### Frase del sitio y orden mayor

"According to CoinGlass, in the past 24 hours, **88.668 traders liquidated**. Total liquidations were **$263.40M**. The largest observed liquidation order was on **Binance - BTCUSDT**, valued at **$2.73M**."

Largest observed order · 24h: **$2,73M · Binance · BTCUSDT · Long · $46.349,32**
Largest exchange share (24h): **Binance 41,7%**

### Exchange Liquidations (ventana 4h)

| Exchange | Liquidations | Long | Short | Market share | Long/Short |
|---|---|---|---|---|---|
| All | $39.86M | $7.57M | $32.29M | 100.0% | 81.0% Short |
| Binance | $18.00M | $3.19M | $14.82M | 45.2% | 82.3% Short |
| OKX | $5.01M | $1.77M | $3.24M | 12.6% | 64.7% Short |
| Bybit | $4.93M | $877.26K | $4.05M | 12.4% | 82.2% Short |
| Gate | $4.14M | $452.24K | $3.68M | 10.4% | 89.1% Short |
| Hyperliquid | $3.69M | $292.60K | $3.39M | 9.3% | 92.1% Short |
| Bitget | $2.09M | $408.57K | $1.68M | 5.2% | 80.4% Short |
| HTX | $1.10M | $548.73K | $548.03K | 2.8% | 50.0% Long |
| Aster | $462.33K | $28.51K | $433.81K | 1.2% | 93.8% Short |
| Lighter | $450.81K | $8.12K | $442.69K | 1.1% | 98.2% Short |
| Bitfinex | $0 | — | — | 0.0% | — |

Verificación: suma por exchange $39,86M vs All $39,86M ✔. Suma de cuotas 100,2% (tolerancia 1 punto) ✔

### Tabla por activo y ventana (primera página, 20 activos)

| # | Activo | Precio | 24h% | 1h Long | 1h Short | 4h Long | 4h Short | 12h Long | 12h Short | 24h Long | 24h Short |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47527.5 | +0.10% | $420.53K | $3.51K | $2.24M | $19.39M | $50.88M | $32.68M | $74.71M | $53.19M |
| 2 | ETH | $1434.77 | -0.92% | $320.59K | $29.72K | $1.42M | $5.72M | $18.46M | $10.59M | $30.93M | $17.58M |
| 3 | SOL | $60 | +1.30% | $26.27K | $0 | $153.51K | $762.04K | $1.89M | $1.52M | $4.82M | $2.32M |
| 4 | HYPE | $59.563 | +2.84% | $636.38 | $0 | $4.58K | $37.31K | $176.90K | $241.81K | $310.09K | $297.42K |
| 5 | XAU | $3762.25 | -0.54% | $24.96K | $0 | $40.20K | $128.66K | $312.15K | $577.07K | $437.41K | $1.16M |
| 6 | ZEC | $766.81 | +3.98% | $35.00K | $27.27K | $53.21K | $652.12K | $1.56M | $977.21K | $2.19M | $2.56M |
| 7 | NVDA | $130.43 | +0.34% | $5.21 | $0 | $176.06K | $26.25K | $1.12M | $75.68K | $1.15M | $348.52K |
| 8 | XRP | $0.7927 | +0.70% | $17.99K | $0 | $30.88K | $313.13K | $589.22K | $518.21K | $834.70K | $666.44K |
| 9 | ANT | $115.85 | +2.41% | $483.55 | $10.98K | $39.37K | $99.41K | $283.90K | $423.33K | $376.26K | $457.84K |
| 10 | SOXL | $32.64 | -1.45% | $51.88K | $25.97K | $108.35K | $74.79K | $3.73M | $464.15K | $4.01M | $1.59M |
| 11 | BNB | $448.11 | -0.50% | $3.22K | $98.78 | $4.62K | $77.54K | $518.68K | $94.53K | $705.75K | $117.99K |
| 12 | SPCX | $134.58 | +5.30% | $935.25 | $0 | $4.69K | $6.63K | $56.85K | $186.37K | $64.74K | $195.19K |
| 13 | NEAR | $2.984 | +4.52% | $9.10K | $525.78 | $25.73K | $189.49K | $170.04K | $210.07K | $324.28K | $780.58K |
| 14 | XAUT | $3737.59 | -0.40% | $261.61 | $0 | $968.71 | $0 | $13.03K | $2.14K | $13.22K | $3.24K |
| 15 | GOOGL | $284.92 | -1.05% | $57.39 | $0 | $57.39 | $0 | $60.10K | $11.71 | $61.15K | $11.71 |
| 16 | DOGE | $0.0489 | -0.06% | $7.74K | $0 | $26.36K | $74.89K | $234.18K | $129.70K | $414.49K | $236.71K |
| 17 | MU | $667.14 | -1.02% | $5.52K | $0 | $5.99K | $15.13K | $438.12K | $21.23K | $454.88K | $107.63K |
| 18 | CL | $82.03 | +1.16% | $1.52K | $0 | $1.88K | $29.72K | $54.84K | $30.32K | $179.33K | $69.81K |
| 19 | SP500 | $7245.3 | +0.37% | $0 | $0 | $0 | $0 | $0 | $0 | $0 | $0 |
| 20 | SNDK | $89.25 | -0.69% | $234.79K | $3.68K | $266.34K | $760.55K | $2.77M | $1.15M | $3.31M | $1.73M |

**Acciones tokenizadas y semis (24h, suma long+short, piso parcial):** NVDA $1.498.520 + SOXL $5.600.000 + SNDK $5.040.000 + MU $562.510 = **$12.701.030**. SKHYNIX y las variantes XYZ:* quedan fuera de la primera página.
**Metales (24h, piso parcial):** XAU $437.410 + $1.160.000 = **$1.597.410**. XAG no aparece en la primera página.

### Top 10 Liquidation Events (contexto histórico, de C1)

| Rank | Fecha | Liquidaciones | Evento |
|---|---|---|---|
| 01 | 2025-10-10 | $19.16B | U.S. tariff hike on China |
| 02 | 2021-04-17 | $9.94B | AML crackdown rumor + mining halt |
| 03 | 2021-05-18 | $9.01B | Tesla stance reversal + regulatory tightening |
| 04 | 2021-02-21 | $4.10B | Overheated rally correction |
| 05 | 2026-12-03 | $3.67B | Market fears over quantum risk spark crypto sell-off |
| 06 | 2021-09-06 | $3.65B | El Salvador BTC law launch dump |
| 07 | 2025-09-21 | $3.62B | Over-leveraged longs flushed |
| 08 | 2021-02-22 | $3.15B | Yellen anti-BTC remarks |
| 09 | 2021-04-22 | $2.92B | U.S. capital-gains tax hike plan |
| 10 | 2026-08-18 | $2.99B | US Treasury Buybacks + SEC Crypto Reg. Tailwinds |

*(a diferencia de corridas anteriores, hoy este bloque sí trajo datos y no "No matching data"; nótese que el sitio lista el puesto 10 con un monto mayor al del 9: es el orden del sitio, se transcribe tal cual)*

### Live Liquidations (30m)

$668,36K · 148 orders · −$17,84K desde la apertura del panel · ventana del sitio 18:13–18:43 (UTC-3) = 2026-12-08T21:13Z–21:43Z

## C2 · Liquidation Heatmap por precio

URL: https://www.coinglass.com/LiquidationHeatMap/BTC — captura 2026-12-08T21:44:34Z

**Cabecera: Model 1 · BTCUSDT · Binance · Range 24 hour · Updated 18:44 (hora del sitio, UTC-3) = 2026-12-08T21:44Z**

### Niveles clave

**Arriba · short liquidations:**

| Precio | Tamaño | Distancia |
|---|---|---|
| 48,094 | 12.4M | +1.17% |
| 48,330 | 23.4M | +1.67% |
| 48,487 | 14.3M | +2.00% |
| 48,644 | 7.5M | +2.33% |
| 48,802 | 10.0M | +2.66% |
| 49,274 | 3.2M | +3.66% |
| 49,470 | 7.2M | +4.07% |
| 49,745 | 5.0M | +4.65% |

**Abajo · long liquidations:**

| Precio | Tamaño | Distancia |
|---|---|---|
| 47,150 | 12.8M | -0.81% |
| 46,678 | 6.4M | -1.80% |
| 46,402 | 10.4M | -2.38% |
| 46,166 | 17.1M | -2.88% |
| 45,970 | 23.5M | -3.29% |
| 45,695 | 7.8M | -3.87% |
| 45,537 | 10.7M | -4.20% |
| 44,987 | 6.4M | -5.36% |

### Market overview

- Open liquidation levels (total): **$376,4M**
- Longs (below price): **$185,0M — 49%**
- Shorts (above price): **$191,3M — 51%**
- **Liquidated in 24h: $44,5M** — de los cuales **longs $23,2M / shorts $21,2M** (recaptura 2026-12-08T21:58:27Z, con la sesión ya reabierta; cabecera `Updated 18:58` del sitio = 21:58Z). Verificación: 23,2 + 21,2 = 44,4 vs 44,5 → 0,22% ✔
- Largest single level: **$25,2M** (el panel no publica su precio)
- Price step / column period: **39,33 / 5m**

Verificación: longs $185,0M + shorts $191,3M = $376,3M vs total $376,4M → 0,03% ✔

**Sobre el alcance de "Liquidated in 24h":** los $44,5M son de **BTCUSDT · Binance** solamente, contra los $263,40M de C1, que son de todos los activos y todos los venues. No son cifras comparables ni una divergencia: C1 mide el mercado entero, C2 un solo par en un solo exchange. Dentro de C2 el reparto está casi equilibrado (longs 52,1% / shorts 47,9%), más parejo que el 57,6/42,4 del mercado completo en C1.

**Derivado calculado acá:** `liqmap_ratio_cercania = distancia % del primer nivel abajo / distancia % del primer nivel arriba = 0,81 / 1,17 = **0,69**`. Por debajo de 1: **el riesgo está más cerca que el premio** para un largo.

## C3 · Top Liquidation Events

URL: https://www.coinglass.com/pro/futures/liquidation-events — captura 2026-12-08T21:44:55Z

Tabla histórica de los mayores eventos; casi no cambia entre corridas. Se transcriben las 3 primeras filas y la fila 50 (su total es el piso del registro).

| Ranking | Fecha | Liquidaciones | Long | Short | Liq. Traders | BTC Amplitude (%) | Evento |
|---|---|---|---|---|---|---|---|
| 🥇 1 | 2025-10-10 | $19.16B | $16.70B | $2.46B | 1.63M | 17.26 | U.S. tariff hike on China |
| 🥈 2 | 2021-04-17 | $9.94B | $9.03B | $911.75M | 1.03M | 15.33 | AML crackdown rumor + mining halt |
| 🥉 3 | 2021-05-18 | $9.01B | $7.87B | $1.15B | 838.42K | 25.64 | Tesla stance reversal + regulatory tightening |
| **50** | **2021-03-30** | **$1.14B** | $843.07M | $293.42M | 173.46K | 5.1 | — |

**Piso del top 50: $1,14B.** El total de 24 h de hoy ($263,40M) está muy por debajo: **`liq_24h_entra_top50 = false`**. (La tabla renderiza 53 filas; las filas 51–53 son 2021-02-09 $1,12B, 2021-04-12 $1,12B y 2024-12-04 $1,10B.)

## C4 · Liquidation Levels

URL: https://www.coinglass.com/liquidation-levels/BTC — captura 2026-12-08T21:45:14Z

**Vista por defecto: Binance BTCUSDT · 3D · 1m.** Last price 47.539,3 (+0,08% 24h).

### Zonas imán más cercanas

- **Nearest short magnet zone: 47.910,6 – 48.226,2 · +1,12% · Strength 128**
- **Nearest long magnet zone: 45.828,1 – 46.049,0 · −3,36% · Strength 311**

### CLLD · Cumulative Liquidation Levels Delta

- Valor: **+880** · **▼ Bearish turn** 12-07 20:35 (hora del sitio, UTC-3) = **2026-12-07T23:35Z**
- "More long levels · 1h change +4"
- Giros recientes: ▼ Bearish turn 12-07 20:35 (sitio) = 2026-12-07T23:35Z · ▲ Bullish turn 12-06 00:27 (sitio) = 2026-12-06T03:27Z
- Conteo: ▲ Bullish turns 1 · ▼ Bearish turns 1
- **Frase del sitio, transcripta:** "CLLD moves with price, not ahead of it: in our backtest its turns called the next hours right about half the time, so read them as shifts in who is adding leverage, not as trade signals." → **el giro del CLLD no es señal.**

### Niveles clave dentro de ±2%, ordenados por fuerza

| Lado | Precio | Distancia | Apalancamiento | Fuerza |
|---|---|---|---|---|
| Short | 48,494.4 | +2.01% | Mid leverage | 74.5 |
| Short | 48,431.3 | +1.88% | Mid leverage | 41.4 |
| Short | 48,399.7 | +1.81% | Mid leverage | 45.2 |
| Short | 48,368.1 | +1.74% | High leverage | 43.5 |
| Short | 48,273.5 | +1.54% | High leverage | 54.3 |
| *Last price 47,539.3* | | | | |
| Long | 47,074.4 | -0.98% | High leverage | 15.8 |
| Long | 47,011.3 | -1.11% | High leverage | 12.9 |
| Long | 46,727.4 | -1.71% | High leverage | 12.4 |
| Long | 46,632.7 | -1.91% | Mid leverage | 9.7 |
| Long | 46,601.1 | -1.97% | Mid leverage | 15.8 |

### Strength by distance (cubre solo hasta ±10%)

**Shorts 1.194 · Longs 1.850**

| Banda | Shorts | Longs |
|---|---|---|
| 0–1% | 63 | 48 |
| 1–2% | 461 | 87 |
| 2–3% | 432 | 89 |
| 3–5% | 220 | 890 |
| 5–10% | 18 | 735 |

Verificación interna: shorts 63+461+432+220+18 = 1.194 ✔ · longs 48+87+89+890+735 = 1.849 vs 1.850 ✔

### By leverage tier (cuenta todos los niveles)

**Shorts 1.194 · Longs 1.919 · Total 3.113**

| Tier | Shorts | Longs |
|---|---|---|
| High leverage | 356 | 579 |
| Mid leverage | 710 | 1,063 |
| Low leverage | 129 | 277 |

Verificación interna: shorts 356+710+129 = 1.195 ≈ 1.194 ✔ · longs 579+1.063+277 = 1.919 ✔

Que los totales de "Strength by distance" (longs 1.850) y "By leverage tier" (longs 1.919) no coincidan **es esperable**: el primero cubre solo ±10% y el segundo cuenta todos los niveles. **No es anomalía.**

### Magnet zones (top 3 por lado, dentro de ±10%)

**Shorts get liquidated:**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 48,226.2 – 48,825.7 | +2.05% | 726 | 1.26% |
| 2 | 47,910.6 – 48,226.2 | +1.12% | 128 | 0.66% |
| 3 | 48,983.4 – 49,172.8 | +3.23% | 126 | 0.40% |

**Longs get liquidated:**

| # | Rango | Distancia | Fuerza | Ancho |
|---|---|---|---|---|
| 1 | 45,828.1 – 46,049.0 | -3.36% | 311 | 0.46% |
| 2 | 45,260.1 – 45,512.5 | -4.51% | 306 | 0.53% |
| 3 | 45,512.5 – 45,828.1 | -3.95% | 210 | 0.66% |

### Near-field balance (±3% del precio)

- **Longs 19% · 225**
- **Shorts 81% · 956**
- Lectura del sitio: "Heavier on shorts: an up-move would be amplified by short liquidations · **short share +39 pts vs 24h ago**"

Verificación contra las bandas 0–3% de "Strength by distance": shorts 63+461+432 = 956 ✔ · longs 48+87+89 = 224 ≈ 225 ✔
