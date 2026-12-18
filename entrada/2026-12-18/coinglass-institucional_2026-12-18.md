---
schema: 4
doc: institucional
fecha: 2026-12-18
captura_utc_inicio: 2026-12-18T21:48:13Z
captura_utc_fin: 2026-12-18T21:50:02Z
btc_precio: 45586.7
viewport: 1600x1200
etf_total_net_inflow_usd: 49510000000
etf_total_net_inflow_btc: 591740
etf_flujo_diario_usd: -89400000
etf_flujo_diario_btc: -2030
etf_volumen_diario_usd: 2300000000
etf_net_assets_usd: 66440000000
etf_last_update_utc: 2026-12-18T05:05Z
etf_aum_total: 66447710000
etf_precio_implicito: 44039.4
etf_aum_por_fondo:
  IBIT: 33170000000
  FBTC: 14920000000
  GBTC: 5400000000
  BTC: 5420000000
  BITB: 2530000000
  TBIT: 1250000000
  BITO: 1620000000
  HODL: 644930000
  BRRR: 472120000
  BTCO: 421780000
  EZBC: 366140000
  BTCW: 167760000
  BITS: 22840000
  BITC: 4550000
  BTF: 16240000
  BETH: 16350000
  DEFI: 5000000
  BETE: null
  BITW: null
  MSBT: null
etf_ibit_precio: 25.82
etf_ibit_24h_pct: -0.88
etf_ibit_aum: 33170000000
etf_ibit_shares_outstanding: 1260000000
etf_ibit_turnover_pct: 4.240
etf_fbtc_aum: 14920000000
etf_gbtc_aum: 5400000000
etf_gbtc_expense_ratio: 1.50
cot_fecha_dato: 2026-12-14
cot_unidad: "contratos (la pagina rotula solo 'Unit', sin declarar 5BTC en esta corrida)"
cot_oi_contratos: 18931
cot_oi_cambio: -42
cot_traders_total: 120
cot_noncomm_long: 13266
cot_noncomm_short: 13030
cot_noncomm_spreads: 3814
cot_comm_long: 1045
cot_comm_short: 986
cot_nonreportable_long: 806
cot_nonreportable_short: 1101
cot_dealer_long: 4438
cot_dealer_short: 2089
cot_assetmgr_long: 3943
cot_assetmgr_short: 1719
cot_levfunds_long: 5583
cot_levfunds_short: 8272
cot_otherrep_long: 160
cot_otherrep_short: 1749
cot_levfunds_neto: -2689
cot_assetmgr_neto: 2224
bal_total_btc: 2632816.30
bal_coinbase_btc: 795397.50
bal_coinbase_24h: 35887.74
bal_coinbase_7d: 264.85
bal_coinbase_30d: -70849.15
bal_binance_btc: 702967.81
bal_binance_24h: -114.59
bal_binance_30d: 31628.12
bal_por_exchange:
  Coinbase Pro: 795397.50
  Binance: 702967.81
  Bitfinex: 438266.76
  Kraken: 224407.64
  OKX: 190669.92
  Gemini: 78296.19
  Bybit: 77803.11
  Bitget: 34343.04
  bitFlyer: 32870.11
  Gate: 28254.95
