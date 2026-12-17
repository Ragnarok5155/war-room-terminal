---
schema: 4
doc: institucional
fecha: 2026-12-17
captura_utc_inicio: 2026-12-17T22:21:29
captura_utc_fin: 2026-12-17T22:23:03
btc_precio: 45864.7
viewport: 1600x1200
etf_total_net_inflow_usd: 49610000000
etf_total_net_inflow_btc: 593860
etf_flujo_diario_usd: -281600000
etf_flujo_diario_btc: -6360
etf_volumen_diario_usd: 2410000000
etf_net_assets_usd: 66210000000
etf_last_update_utc: 2026-12-17T16:35
etf_aum_total: 66186500000
etf_precio_implicito: 44276.7
etf_aum_por_fondo:
  IBIT: 33170000000
  FBTC: 14920000000
  BTC: 5420000000
  GBTC: 5160000000
  BITB: 2530000000
  BITO: 1620000000
  ARKB: 1260000000
  HODL: 613680000
  BRRR: 472120000
  BTCO: 421780000
  EZBC: 366140000
  BTCW: 167760000
  BITS: 22840000
  BETH: 16350000
  BTF: 16240000
  DEFI: 5000000
  BITC: 4550000
  BETE: null
  BITW: null
  MSBT: null
etf_ibit_precio: 26.05
etf_ibit_24h_pct: +5.21
etf_ibit_aum: 33170000000
etf_ibit_shares_outstanding: 1260000000
etf_ibit_turnover_pct: 5.090
etf_fbtc_aum: 14920000000
etf_gbtc_aum: 5160000000
etf_gbtc_expense_ratio: 1.50
cot_fecha_dato: 2026-12-14
cot_unidad: "contratos (5 BTC en la tabla disaggregated, rotulado 'Unit 5BTC')"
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
bal_total_btc: 2590000
bal_coinbase_btc: 759509.76
bal_coinbase_24h: +145.95
bal_coinbase_7d: -37802.61
bal_coinbase_30d: -106230.83
bal_binance_btc: 703481.57
bal_binance_24h: +8951.56
bal_binance_30d: +31731.08
bal_por_exchange:
  Coinbase Pro: 759509.76
  Binance: 703481.57
  Bitfinex: 438395.63
  Kraken: 225063.03
  OKX: 189610.64
  Gemini: 78163.65
  Bybit: 78079.17
  Bitget: 34343.04
  bitFlyer: 32874.85
  Gate: 28163.25
opt_oi_calls_btc: 378610.96
opt_oi_puts_btc: 307835.73
opt_oi_call_pct: 55.16
opt_oi_put_pct: 44.84
opt_vol24h_calls_btc: 54202.91
opt_vol24h_puts_btc: 40191.77
opt_vol24h_call_pct: 57.42
opt_strike_mayor_oi: "Deribit BTC-25DEC26-40000-P"
opt_strike_mayor_oi_btc: 8443.1
opt_strike_mayor_vol: "OKX BTC-USD-261219-47000-C"
opt_strike_mayor_vol_btc: 1896.75
eq_spy_precio: 717.11
eq_spy_pct: +3.30
eq_qqq_precio: 663.60
eq_qqq_pct: +4.46
eq_dia_precio: 490.30
eq_dia_pct: +2.25
eq_iwm_precio: 264.55
eq_iwm_pct: +2.47
eq_market_sentiment: "High"
eq_breadth_up: 9018
eq_breadth_down: 2742
eq_breadth_ratio: 3.29
eq_total_cap: 94750000000000
eq_total_volume: 862160000000
eq_nvda_pct: +11.85
eq_nvda_afterhours_pct: -1.89
eq_mu_pct: +7.56
eq_sndk_pct: null
eq_googl_pct: +5.20
anomalias:
  - "eq_sndk_pct va null: SNDK no aparece en las 20 primeras filas de la tabla de acciones de E5. Su variacion 24h de perpetuo (+0.40%) esta en A1, pero no es la misma magnitud que el cierre de la accion y no se mezcla."
  - "E5 'Perpetual' vs 'Price': la columna Perpetual de la tabla de acciones cotiza por debajo del cierre en los semis (NVDA +9.34% contra +11.85%, MU +0.02% contra +7.56%), coherente con el after-hours negativo. No es divergencia de dato: son dos instrumentos distintos medidos a la misma hora. Se registran los tres."