opt_oi_calls_btc: 358289.52
opt_oi_puts_btc: 285857.88
opt_oi_call_pct: 55.62
opt_oi_put_pct: 44.38
opt_vol24h_calls_btc: 45664.83
opt_vol24h_puts_btc: 40832.72
opt_vol24h_call_pct: 52.79
opt_strike_mayor_oi: "Deribit BTC-25DEC26-40000-P"
opt_strike_mayor_oi_btc: 8307.5
opt_strike_mayor_vol: "Deribit BTC-1JAN27-42000-P"
opt_strike_mayor_vol_btc: 1665.7
eq_spy_precio: 726.96
eq_spy_pct: 1.15
eq_qqq_precio: 677.33
eq_qqq_pct: 1.53
eq_dia_precio: 495.36
eq_dia_pct: 1.04
eq_iwm_precio: 266.73
eq_iwm_pct: 0.71
eq_market_sentiment: High
eq_breadth_up: 7889
eq_breadth_down: 3853
eq_breadth_ratio: 2.047
eq_total_cap: 96100000000000
eq_total_volume: 892600000000
eq_nvda_pct: 2.53
eq_nvda_afterhours_pct: -0.28
eq_mu_pct: -6.23
eq_sndk_pct: null
eq_googl_pct: 0.91
anomalias:
  - "E5: SNDK, MSTR, COIN, CRCL, BMNR, IREN y CRWV no figuran en la tabla de E5 (es el top 50 por market cap). eq_sndk_pct = null. Sus proxies tokenizados si estan en A1/A5 (SNDK perp -1,57%)."
  - "E2: la pagina rotula la unidad de la tabla legacy solo como 'Unit', sin el '5BTC' que declaraba en corridas anteriores. cot_unidad se registra tal como lo declara la pagina."
  - "MU: E5 (accion real, cierre regular) -6,23% contra A1/A5 (perp tokenizado 24/7) -1,41% / -1,56%. Instrumentos y sesiones distintos; las cifras no son intercambiables."
  - "etf_aum_por_fondo: BETE, BITW y MSBT muestran '-' en la columna AUM de E1, van null y no entran en etf_aum_total."
# schema 3 -> 4: entra el documento nuevo `doc: institucional` con todos sus campos
# `etf_*` ampliados, `cot_*`, `bal_*`, `opt_*` y `eq_*`; en orderflow entran
# `muro_cercano_bid_*` y `muro_cercano_ask_*` y `muro_ask_mayor_precio` pasa a
# `null` cuando el muro esta a mas de 10% del precio; los campos `etf_*` que ya
# estaban en `doc: mercado` se mantienen sin cambios para no romper la serie, y
# los nuevos viven solo en `doc: institucional`.
---

# CoinGlass — Institucional y renta variable (Bloque E) · 2026-12-18

- **Fecha:** 2026-12-18 · **Hora local del sitio:** 18:48–18:50 (UTC-3) · **Ventana UTC:** 2026-12-18T21:48:13Z / 2026-12-18T21:50:02Z
- **Método:** extracción por JavaScript sobre el DOM, viewport 1600×1200. E4 (Options) no tiene ninguna `<table>`: se leyó con `__txt`. Sesión activa en las cinco páginas.
- **Anomalías:** 4 (ver frontmatter).
- **La renta variable de EE. UU. cerró antes de esta corrida.** El cierre de Nueva York (16:00 ET = 21:00 UTC) fue 50 minutos antes de la lectura de E5: **la columna Price es el cierre y la columna After-Hours es el dato vivo.**

## Síntesis institucional

1. **El flujo ETF y el posicionamiento CME cuentan la misma historia: el dinero regulado está corto o afuera.** Último día publicado (2026-12-17): **−89,40 M USD / −2,03 K BTC**, séptimo día negativo de los últimos diez. Y en CME, los **Leveraged funds están netos cortos en 2.689 contratos** (5.583 largos contra 8.272 cortos) según el reporte del 2026-12-14.
2. **El contrapeso es el Asset Manager: neto largo en 2.224 contratos** (3.943 contra 1.719), y **agregó** en la semana (+583 largos contra +296 cortos). El dinero "real money" sigue del lado largo mientras el apalancado está corto. Es la estructura clásica de un piso en construcción, no una confirmación.
3. **Fecha del COT sin cambio respecto del reporte anterior conocido:** el dato es del **2026-12-14** y el reporte de la CFTC es semanal (dato del martes, publicado el viernes siguiente), así que **repetir la fecha no es anomalía**.
4. **La reserva en exchanges subió fuerte y el culpable es Coinbase.** Total **2.632.816 BTC**, **+36.187 en 24 h** — y Coinbase Pro aporta **+35.888 de esos 36.187**, el 99%. En 30 días Coinbase está **−70.849**, así que el movimiento de hoy es un reingreso dentro de una tendencia de salida mensual.
5. **Coinbase es custodia de los ETF estadounidenses:** su balance de E3 y su premium de A7 (−0,10%, racha negativa de 86 días) se leen junto al flujo de E1. Un ingreso de 35,9 K BTC a Coinbase con flujo ETF negativo **no es contradicción**: es la mecánica de redención.
6. **Las opciones están levemente inclinadas a calls en OI pero el volumen del día está en puts.** OI: 55,62% calls (358.289,52 BTC) contra 44,38% puts (285.857,88 BTC). Volumen 24 h: 52,79% calls — pero **los cuatro strikes más negociados del día son puts** (42.000, 37.000, 43.500 y 40.000 de vencimientos enero y diciembre). El OI más grande del tablero es el **put 40.000 del 25DEC26** con 8.307,5 BTC.
7. **La renta variable cerró en verde con amplitud fuerte:** SPY +1,15%, QQQ +1,53%, DIA +1,04%, IWM +0,71%; **7.889 suben contra 3.853 bajan (ratio 2,05)**, Market Sentiment "High", Total Cap 96,10 T, volumen 892,60 B.
8. **El contraste del día es ése:** ETF en salida, Leveraged funds cortos, premium estadounidense negativo desde septiembre — y un cierre de renta variable con amplitud 2 a 1 a favor. La demanda institucional por bitcoin está apagada aun con apetito de riesgo encendido en acciones.
9. **Advertencia de dato 1:** el verificador USD/BTC del flujo ETF cierra (89,40 M / 2,03 K = 44.039 contra BTC 45.587, **3,4%**, dentro de ±5%), así que **ambas cifras son citables**.
10. **Advertencia de dato 2:** MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen en ninguna tabla de esta corrida. Si el informe los necesita, hay que pedirlos a otra fuente.

## E1 · ETF Bitcoin spot

**URL:** `https://www.coinglass.com/etf/bitcoin` · **Captura:** 2026-12-18T21:48:13Z

### Panel de cabecera

| Métrica | USD | BTC | Last update (sitio, UTC-3) | UTC |
|---|---|---|---|---|
| Total Net Inflow | **+$49,51B** | **+591,74K BTC** | Dec 18, 2:05 AM | 2026-12-18T05:05Z |
| Daily Total Net Inflow | **−$89,40M** | **−2,03K BTC** | Dec 18, 2:05 AM | 2026-12-18T05:05Z |
| Daily Trading Volume | **$2,30B** | — | Dec 18, 2:05 AM | 2026-12-18T05:05Z |
| Total Net Assets | **$66,44B** | — | Dec 18, 2:05 AM | 2026-12-18T05:05Z |

**Verificación USD vs BTC (obligatoria):** |−89,40 M / −2,03 K| = **44.039,4** contra BTC 45.586,7 de la corrida → **3,4%**, dentro de ±5% ✓. `etf_precio_implicito` = 44.039,4. Ambas cifras son citables.

**Verificación cruzada con A1:** el último día publicado es el **2026-12-17** con **−2,03 K BTC** en las dos páginas ✓. No hay desfase de actualización entre A1 y E1 en esta corrida.

### Tabla de flujos por fondo (verificación cruzada con A1)

Idéntica a la transcripta en `coinglass-mercado_2026-12-18.md` § A1 (mismas 10 filas diarias + fila acumulada fusionada "2026-12-03 2024-01-11" + Total). Update Time: Dec 18, 2026 - 2:05 AM (UTC-3) → 2026-12-18T05:05Z. **Fila del 2026-12-18: no existe** → `etf_fila_hoy_publicada: false` (campo en `doc: mercado`).

### Tabla por ETF (T4 — las 20 filas)