# schema 3 -> 4: entra el documento nuevo `doc: institucional` con todos sus campos `etf_*` ampliados, `cot_*`, `bal_*`, `opt_*` y `eq_*`; en orderflow entran `muro_cercano_bid_*` y `muro_cercano_ask_*` y `muro_ask_mayor_precio` pasa a `null` cuando el muro está a más de 10% del precio; los campos `etf_*` que ya estaban en `doc: mercado` se mantienen sin cambios para no romper la serie, y los nuevos viven solo en `doc: institucional`. Los cambios de schema 2 -> 3 siguen siendo válidos y se mantienen documentados en el historial del proyecto.
---

# CoinGlass · Institucional y renta variable · 2026-12-17

- Fecha (America/New_York al inicio de la captura): 2026-12-17
- Hora local del sitio (UTC-3): 19:21 – 19:23
- Ventana UTC: 2026-12-17T22:21:29 / 2026-12-17T22:23:03
- Método: extracción por JavaScript sobre el DOM, viewport 1600x1200, sesión verificada activa. **Bloque E estrenado en esta corrida (schema 4).**
- Anomalías: 2 (ver frontmatter).
- **La renta variable de EE. UU. ya cerró a esta hora:** en E5 la columna *Price* es el cierre y la columna *After-Hours* es el dato vivo.

## Síntesis institucional

- Los dos lados del dinero regulado están enfrentados: **Leveraged funds netos cortos en 2.689 contratos** en CME contra **Asset Manager netos largos en 2.224**, con dato del **2026-12-14**. El apalancamiento especulativo apuesta a la baja; el dinero largo plazo sostiene.
- El flujo ETF confirma el drenaje: **−281,60 M USD (−6.360 BTC)** el último día publicado, con un AUM de **66,21 B** y apenas **2,41 B** de volumen diario. El complejo sigue con +49,61 B netos acumulados, así que es drenaje marginal, no reversión del stock.
- Pero las acciones de los ETF subieron fuerte hoy: **IBIT +5,21% (26,05)**, FBTC +5,20%, GBTC +5,25%, todas siguiendo el rebote del subyacente. Precio arriba con flujo abajo: suben por marca a mercado, no por creación de unidades.
- La concentración es extrema: IBIT solo tiene **33,17 B de AUM, el 50,1% del complejo**, y FBTC otros 14,92 B. Entre los dos, el 72,6%.
- La reserva de BTC en exchanges cuenta la historia de la custodia estadounidense: **Coinbase Pro −37.803 BTC en 7 días y −106.231 en 30 días**, mientras **Binance suma +31.731 en 30 días**. El BTC se está yendo del venue que custodia los ETF hacia el offshore. En 24 h, sin embargo, Coinbase quedó casi plano (+146).
- Las opciones están inclinadas a calls: **55,16% del OI** (378.611 BTC calls contra 307.836 puts) y **57,42% del volumen 24 h**. Pero los strikes con más OI son puts de cobertura baja (40.000-P y 35.000-P a diciembre), así que el sesgo de calls convive con seguro comprado abajo.
- Renta variable: día de risk-on amplio y limpio, **SPY +3,30%, QQQ +4,46%**, amplitud de **9.018 contra 2.742** (ratio 3,29) y Market Sentiment "High". Los semis lideraron (NVDA +11,85%, AMD +11,51%, AVGO +7,85%, MU +7,56%).
- El after-hours matiza todo: **NVDA −1,89%, MU −5,96%, AMD −2,27%, TSM −2,20%**. El mercado devolvió parte del cierre, y los perpetuos de CoinGlass ya cotizan esos niveles más bajos.
- Lectura conjunta: cripto subió hoy de la mano del Nasdaq, no de su propia demanda. Los tres indicadores de dinero estadounidense —flujo ETF, balance de Coinbase y Leveraged funds en CME— apuntan en la dirección contraria al precio.

## E1 · ETF Bitcoin spot

- URL: https://www.coinglass.com/etf/bitcoin
- Captura: 2026-12-17T22:21:29 UTC

**Panel de flujos** (todos con "Last update: Dec 17, 8:35 AM" hora del sitio, UTC-3 = **2026-12-17T16:35 UTC** para los cuatro; la tabla declara "Update Time: Dec 17, 2026 - 7:21 PM" = 2026-12-17T22:21 UTC):

| Métrica | Valor |
|---|---|
| Total Net Inflow | **+$49,61 B** · +593,86 K BTC |
| Daily Total Net Inflow | **−$281,60 M** · −6,36 K BTC |
| Daily Trading Volume | **$2,41 B** |
| Total Net Assets | **$66,21 B** |

**Verificación USD vs BTC:** |281,60 M / 6,36 K| = **44.276,7** contra BTC 45.864,7 de la corrida → **3,5% de diferencia, dentro de ±5% ✓**. El precio implícito es menor porque el flujo se valúa al precio del día del flujo (2026-12-16), más bajo que el de hoy.

**Verificación AUM:** la suma del AUM de las 20 filas (las que lo declaran) da **$66,19 B** contra los $66,21 B de Total Net Assets → 0,03% ✓.

### Tabla por ETF (20 filas completas)

| # | Ticker | Nombre | Precio | Cambio | Volumen USD | Volumen (acciones) | Turnover | Shares Outstanding | AUM | Market Cap | Expense Ratio |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | IBIT | iShares Bitcoin Trust | $26.05 | +1.29 +5.21% | $1.67B | 64.31M | 5.090% | 1.26B | $33.17B | $32.78B | 0.25% |
| 2 | FBTC | Fidelity Wise Origin Bitcoin Fund | $40.03 | +1.98 +5.20% | $245.05M | 6.15M | 3.029% | 202.10M | $14.92B | $8.09B | 0.25% |
| 3 | GBTC | Grayscale Bitcoin Trust ETF | $35.5 | +1.77 +5.25% | $83.75M | 2.38M | 1.542% | 153.01M | $5.16B | $5.43B | 1.50% |
| 4 | BTC | Grayscale Bitcoin Mini Trust ETF | $20.37 | +1.02 +5.27% | $58.00M | 2.86M | 2.002% | 142.23M | $5.42B | $2.90B | 0.15% |
| 5 | BITB | Bitwise Bitcoin ETF | $24.98 | +1.23 +5.18% | $55.33M | 2.23M | 3.274% | 67.65M | $2.53B | $1.69B | 0.20% |
| 6 | ARKB | ARK 21Shares Bitcoin ETF | $15.4 | +0 +0.00% | $0 | 0 | - | 81.96M | $1.26B | $1.26B | 0.21% |
| 7 | BITO | ProShares Bitcoin ETF | $12.21 | +0.61 +5.26% | $104.26M | 8.58M | 5.374% | 158.89M | $1.62B | $1.94B | - |
| 8 | HODL | VanEck Bitcoin ETF | $13.01 | +0.64 +5.17% | $14.29M | 1.10M | 2.214% | 49.61M | $613.68M | $645.43M | 0.00% |
| 9 | BRRR | Coinshares Bitcoin ETF | $12.97 | +0.64 +5.19% | $1.46M | 113.20K | 0.560% | 20.16M | $472.12M | $261.46M | 0.25% |
| 10 | BTCO | Invesco Galaxy Bitcoin ETF | $45.76 | +2.23 +5.12% | $2.19M | 48.16K | 0.924% | 5.19M | $421.78M | $237.49M | 0.39% |
| 11 | EZBC | Franklin Bitcoin ETF | $26.58 | +1.3 +5.14% | $5.93M | 223.84K | 2.286% | 9.76M | $366.14M | $259.38M | 0.19% |
| 12 | BTCW | WisdomTree Bitcoin Fund | $48.61 | +2.35 +5.08% | $602.87K | 12.54K | 0.623% | 1.99M | $167.76M | $96.73M | 0.30% |
| 13 | BITS | Global X Blockchain & Bitcoin Strategy ETF | $35.8717 | +2.2377 +6.65% | $39.18K | 1.10K | 0.262% | 417.12K | $22.84M | $14.96M | - |
| 14 | BITC | Bitwise Trendwise Bitcoin and Treasuries Rotation | $37.84 | +0.0801 +0.21% | $123.60K | 3.27K | 1.023% | 319.36K | $4.55M | $12.08M | - |
| 15 | BTF | CoinShares Bitcoin and Ether ETF | $22.1 | +0.1326 +0.60% | $132.56K | 6.00K | 0.833% | 720.00K | $16.24M | $15.91M | - |
| 16 | BETH | ProShares Bitcoin & Ether Market Cap Weight ETF | $25.3815 | +1.4403 +6.02% | $90.86K | 3.58K | 1.705% | 210.01K | $16.35M | $5.33M | - |
| 17 | DEFI | Hashdex Commodities Trust | $72.7656 | +0 +0.00% | $268.45K | 3.69K | 3.074% | 120.00K | $5.00M | $8.73M | - |
| 18 | BETE | ProShares Bitcoin & Ether Equal Weight ETF | $22.5842 | +1.6333 +7.80% | $25.54K | 1.14K | 0.514% | 220.00K | - | $4.97M | - |
| 19 | BITW | Bitwise 10 Crypto Index ETF | $30.17 | +1.74 +6.12% | $2.42M | 80.52K | 0.537% | 14.92M | - | $450.20M | - |
| 20 | MSBT | Morgan Stanley Bitcoin Trust | $13.19 | +0.64 +5.10% | $15.55M | 1.18M | - | - | - | - | - |