| # | Ticker | ETF Name | Price | Price Change | Volume USD | Volume (acciones) | Turnover Rate | Shares Outstanding | AUM | Market Cap | Expense Ratio |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | IBIT (BTC) | iShares Bitcoin Trust | $25,82 | −0,23 −0,88% | $1,38B | 53,71M | 4,240% | 1,26B | **$33,17B** | $32,49B | 0,25% |
| 2 | FBTC (BTC) | Fidelity Wise Origin Bitcoin Fund | $39,67 | −0,36 −0,90% | $259,43M | 6,58M | 3,236% | 202,10M | **$14,92B** | $8,02B | 0,25% |
| 3 | GBTC (BTC) | Grayscale Bitcoin Trust ETF | $35,15 | −0,35 −0,99% | $81,92M | 2,35M | 1,530% | 152,33M | **$5,40B** | $5,35B | **1,50%** |
| 4 | BTC | Grayscale Bitcoin Mini Trust ETF | $20,17 | −0,2 −0,98% | $51,63M | 2,57M | 1,800% | 142,23M | $5,42B | $2,87B | 0,15% |
| 5 | BITB (BTC) | Bitwise Bitcoin ETF | $24,78 | −0,2 −0,80% | $59,55M | 2,42M | 3,552% | 67,65M | $2,53B | $1,68B | 0,20% |
| 6 | TBIT (BTC) | 21Shares Bitcoin ETF | $15,115 | −0,145 −0,95% | $10,96M | 729,74K | 0,885% | 81,96M | $1,25B | $1,24B | 0,21% |
| 7 | BITO (BTC) | ProShares Bitcoin ETF | $12,1 | −0,11 −0,90% | $101,64M | 8,45M | 5,287% | 158,89M | $1,62B | $1,92B | — |
| 8 | HODL (BTC) | VanEck Bitcoin ETF | $12,9 | −0,11 −0,85% | $13,28M | 1,04M | 2,076% | 49,61M | $644,93M | $639,97M | 0,00% |
| 9 | BRRR (BTC) | Coinshares Bitcoin ETF | $12,8422 | −0,1278 −0,99% | $866,83K | 67,87K | 0,335% | 20,16M | $472,12M | $258,88M | 0,25% |
| 10 | BTCO (BTC) | Invesco Galaxy Bitcoin ETF | $45,35 | −0,41 −0,90% | $1,71M | 37,89K | 0,728% | 5,19M | $421,78M | $235,37M | 0,39% |
| 11 | EZBC (BTC) | Franklin Bitcoin ETF | $26,37 | −0,21 −0,79% | $7,45M | 283,53K | 2,895% | 9,76M | $366,14M | $257,33M | 0,19% |
| 12 | BTCW (BTC) | WisdomTree Bitcoin Fund | $48,1135 | −0,4965 −1,02% | $938,05K | 19,72K | 0,980% | 1,99M | $167,76M | $95,75M | 0,30% |
| 13 | BITS (BTC) | Global X Blockchain & Bitcoin Strategy ETF | $36,5766 | +0,7049 +1,97% | $43,66K | 1,21K | 0,286% | 417,12K | $22,84M | $15,26M | — |
| 14 | BITC (BTC) | Bitwise Trendwise Bitcoin and Treasuries Rotation Strategy ETF | $37,775 | −0,065 −0,17% | $42,05K | 1,11K | 0,349% | 319,36K | $4,55M | $12,06M | — |
| 15 | BTF (BTC, ETH) | CoinShares Bitcoin and Ether ETF | $22,1 | +0,1326 +0,60% | $132,56K | 6,00K | 0,833% | 720,00K | $16,24M | $15,91M | — |
| 16 | BETH (BTC, ETH) | ProShares Bitcoin & Ether Market Cap Weight ETF | $25,1843 | −0,1972 −0,78% | $66,88K | 2,68K | 1,265% | 210,01K | $16,35M | $5,29M | — |
| 17 | DEFI (BTC) | Hashdex Commodities Trust | $72,7656 | +0 +0,00% | $268,45K | 3,69K | 3,074% | 120,00K | $5,00M | $8,73M | — |
| 18 | BETE (BTC, ETH) | ProShares Bitcoin & Ether Equal Weight ETF | $22,5401 | −0,0441 −0,20% | $4,18K | 189,00 | 0,084% | 220,00K | **—** | $4,96M | — |
| 19 | BITW (BTC) | Bitwise 10 Crypto Index ETF | $29,94 | −0,23 −0,76% | $2,36M | 78,69K | 0,527% | 14,92M | **—** | $446,76M | — |
| 20 | MSBT | Morgan Stanley Bitcoin Trust | $13,09 | −0,1 −0,76% | $23,45M | 1,80M | — | — | **—** | — | — |