La tabla de flujos por fondo de esta página es idéntica a la de A1 (verificación cruzada ✓): último día publicado 2026-12-16, total −6,36 K BTC.

## E2 · CME · COT de la CFTC

- URL: https://www.coinglass.com/pro/cme/cftc
- Captura: 2026-12-17T22:21:57 UTC
- **Price Information: 2026-12-14** · Open Interest **18.931** · Change in Open Interest **−42** · Total Traders **120**
- El reporte es **semanal**: la misma fecha se repite varios días seguidos y eso no es anomalía. Primera corrida en que se captura, así que no hay fecha previa con la cual comparar.

### Tabla legacy

| | Non-Commercial Long | Non-Commercial Short | Non-Commercial Spreads | Commercial Long | Commercial Short | CME BTC OI Long | CME BTC OI Short | Non-Reportable Long | Non-Reportable Short |
|---|---|---|---|---|---|---|---|---|---|
| **Unit** | 13,266 | 13,030 | 3,814 | 1,045 | 986 | 18,125 | 17,830 | 806 | 1,101 |
| **Change** | +862 | +400 | +162 | -955 | -519 | +69 | +43 | -111 | -85 |
| **% del OI** | 70.1% | 68.8% | 20.1% | 5.5% | 5.2% | 95.7% | 94.2% | 4.3% | 5.8% |
| **Nº de traders** | 45 | 67 | 25 | 2 | 7 | 59 | 88 | - | - |

### Tabla disaggregated (Unit 5BTC)

| | Long | Short | Spreads |
|---|---|---|---|
| **DEALER** | 4,438 | 2,089 | 1,051 |
| **Asset Manager** | 3,943 | 1,719 | 825 |
| **Leveraged funds** | **5,583** | **8,272** | 2,122 |
| **OTHER REPORTABLE** | 160 | 1,749 | 3 |
| **CME BTC Open Interest** | 18,125 | 17,830 | - |
| **Non-Reportable** | 806 | 1,101 | - |
| **Change · DEALER** | -180 | +7 | +142 |
| **Change · Asset Manager** | +583 | +296 | -815 |
| **Change · Leveraged funds** | -82 | -81 | +342 |
| **Change · OTHER REPORTABLE** | +79 | +152 | 0 |
| **Change · CME BTC OI** | +69 | +43 | - |
| **Change · Non-Reportable** | -111 | -85 | - |

**Verificaciones aritméticas:**
- Legacy, lado largo: 13.266 + 1.045 + 806 = 15.117; + spreads 3.814 = **18.931 = OI declarado ✓**
- Legacy, lado corto: 13.030 + 986 + 1.101 = 15.117; + 3.814 = **18.931 ✓**
- Disaggregated, largo: 4.438 + 3.943 + 5.583 + 160 + 806 = 14.930; + spreads (1.051+825+2.122+3 = 4.001) = **18.931 ✓**
- Disaggregated, corto: 2.089 + 1.719 + 8.272 + 1.749 + 1.101 = 14.930; + 4.001 = **18.931 ✓**

**Derivados:** `cot_levfunds_neto` = 5.583 − 8.272 = **−2.689** (netos cortos) · `cot_assetmgr_neto` = 3.943 − 1.719 = **+2.224** (netos largos).

## E3 · Reserva en exchanges

- URL: https://www.coinglass.com/Balance
- Captura: 2026-12-17T22:22:22 UTC
- La página no declara un total propio; el agregado de referencia es el "Bitcoin Exchange Balance" de A1: **2,59 M BTC (−30,30 K)**.