**Derivado `etf_aum_total` = $66.447.710.000.** Suma del AUM de las 17 filas con cifra publicada (BETE, BITW y MSBT van `null`). **Verificación contra Total Net Assets declarado ($66,44 B): diferencia 0,01%** ✓ — la suma reconstruye el total del panel, lo que confirma que las tres filas sin AUM no aportan masa material.

## E2 · CME · COT de la CFTC

**URL:** `https://www.coinglass.com/pro/cme/cftc` · **Captura:** 2026-12-18T21:48:47Z

**Price Information (fecha del reporte): 2026-12-14.** El reporte es **semanal** (dato del martes, publicado el viernes siguiente): que la misma fecha se repita varios días seguidos **no es anomalía**. **Open Interest declarado: 18.931 contratos · Change in Open Interest: −42 · Total Traders: 120.** Unidad: la página rotula solo "Unit", sin declarar el "5BTC" de corridas anteriores.

### T1 · Legacy

| Fila | Non-Comm Long | Non-Comm Short | Spreads | Comm Long | Comm Short | OI Long | OI Short | Non-Rep Long | Non-Rep Short |
|---|---|---|---|---|---|---|---|---|---|
| **Unit** (OI: 18.931) | **13.266** | **13.030** | **3.814** | **1.045** | **986** | 18.125 | 17.830 | **806** | **1.101** |
| **Change** (ΔOI: −42) | +862 | +400 | +162 | −955 | −519 | +69 | +43 | −111 | −85 |
| **% del OI por categoría** | 70,1% | 68,8% | 20,1% | 5,5% | 5,2% | 95,7% | 94,2% | 4,3% | 5,8% |
| **Nº de traders** (total 120) | 45 | 67 | 25 | 2 | 7 | 59 | 88 | — | — |

**Verificación aritmética:** longs 13.266 + 1.045 + 806 = 15.117; + spreads 3.814 = **18.931** = OI declarado ✓. Shorts 13.030 + 986 + 1.101 = 15.117; + 3.814 = **18.931** ✓.

### T2 · Disaggregated

| Fila | Dealer L | Dealer S | Dealer Spr | AsstMgr L | AsstMgr S | AsstMgr Spr | LevFunds L | LevFunds S | LevFunds Spr | OtherRep L | OtherRep S | OtherRep Spr | OI Long | OI Short | Non-Rep L | Non-Rep S |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Unit** | **4.438** | **2.089** | 1.051 | **3.943** | **1.719** | 825 | **5.583** | **8.272** | 2.122 | **160** | **1.749** | 3 | 18.125 | 17.830 | **806** | **1.101** |
| **Change** | −180 | +7 | +142 | +583 | +296 | −815 | −82 | −81 | +342 | +79 | +152 | 0 | +69 | +43 | −111 | −85 |

**Verificación aritmética:** longs de los cuatro grupos 4.438 + 3.943 + 5.583 + 160 = 14.124; + non-reportable 806 = 14.930; + spreads (1.051 + 825 + 2.122 + 3 = 4.001) = **18.931** ✓. Shorts 2.089 + 1.719 + 8.272 + 1.749 = 13.829; + 1.101 = 14.930; + 4.001 = **18.931** ✓.

### Derivados

- **`cot_levfunds_neto` = 5.583 − 8.272 = −2.689.** Negativo: **los fondos apalancados están netos cortos en CME**.
- **`cot_assetmgr_neto` = 3.943 − 1.719 = +2.224.** Es el lado "institucional largo" del mercado regulado, y **creció** en la semana.

**Registro de las tres lecturas del OI de CME** (sin comparación numérica entre contratos y USD, por método): A1 panel **$4,32 B** (−13,30%) · A3 fila "CME Institutional" **$4,31 B** / 94,67 K BTC (−12,59% en 24 h) · E2 reporte **18.931 contratos** al 2026-12-14.

## E3 · Reserva en exchanges

**URL:** `https://www.coinglass.com/Balance` · **Captura:** 2026-12-18T21:49:19Z