| # | Exchange | Balance (BTC) | 24h | 7d | 30d |
|---|---|---|---|---|---|
| 1 | Coinbase Pro | 759,509.76 | +145.95 | **-37,802.61** | **-106,230.83** |
| 2 | Binance | 703,481.57 | +8,951.56 | +31,948.25 | +31,731.08 |
| 3 | Bitfinex | 438,395.63 | +84.06 | +862.47 | +8,512.88 |
| 4 | Kraken | 225,063.03 | +478.44 | +1,428.35 | +74,105.71 |
| 5 | OKX | 189,610.64 | +1,279.81 | +6,969.58 | +20,516.35 |
| 6 | Gemini | 78,163.65 | +16.20 | -222.40 | -5,086.53 |
| 7 | Bybit | 78,079.17 | +688.58 | +3,250.84 | +5,752.48 |
| 8 | Bitget | 34,343.04 | 0.00 | 0.00 | 0.00 |
| 9 | bitFlyer | 32,874.85 | -29.10 | -21,387.27 | -21,112.71 |
| 10 | Gate | 28,163.25 | +256.79 | +748.02 | +3,623.28 |
| 11 | KuCoin | 8,940.37 | 0 | +72.83 | +333.24 |
| 12 | Bithumb | 7,419.58 | -78.66 | -299.60 | -1,210.05 |

**Coinbase es la custodia de los ETF estadounidenses**, así que su balance se lee junto con el flujo de E1 y la premium de A7: salida de 106 K BTC en 30 días con flujo ETF negativo no es contradicción, es el mismo fenómeno visto de dos lados.

## E4 · Opciones

- URL: https://www.coinglass.com/options
- Captura: 2026-12-17T22:22:42 UTC
- La página no tiene `<table>`: se lee con `__txt`.

**Open Interest: Call vs Put** → **55,16% / 44,84%** · Calls **378.610,96 BTC** · Puts **307.835,73 BTC**
**Volumen 24h: Call vs Put** → **57,42% / 42,58%** · Calls **54.202,91 BTC** · Puts **40.191,77 BTC**

### Top 8 por Open Interest

| Par | Open Interest |
|---|---|
| Deribit BTC-25DEC26-40000-P | 8,443.1 BTC |
| Deribit BTC-25DEC26-80000-C | 8,249.2 BTC |
| Deribit BTC-25DEC26-35000-P | 7,696.8 BTC |
| Deribit BTC-24SEP27-48000-P | 6,849.3 BTC |
| Deribit BTC-25DEC26-60000-C | 6,509.7 BTC |
| Deribit BTC-25DEC26-45000-P | 6,487.1 BTC |
| Deribit BTC-24SEP27-70000-C | 6,408.8 BTC |
| Deribit BTC-25DEC26-60000-P | 6,352.2 BTC |

### Top 8 por volumen 24h

| Par | Volumen |
|---|---|
| OKX BTC-USD-261219-47000-C | 1,896.75 BTC |
| Deribit BTC_USDC-29JAN27-40000-P | 1,106.56 BTC |
| Deribit BTC-19DEC26-49000-C | 1,018.4 BTC |
| Deribit BTC-29JAN27-36000-P | 956.8 BTC |
| Deribit BTC-25DEC26-60000-P | 744.4 BTC |
| OKX BTC-USD-261218-50000-C | 704.99 BTC |
| Deribit BTC-25JUN27-30000-P | 702.5 BTC |
| Binance BTC-261218-44500-P | 700.21 BTC |

Este panel reemplaza al Options Open Interest de A1, cuyo cambio 24 h (+837,47%) es defecto del sitio.

## E5 · Renta variable EE. UU.

- URL: https://www.coinglass.com/stocks
- Captura: 2026-12-17T22:23:03 UTC
- **El mercado ya cerró:** *Price* es el cierre, *After-Hours* es el dato vivo, *Perpetual* es el perpetuo tokenizado que cotiza 24/7.

**Índices:** SPDR S&P 500 ETF Trust (SPY) **717,11 +22,99 +3,30%** · Invesco QQQ Trust (QQQ) **663,60 +28,52 +4,46%** · SPDR Dow Jones Industrial Average ETF Trust (DIA) **490,30 +10,80 +2,25%** · iShares Russell 2000 Index Fund (IWM) **264,55 +6,38 +2,47%**

**Mercado:** Market Sentiment **High** · Up/Down **9.018 / 2.742** (ratio **3,29**) · Total Cap **$94,75 T** · Total Volume **$862,16 B**