| # | Exchange | Balance (BTC) | 24h Change | 7d Change | 30d Change |
|---|---|---|---|---|---|
| 1 | **Coinbase Pro** | **795.397,50** | **+35.887,74** | +264,85 | **−70.849,15** |
| 2 | Binance | 702.967,81 | −114,59 | +32.445,77 | +31.628,12 |
| 3 | Bitfinex | 438.266,76 | −139,11 | +809,71 | +8.094,40 |
| 4 | Kraken | 224.407,64 | −596,42 | −884,07 | +68.486,39 |
| 5 | OKX | 190.669,92 | +1.207,00 | +7.303,62 | +21.108,47 |
| 6 | Gemini | 78.296,19 | +118,08 | +46,04 | −5.001,67 |
| 7 | Bybit | 77.803,11 | −157,13 | +2.704,91 | +5.896,12 |
| 8 | Bitget | 34.343,04 | 0,00 | 0,00 | 0,00 |
| 9 | bitFlyer | 32.870,11 | −8,13 | −21.354,63 | −21.165,73 |
| 10 | Gate | 28.254,95 | +18,20 | +1.116,14 | +3.563,95 |
| *(11)* | KuCoin | 8.044,19 | 0 | −911,82 | −536,20 |
| *(12)* | Bithumb | 7.391,94 | −29,49 | −289,98 | −1.215,54 |
| *(13)* | Coinone | 6.780,24 | 0,00 | +9,83 | +210,77 |
| *(14)* | Bitstamp | 4.793,02 | −0,54 | −23,50 | +488,04 |
| *(15)* | Poloniex | 2.529,89 | +1,30 | +0,34 | +4,08 |
| **16** | **Total (declarado)** | **2.632.816,30** | **+36.186,90** | **+21.237,21** | **+40.712,05** |

**Verificación cruzada con A1:** "Bitcoin Exchange Balance" de A1 declara **2,63 M BTC con +34,51 K** en 24 h; E3 declara **2.632.816,30 con +36.186,90**. Nivel ✓ (idéntico al redondeo de A1); cambio 24 h: 36.187 contra 34.510 = **4,6% de diferencia, dentro de ±5%** ✓ (ambas páginas se actualizan en momentos distintos).

**Observación:** Coinbase aporta **+35.888 de los +36.187 BTC** del total de 24 h (99,2%). Su saldo de 30 días sigue en **−70.849**.

## E4 · Opciones

**URL:** `https://www.coinglass.com/options` · **Captura:** 2026-12-18T21:49:41Z

**La página sirve 0 tablas**: leída con `__txt`. El sitio usa el carácter de dos puntos ancho `：` en "Options Open Interest：Call vs Put".

### Call vs Put

| Métrica | Calls | Puts | Reparto |
|---|---|---|---|
| **Open Interest** | **358.289,52 BTC** | **285.857,88 BTC** | **55,62% / 44,38%** |
| **Volumen 24 h** | **45.664,83 BTC** | **40.832,72 BTC** | **52,79% / 47,21%** |

**Verificación:** OI total 358.289,52 + 285.857,88 = 644.147,40 BTC; 358.289,52 / 644.147,40 = **55,62%** ✓. Volumen total 86.497,55 BTC; 45.664,83 / 86.497,55 = **52,79%** ✓.

### Open Interest Rank (top 8 por OI)

| Par | Open Interest |
|---|---|
| **Deribit BTC-25DEC26-40000-P** | **8.307,5 BTC** |
| Deribit BTC-25DEC26-80000-C | 8.259,4 BTC |
| Deribit BTC-25DEC26-35000-P | 7.695,3 BTC |
| Deribit BTC-24SEP27-48000-P | 6.849,3 BTC |
| Deribit BTC-25DEC26-60000-C | 6.489,7 BTC |
| Deribit BTC-24SEP27-70000-C | 6.408,9 BTC |
| Deribit BTC-25DEC26-45000-P | 6.403,3 BTC |
| Deribit BTC-25DEC26-100000-C | 6.340,1 BTC |

### Volume Rank 24 h (top 8)

| Par | Volumen |
|---|---|
| **Deribit BTC-1JAN27-42000-P** | **1.665,7 BTC** |
| OKX BTC-USD-261221-46500-C | 1.265,76 BTC |
| Deribit BTC-1JAN27-37000-P | 1.075,2 BTC |
| Deribit BTC-19DEC26-43500-P | 996,3 BTC |
| Deribit BTC-29JAN27-40000-P | 988,2 BTC |
| OKX BTC-USD-261221-47000-C | 893,76 BTC |
| Binance BTC-261219-47000-C | 835,84 BTC |
| Deribit BTC-25DEC26-40000-P | 800,2 BTC |

Los cuatro pares más negociados del día son puts (42.000 y 37.000 del 1JAN27, 43.500 del 19DEC26, 40.000 del 29JAN27); los calls más activos están en 46.500–47.000, apenas por encima del precio.

## E5 · Renta variable EE. UU.

**URL:** `https://www.coinglass.com/stocks` · **Captura:** 2026-12-18T21:50:02Z

**El mercado ya cerró:** el cierre de Nueva York fue a las 21:00 UTC y esta lectura es de las 21:50 UTC. **La columna Price es el cierre del 2026-12-18 y la columna After-Hours es el dato vivo.**

### Índices y panel de cabecera

| Índice | Nombre | Precio | Cambio | % |
|---|---|---|---|---|
| **SPY** | SPDR S&P 500 ETF Trust | **726,96** | +8,25 | **+1,15%** |
| **QQQ** | Invesco QQQ Trust, Series 1 | **677,33** | +10,18 | **+1,53%** |
| **DIA** | SPDR Dow Jones Industrial Average ETF Trust | **495,36** | +5,11 | **+1,04%** |
| **IWM** | iShares Russell 2000 Index Fund | **266,73** | +1,89 | **+0,71%** |

| Panel | Valor |
|---|---|
| Market Sentiment | **High** |
| Up/Down (amplitud) | **7.889 / 3.853** → ratio **2,047** |
| Total Cap | **$96,10T** |
| Total Volume | **$892,60B** |

**Top Gainers del sitio:** COOT +9.635,40% · RUBI +8.117,39% · ZNB +775,71% · JUNS +216,68% · BGLC. (Microcaps; se transcriben como viene el panel, no son citables como señal de mercado.)

### Tabla por acción (primeras 20 filas, top por market cap)