| # | Acción | Precio (cierre) | After-Hours | Perpetual | Trading Value | Volumen | Rel. Vol | Market cap | P/E (TTM) | Sector |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | AAPL Apple Inc. | 328.58 +0.62% | 329 +0.13% | 329.51 +0.56% | 13.56B | 41.33M | 0.92 | $4.77T | 36.39 | Electronic Technology |
| 2 | GOOGL Alphabet Inc. | 279.82 +5.20% | 277.75 -0.74% | 278.33 +4.09% | 6.66B | 23.98M | 0.74 | $3.44T | 13.89 | Technology Services |
| 3 | NVDA NVIDIA Corporation | 137.89 +11.85% | 135.28 -1.89% | 135.65 +9.34% | 39.35B | 290.07M | 1.06 | $3.31T | 13.25 | Electronic Technology |
| 4 | MSFT Microsoft Corporation | 439.35 +4.04% | 440.49 +0.26% | 441.13 +3.81% | 9.82B | 22.38M | 0.79 | $3.26T | 22.05 | Technology Services |
| 5 | AMZN Amazon.com, Inc. | 259.54 +3.70% | 259 -0.21% | 259.47 +3.33% | 7.71B | 29.85M | 0.76 | $2.81T | 20.23 | Retail Trade |
| 6 | SPCX Space Exploration Technologies | 152.4 +3.53% | 151.1514 -0.82% | 151.40 +2.48% | 14.51B | 96.33M | 0.85 | $2.07T | -- | Communications |
| 7 | AVGO Broadcom Inc. | 389 +7.85% | 383.85 -1.32% | 384.66 +5.26% | 11.30B | 29.57M | 0.84 | $1.86T | 38.74 | Electronic Technology |
| 8 | TSM Taiwan Semiconductor | 357.07 +7.10% | 349.2 -2.20% | 350.08 +4.13% | 4.39B | 12.42M | 0.87 | $1.85T | -- | Electronic Technology |
| 9 | ANT Anthropic, PBC Class A | 136.92 +4.20% | 137.38 +0.34% | 137.53 +3.76% | 15.75B | 116.40M | 0.74 | $1.83T | -- | Technology Services |
| 10 | META Meta Platforms, Inc. | 703.82 +3.82% | 699.56 -0.61% | 700.79 +2.88% | 9.47B | 13.45M | 1.01 | $1.80T | 23.12 | Technology Services |
| 11 | TSLA Tesla, Inc. | 375.8 +3.37% | 374.66 -0.30% | 375.29 +2.60% | 7.40B | 19.67M | 0.55 | $1.49T | 399.91 | Consumer Durables |
| 12 | BRK.A Berkshire Hathaway Inc. | 850570 +1.50% | 829999.95 +0.00% | -- | 134.87M | 160.00 | 0.88 | $1.20T | 15.59 | Finance |
| 13 | LLY Eli Lilly and Company | 1325 -0.46% | 1331.01 +0.45% | 1333.39 +0.05% | 2.50B | 1.89M | 0.64 | $1.18T | 43.73 | Health Technology |
| 14 | MU Micron Technology, Inc. | 862.4 +7.56% | 811 -5.96% | 812.56 +0.02% | 28.40B | 34.00M | 0.78 | $978.77B | 10.8 | Electronic Technology |
| 15 | SKHY SK hynix Inc. | 136.945 +6.70% | 132.12 -3.52% | 132.49 +2.41% | 1.45B | 10.81M | 0.61 | $965.70B | -- | Electronic Technology |
| 16 | WMT Walmart Inc. | 120.1 +0.56% | 121 +0.75% | 121.04 +1.28% | 1.66B | 13.90M | 0.68 | $951.01B | 45.67 | Retail Trade |
| 17 | AMD Advanced Micro Devices | 506.76 +11.51% | 495.24 -2.27% | 495.70 +8.03% | 11.94B | 24.16M | 0.95 | $838.72B | 98.78 | Electronic Technology |
| 18 | JPM JP Morgan Chase & Co. | 300.9 +3.04% | 301 +0.03% | 301.28 +2.70% | 1.86B | 6.23M | 0.55 | $799.07B | 12.25 | Finance |
| 19 | V Visa Inc. | 423.64 +1.12% | 424.41 +0.18% | 424.64 +1.24% | 1.77B | 4.18M | 0.53 | $790.43B | 34.27 | Finance |
| 20 | XOM ExxonMobil Holdings Corporation | 150.13 +2.20% | 150.58 +0.30% | 150.65 +2.64% | 1.32B | 8.79M | 0.56 | $612.41B | 15.09 | Energy Minerals |

Ninguna sección de este archivo recomienda operaciones, precios objetivo, entradas ni salidas.