| # | Ticker | Nombre | Price | (%) | After-Hours | (%) | Perpetual | (%) | Trading Value | Volume | Rel. Vol | Market Cap | P/E (TTM) | Sector |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | AAPL | Apple Inc. | 337,6 | +2,70% | 337,53 | −0,02% | 338,08 | +2,84% | 18,65B | 55,53M | 1,13 | $4,91T | 36,63 | Electronic Technology |
| 2 | GOOGL | Alphabet Inc. | 282,475 | **+0,91%** | 282,79 | +0,11% | 283,31 | +1,47% | 6,43B | 22,88M | 0,67 | $3,47T | 14,61 | Technology Services |
| 3 | **NVDA** | NVIDIA Corporation | **141,26** | **+2,53%** | **140,87** | **−0,28%** | 141,00 | +3,03% | 30,13B | 218,38M | 0,73 | $3,39T | 14,8 | Electronic Technology |
| 4 | MSFT | Microsoft Corporation | 452,22 | +2,96% | 451,65 | −0,13% | 452,28 | +2,50% | 9,54B | 21,24M | 0,70 | $3,36T | 22,94 | Technology Services |
| 5 | AMZN | Amazon.com, Inc. | 264,43 | +1,93% | 264,732 | +0,11% | 265,22 | +2,07% | 9,54B | 36,10M | 0,86 | $2,86T | 20,97 | Retail Trade |
| 6 | SPCX | Space Exploration Technologies Corp | 153,96 | +1,02% | 154,44 | +0,31% | 154,59 | +1,97% | 19,41B | 127,80M | 1,10 | $2,09T | — | Communications |
| 7 | ANT | Anthropic, PBC Class A | 154,975 | +12,71% | 155,7 | +0,47% | 155,54 | +13,11% | 25,14B | 172,24M | 1,18 | $2,07T | — | Technology Services |
| 8 | AVGO | Broadcom Inc. | 391,19 | +0,55% | 389,99 | −0,31% | 390,31 | +0,85% | 10,10B | 25,95M | 0,67 | $1,87T | 41,78 | Electronic Technology |
| 9 | TSM | Taiwan Semiconductor | 355,06 | −0,56% | 354,94 | −0,03% | 355,51 | +1,34% | 3,20B | 9,02M | 0,69 | $1,84T | — | Electronic Technology |
| 10 | META | Meta Platforms, Inc. | 712,69 | +1,26% | 713,13 | +0,06% | 714,17 | +1,98% | 6,30B | 8,83M | 0,61 | $1,82T | 24 | Technology Services |
| 11 | TSLA | Tesla, Inc. | 392,905 | +4,49% | 393 | +0,02% | 393,56 | +4,64% | 13,52B | 34,84M | 1,25 | $1,55T | 413,63 | Consumer Durables |
| 12 | BRK.A | Berkshire Hathaway Inc. | 863236,63 | +1,49% | 863499,09 | +0,03% | — | — | 154,20M | 179,00 | 0,95 | $1,22T | 15,83 | Finance |
| 13 | LLY | Eli Lilly and Company | 1315 | −0,75% | 1316,5 | +0,11% | 1318,92 | −0,95% | 4,04B | 3,08M | 1,04 | $1,17T | 43,53 | Health Technology |
| 14 | WMT | Walmart Inc. | 121,73 | +1,34% | 121,65 | −0,07% | 121,78 | +0,78% | 2,05B | 16,84M | 0,80 | $963,92B | 45,93 | Retail Trade |
| 15 | **SKHY** | SK hynix Inc. | **132,3** | **−3,30%** | **131,74** | **−0,42%** | 131,83 | −0,76% | 1,33B | 10,23M | 0,54 | $932,94B | — | Electronic Technology |
| 16 | **MU** | Micron Technology, Inc. | **806,27** | **−6,23%** | **803,9797** | **−0,28%** | 804,96 | −1,10% | 41,40B | 52,35M | 1,17 | $915,06B | 11,59 | Electronic Technology |
| 17 | AMD | Advanced Micro Devices, Inc. | 512,87 | +1,12% | 512,5 | −0,07% | 513,13 | +3,55% | 10,76B | 21,25M | 0,80 | $848,83B | 110,24 | Electronic Technology |
| 18 | JPM | JP Morgan Chase & Co. | 304,23 | +1,11% | 304,5 | +0,09% | 304,98 | +1,16% | 1,60B | 5,26M | 0,46 | $807,92B | 12,62 | Finance |
| 19 | V | Visa Inc. | 428,21 | +1,08% | 428,5 | +0,07% | 428,75 | +1,00% | 1,68B | 3,91M | 0,48 | $798,95B | 34,65 | Finance |
| 20 | XOM | ExxonMobil Holdings Corporation | 154,31 | +2,78% | 154,4 | +0,06% | 154,30 | +2,35% | 2,11B | 13,77M | 0,85 | $629,46B | 15,43 | Energy Minerals |

**Semis y tecnológicas relevantes más allá de las 20** (la tabla trajo 50 filas): INTC 58,86 +0,46% / AH −0,58% · ANET 226,2 +2,97% / AH −0,04% · TXN 299,96 +3,12% / AH −0,04% · ASML 1.435,12 +2,79% / AH −0,13% · CSCO 130,95 +4,58% / AH −0,15% · PANW 487,41 +4,60% / AH +0,43% · PLTR 204,31 +4,88% / AH +0,33% · CRWD 255,04 +5,78% / AH −0,11% · ORCL 120,46 +0,38% / AH +0,03% · IBM 276,58 +2,13% / AH +0,53%.

**No figuran en esta tabla:** SNDK, MSTR, COIN, CRCL, BMNR, IREN, CRWV (es el top 50 por market cap y quedan fuera). `eq_sndk_pct: null`. Sus proxies tokenizados sí están en A1 y A5.
