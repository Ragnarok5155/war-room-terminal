---
schema: 4
doc: mercado
fecha: 2026-12-17
captura_utc_inicio: 2026-12-17T22:10:44
captura_utc_fin: 2026-12-17T22:12:37
btc_precio: 45810.6
viewport: 1600x1200
btc_24h_pct: +4.10
btc_funding_pct: 0.0056
btc_dominance_pct: 54.38
fear_greed: 9
avg_rsi: 58.43
altcoin_season_index: 72
vol_futuros_24h: 190600000000
vol_spot_24h: 17080000000
vol_btc_futuros_24h: 68780000000
vol_btc_spot_24h: 5560000000
oi_total: 96026929737
oi_total_24h_pct: +4.66
oi_btc_total: 36120000000
oi_btc_24h_pct: -2.78
oi_venue_anomalo: null
oi_venue_anomalo_pct: null
options_oi: 37790000000
options_oi_24h_pct: null
long_short_global: "50.36/49.64"
coinbase_premium_pct: -0.14
coinbase_premium_30d_pct: -0.12
coinbase_premium_zscore: -1.4
coinbase_premium_percentil_1y: 7.95
coinbase_racha_negativa_dias: 85
etf_ultimo_dia: 2026-12-16
etf_flujo_ultimo_dia_btc: -6360
etf_fondo_mayor_salida: FBTC
etf_fondo_mayor_salida_btc: -3110
etf_dias_negativos_ultimos_10: 6
etf_fila_hoy_publicada: false
anomalias:
  - "Options Open Interest con cambio 24h de +837.47% (>±100%): defecto del sitio confirmado, persiste con sesion iniciada. options_oi_24h_pct=null, no citable. El dato bueno de opciones es E4 (archivo institucional)."
  - "A1 reporta el OI 24h de BTC en +1.20% y A3 (pagina dedicada) el total BTC en -2.78%: signos opuestos. Se toma A3 para el frontmatter y ninguno de los dos se cita como direccion del OI."
  - "La tabla ETF trae una fila fusionada con dos fechas en la misma celda ('2026-12-03 2024-01-11'): es la fila acumulada historica, no un dia. Quedan 9 dias diarios publicados, no 10; etf_dias_negativos_ultimos_10 se calcula sobre esos 9."
# schema 3 -> 4: entra el documento nuevo `doc: institucional` con todos sus campos `etf_*` ampliados, `cot_*`, `bal_*`, `opt_*` y `eq_*`; en orderflow entran `muro_cercano_bid_*` y `muro_cercano_ask_*` y `muro_ask_mayor_precio` pasa a `null` cuando el muro está a más de 10% del precio; los campos `etf_*` que ya estaban en `doc: mercado` se mantienen sin cambios para no romper la serie, y los nuevos viven solo en `doc: institucional`. Los cambios de schema 2 -> 3 siguen siendo válidos y se mantienen documentados en el historial del proyecto.
---

# CoinGlass · Mercado · 2026-12-17

- Fecha (America/New_York al inicio de la captura): 2026-12-17
- Hora local del sitio (UTC-3): 19:10 – 19:12
- Ventana UTC: 2026-12-17T22:10:44 / 2026-12-17T22:12:37
- Método: extracción por JavaScript sobre el DOM, viewport 1600x1200, **sesión de CoinGlass verificada activa antes de capturar** (Paso 1 del método v4). Sin captura de pantalla ni OCR.
- Anomalías: 3 (ver frontmatter).

## Para el War Room

- BTC cotiza 45.810,6 USD, +4,10% en 24 h: rebote dentro de un desplome mayor, con Fear & Greed en 9 y el 100% percentil de direcciones bajo el agua.
- ETF spot de BTC: último día **publicado** 2026-12-16 con **−6.360 BTC (−281,60 M USD)**; 6 de los 9 días diarios publicados son negativos y **FBTC** es el que más drena (−3.110 BTC). El AUM total del complejo es **66,21 B USD** y el volumen diario **2,41 B**. La fila de hoy figura sin publicar.
- Coinbase Premium en −0,14%, **percentil 7,95% de un año**, Z-score −1,4 y **85 días seguidos en negativo** desde el 2026-09-22: la demanda estadounidense sigue estructuralmente más floja que la offshore.
- Posicionamiento CME al **2026-12-14** (COT de la CFTC): **Leveraged funds netos cortos en 2.689 contratos** (5.583 largos contra 8.272 cortos) frente a **Asset Manager netos largos en 2.224** (3.943 contra 1.719). El dinero apalancado regulado está del lado corto; el institucional "real money", del largo.
- Dominancia de BTC 54,38% y Altcoin Season Index en 72 (NEUTRAL): el capital no rota a altcoins pese al rebote.
- Fear & Greed en 9 ("Extreme Fear"), un régimen que ocupa 447 días, el **13,89%** del registro histórico.
- Renta variable EE. UU. al cierre: **SPY +3,30% (717,11)**, **QQQ +4,46% (663,60)**, **DIA +2,25% (490,30)**, **IWM +2,47% (264,55)**, con amplitud **9.018 suben / 2.742 bajan** (ratio 3,29) y Market Sentiment "High". Fue un día de risk-on fuerte en acciones.
- Semis y acciones cripto al cierre, con su after-hours: **NVDA +11,85% (after-hours −1,89%)**, **AMD +11,51% (−2,27%)**, **AVGO +7,85% (−1,32%)**, **MU +7,56% (−5,96%)**, **SK hynix +6,70% (−3,52%)**, **SOXL +16,47%** y **SNDK +0,40%** (estos dos desde la tabla de OI de A1). El after-hours está devolviendo parte del movimiento en casi todos.
- MSTR, COIN, CRCL, BMNR, IREN y CRWV no figuran hoy ni en el top 20 por OI ni en las 20 primeras filas de la tabla de acciones.

## Síntesis de mercado

- El rebote de precio (+4,10% BTC, +10,07% ETH) coincide con un día de risk-on amplio en renta variable (QQQ +4,46%, semis de doble dígito): la correlación con el Nasdaq manda hoy, no una historia propia de cripto.
- Pero el flujo institucional no acompaña: ETF con salidas, Coinbase Premium en percentil 8 y 85 días negativos, y Leveraged funds netos cortos en CME. El rebote se apoya en beta de acciones, no en demanda estadounidense de BTC.
- El after-hours de los semis (NVDA −1,89%, MU −5,96%, AMD −2,27%) desinfla parte del cierre: la columna "Perpetual" de E5 confirma que los perpetuos ya cotizan esos niveles más bajos (NVDA +9,34%, MU +0,02% contra +11,85% y +7,56% de cierre).
- El funding de BTC es positivo pero mínimo (0,0028%–0,0098% según venue): no hay prima de largos pagando caro. ANT sigue con funding negativo fuerte (−0,0138% a −0,0580%).
- Se contradicen el OI de BTC según A1 (+1,20%) y según A3 (−2,78%, 788,35 K BTC): por eso no se cita dirección del OI de BTC hoy. El OI total del mercado sí es consistente: +4,66%, 96,03 B.
- Advertencias de dato: Options OI con +837,47% es defecto del sitio y no se cita (para opciones, ver E4); la fila ETF de hoy no está publicada y no es flujo cero.
- Las etiquetas `Smart Money Sentiment` y `Whale bias` son etiqueta del sitio, contradictoria entre paneles: no citable como dirección. Lo citable son los ratios numéricos.

## A1 · Panorama global

- URL: https://www.coinglass.com/
- Captura: 2026-12-17T22:10:44 UTC

**Barra superior:** 24h Volume $190.598.954.853 (+1,36%) · Open Interest $96.026.929.737 (+4,66%) · 24h Liquidation $477.692.146 (−7,81%) · 24h Long/Short 50,36%/49,64%

**Índices:** Open Interest 96,04 B (+4,62%) · Liquidation 477,69 M (−7,81%) · AVG RSI 58,43 (NEUTRAL) · Altcoin Season Index 72 (NEUTRAL) · Gold Futures +1,00% $3.694,85 · U.S. Dollar Index −0,53% $105,740 · Bitcoin Dominance −0,02% 54,38% · Bitcoin Exchange Balance −30,30 K (2,59 M) · Fear & Greed Index 9 (Extreme Fear)

**Derivados:** Open Interest +4,65% $96,02 B · Futures Volume (24h) +1,36% $190,60 B · 24h Liquidation −7,80% $477,76 M · **Options Open Interest +837,47% $37,79 B** (cambio artefacto, no citable) · CME BTC Open Interest +4,95% $4,96 B

**Funding (panel):** Binance BTC/USDT (USDⓈ-M) 0,0036%

**Long/Short (panel):** Binance BTC/USDT Top Trader (Positions) 1,95 (−0,51%) · Binance BTC/USDT Top Trader (Accounts) 2,46 (−31,52%) · OKX BTC Longs/Shorts (Accounts) 2,18 (−26,35%) · Binance BTC/USDT Longs/Shorts (Accounts) 2,19 (−31,14%)

**Top Gainers (4h):** 1 BLESS $0,010119 +35,03% · 2 O $1,0784 +28,88% · 3 SIREN $0,01111 +12,26% · 4 TAKE $0,05766 +11,90% · 5 SKY $0,04849 +10,13%

**OI Change(%) (4h):** 1 GLDX $195,17 K +65,10% · 2 RGTI $138,92 K +38,67% · 3 O $43,81 M +30,34% · 4 QUBT $183,13 K +27,79% · 5 SKY $31,88 M +22,89%

### Top 20 por Open Interest

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $45810.6 | +4.10% | 0.0056% | $68.78B | -9.38% | $922.64B | $36.11B | -0.54% | +1.20% | $193.49M |
| 2 | ETH | $1487.67 | +10.07% | 0.0077% | $39.43B | +19.51% | $182.10B | $20.00B | -0.11% | +11.99% | $143.81M |
| 3 | SOL | $57.71 | +6.42% | 0.0092% | $5.18B | +13.56% | $34.46B | $3.23B | -0.35% | +5.31% | $12.24M |
| 4 | HYPE | $64.043 | +2.46% | 0.0073% | $1.99B | +5.91% | $15.95B | $2.64B | -1.65% | +6.55% | $3.44M |
| 5 | ANT | $137.77 | +3.94% | -0.0140% | $1.97B | -28.77% | $469.37B | $1.74B | -0.46% | +9.33% | $3.32M |
| 6 | XAU | $3702.42 | +1.09% | -0.0000% | $3.64B | -9.14% | - | $1.49B | -0.01% | -0.38% | $3.81M |
| 7 | NVDA | $136.15 | +9.84% | 0.0016% | $4.05B | +35.46% | $3.31T | $1.45B | -1.92% | -1.65% | $5.05M |
| 8 | ZEC | $675.96 | +6.60% | 0.0077% | $3.80B | -4.79% | $11.52B | $1.39B | -1.58% | +2.86% | $6.13M |
| 9 | XRP | $0.7778 | +6.24% | 0.0066% | $2.02B | +5.67% | $49.67B | $1.30B | -1.44% | +4.55% | $3.79M |
| 10 | SOXL | $42.71 | +16.47% | 0.0003% | $9.26B | +7.55% | $7.03B | $1.03B | -3.00% | +13.79% | $14.36M |
| 11 | BNB | $445.48 | +3.84% | 0.0061% | $540.02M | -4.67% | $58.57B | $883.86M | -0.67% | +8.07% | $668.46K |
| 12 | SPCX | $151.53 | +2.66% | 0.0013% | $530.55M | -24.26% | $2.07T | $627.97M | -0.42% | +1.81% | $612.93K |
| 13 | GOOGL | $278.74 | +4.44% | 0.0026% | $482.93M | +27.38% | $3.38T | $585.47M | -0.91% | +13.50% | $10.19K |
| 14 | DOGE | $0.0471 | +7.61% | 0.0085% | $960.97M | +0.04% | $7.40B | $562.09M | -0.32% | +0.45% | $2.00M |
| 15 | XAUT | $3681.74 | +1.06% | 0.0037% | $214.63M | -6.93% | $2.76B | $544.40M | -0.08% | +0.48% | $64.99K |
| 16 | NEAR | $2.305 | +2.90% | 0.0044% | $593.28M | -20.26% | $3.03B | $538.16M | -0.56% | +0.30% | $692.79K |
| 17 | MU | $814.33 | +0.31% | 0.0011% | $2.85B | +39.37% | $975.83B | $513.05M | -4.17% | +1.00% | $3.70M |
| 18 | SP500 | $7189.9 | +2.98% | 0.0006% | $426.97M | -14.72% | - | $458.16M | +0.07% | -2.22% | $53.10K |
| 19 | XAG | $43.52 | +2.26% | 0.0042% | $1.06B | -11.99% | - | $422.62M | -0.22% | +2.10% | $825.69K |
| 20 | SNDK | $93.04 | +0.40% | 0.0042% | $3.74B | +15.33% | $109.90B | $401.77M | -2.89% | +1.76% | $6.28M |

### ETF Net Inflow (BTC) · 10 filas completas

| Time(UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-17 | - | - | - | - | - | - | - | - | - | - | - | - | 0 |
| 2026-12-16 | -517.15 | -2.73K | -3.11K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -6.36K |
| 2026-12-15 | 0 | -3.08K | -2.44K | - | 0 | 0 | +28.44 | 0 | 0 | 0 | 0 | 0 | -5.49K |
| 2026-12-14 | -1.01K | -3.23K | -2.43K | - | -69.36 | 0 | 0 | 0 | 0 | 0 | +781.92 | -117.71 | -6.07K |
| 2026-12-11 | 0 | -1.62K | -2.59K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | -4.20K |
| 2026-12-10 | -620.98 | +809.46 | -817.40 | 0 | -172.61 | 0 | -73.41 | +93.25 | +109.12 | +15.87 | 0 | -152.77 | -809.47 |
| 2026-12-09 | 0 | +1.29K | +2.75K | 0 | -131.06 | 0 | -73.99 | 0 | 0 | 0 | -88.78 | 0 | +3.74K |
| 2026-12-08 | -232.09 | +2.87K | +6.29K | 0 | -37.98 | 0 | 0 | 0 | 0 | 0 | -65.41 | 0 | +8.82K |
| 2026-12-07 | 0 | -2.58K | +7.34K | +646.50 | 0 | - | +73.27 | 0 | 0 | 0 | 0 | -866.31 | +4.61K |
| 2026-12-04 | -213.91 | -10.00K | 0 | +126.83 | -198.77 | 0 | 0 | 0 | 0 | 0 | +81.40 | +66.26 | -10.14K |
| 2026-12-03 2024-01-11 (acumulado) | -457.89K | +738.78K | +176.60K | +32.09K | +38.16K | +5.00K | +13.03K | +9.54K | +5.55K | +2.16K | +33.99K | +12.74K | +609.76K |
| Total | -460.48K | +720.51K | +181.60K | +32.86K | +37.55K | +5.00K | +12.99K | +9.64K | +5.66K | +2.18K | +34.70K | +11.67K | +593.86K |

La fila de 2026-12-17 trae todos los fondos en 0/`-`: **fila sin publicar**, no flujo cero.

## A2 · Volumen

- URL: https://www.coinglass.com/volume
- Captura: 2026-12-17T22:11:05 UTC

**Overview 24h:** Futures Volume $190,60 B (+1,36%) · Spot Volume $17,08 B (−2,85%) · BTC Futures Volume $68,78 B (−9,38%; 36,09% del volumen de futuros) · BTC Spot Volume $5,56 B (−17,36%; 32,53% del volumen spot)

El cambio 24 h del Spot Volume (−2,85%) está dentro de ±100%: se cita.

**Ranking de futuros 24h:** BTC 68,79 B (36,09%) · ETH 39,43 B (20,69%) · SOXL 9,26 B (4,86%) · SOL 5,18 B (2,72%) · NVDA 4,05 B (2,12%) · ZEC 3,80 B (2,00%) · SNDK 3,74 B (1,96%) · XAU 3,64 B (1,91%) · MU 2,85 B (1,49%) · XRP 2,02 B (1,06%)

**Volume Gainers (30d):** 1 ANTX +70079,25% · 2 IVV +10219,08% · 3 ANT +8257,80% · 4 FIGHT +8239,78% · 5 CCJ +5310,43% · 6 EDEN +4929,59% · 7 POWER +3729,97% · 8 IGV +3007,74% · 9 ZETA +2595,70% · 10 FRAX +2304,82%

## A3 · Open Interest BTC

- URL: https://www.coinglass.com/open-interest/BTC
- Captura: 2026-12-17T22:11:24 UTC

| Exchange | OI (BTC) | OI (USD) | Share | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|
| Total | 788.35K BTC | $36.12B | 100.00% | -0.01% | +0.07% | -0.89% | -2.78% | 1.90 | 3.91% |
| 1 Binance | 163.85K BTC | $7.50B | 20.77% | -0.13% | -0.18% | -0.75% | -1.77% | -- | 0.81% |
| 2 CME Institutional | 108.30K BTC | $4.96B | 13.73% | 0.00% | 0.00% | 0.00% | +0.81% | -- | 0.54% |
| 3 MEXC | 90.59K BTC | $4.15B | 11.48% | +0.05% | +0.59% | +0.72% | +3.08% | -- | 0.45% |
| 4 Bybit | 79.00K BTC | $3.62B | 10.01% | +0.25% | -0.02% | -1.71% | -7.41% | -- | 0.39% |
| 5 Gate | 78.06K BTC | $3.58B | 9.90% | -0.64% | -0.80% | -3.35% | -4.43% | -- | 0.39% |
| 6 Hyperliquid On-chain | 47.19K BTC | $2.16B | 5.98% | +0.86% | +1.96% | -0.52% | -6.70% | -- | 0.23% |
| 7 OKX | 45.19K BTC | $2.07B | 5.73% | -0.10% | -0.13% | -0.47% | -4.67% | -- | 0.22% |
| 8 Deribit Coin-margined | 38.99K BTC | $1.79B | 4.95% | +0.22% | +0.68% | -0.32% | +1.17% | -- | 0.19% |
| 9 Bitget | 23.69K BTC | $1.09B | 3.00% | +0.04% | +0.18% | -0.07% | +1.72% | -- | 0.12% |
| 10 WhiteBIT | 21.68K BTC | $993.26M | 2.75% | -0.20% | -0.38% | -1.00% | -5.57% | -- | 0.11% |
| 11 BingX | 21.10K BTC | $966.49M | 2.67% | +0.21% | -0.36% | -7.85% | -20.55% | -- | 0.10% |
| 12 KuCoin | 13.10K BTC | $600.16M | 1.66% | -0.15% | +0.14% | +0.86% | -4.75% | -- | 0.07% |
| 13 Crypto.com | 11.15K BTC | $512.69M | 1.41% | -0.00% | -0.01% | -0.03% | -0.33% | -- | 0.06% |
| 14 Hotcoin | 10.69K BTC | $489.66M | 1.35% | 0.00% | 0.00% | +5.43% | +3.48% | -- | 0.05% |
| 15 Bitfinex | 9.80K BTC | $449.02M | 1.24% | -0.00% | +0.00% | -0.13% | -1.15% | -- | 0.05% |
| 16 Bitunix | 8.68K BTC | $397.33M | 1.10% | -0.28% | -1.37% | -7.17% | -6.45% | -- | 0.04% |
| 17 Aster On-chain | 5.66K BTC | $259.12M | 0.71% | -0.11% | +0.17% | -0.12% | -3.24% | -- | 0.03% |
| 18 Lighter On-chain | 3.93K BTC | $179.79M | 0.49% | +0.21% | +0.93% | +2.48% | -5.83% | -- | 0.02% |
| 19 Kraken | 3.11K BTC | $142.39M | 0.39% | -0.27% | +0.29% | +0.97% | -3.90% | -- | 0.02% |
| 20 LBank | 3.10K BTC | $141.79M | 0.39% | +0.09% | +0.39% | +1.54% | -3.49% | -- | 0.02% |
| 21 HTX | 1.34K BTC | $61.51M | 0.17% | -0.08% | +0.53% | +2.45% | -1.12% | -- | <0.01% |
| 22 dYdX On-chain | 159.90 BTC | $7.32M | 0.02% | +0.17% | +0.16% | +1.62% | -17.85% | -- | <0.01% |

**Verificación aritmética:** suma de OI por exchange = $36,12 B vs total declarado $36,12 B (0,00%, dentro de 0,5%). Suma de cuotas = 99,89% (dentro de 1 punto). **Concentración en un solo venue:** ninguna; el mayor cambio 24 h es BingX −20,55%, por debajo de ±30%.

## A4 · Funding Rate

- URL: https://www.coinglass.com/FundingRate
- Captura: 2026-12-17T22:11:42 UTC

| Symbol | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance* | OKX* | Bybit* | Hotcoin* |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC Predicted | 0.0036% | 0.0082% | 0.0059% | 0.0098% | 0.0035% | 0.0082% | 0.0052% | 0.0032% | 0.0028% | 0.0062% | 0.0036% | - | 0.0060% | 0.0037% | 0.0047% | -0.0000% |
| ETH | 0.0100% | 0.0077% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0073% | 0.0100% | 0.0100% | -0.0106% | 0.0100% | - | 0.0100% | 0.0044% | 0.0097% | 0.0150% |
| SOL | 0.0100% | 0.0100% | 0.0073% | 0.0100% | 0.0100% | 0.0100% | 0.0054% | 0.0100% | 0.0062% | 0.0100% | 0.0100% | - | 0.0100% | 0.0100% | 0.0011% | 0.0081% |
| HYPE | 0.0050%* | 0.0063% | 0.0100% | 0.0050%* | 0.0050%* | 0.0050%* | 0.0013%* | 0.0050% | 0.0050%* | 0.0050%* | 0.0050%* | - | - | 0.0100% | 0.0050%* | - |
| ANT | -0.0138% | - | -0.0235% | -0.0319% | - | - | 0.0000% | - | -0.0580% | - | - | -0.0000%* | - | - | - | - |
| XAU | 0.0000% | 0.0000% | 0.0000% | - | 0.0000% | - | 0.0000% | 0.0001% | 0.0000% | - | - | - | - | - | - | - |
| NVDA | 0.0024% | 0.0000% | 0.0000% | 0.0000% | - | - | 0.0000% | 0.0000% | 0.0000% | - | 0.0023% | 0.0006%* | - | - | - | - |
| ZEC | 0.0096% | 0.0046% | 0.0100% | 0.0100% | 0.0096% | 0.0100% | 0.0069% | 0.0100% | 0.0100% | 0.0100% | 0.0096% | - | - | - | - | - |
| XRP | 0.0100% | 0.0100% | 0.0086% | -0.0227% | 0.0100% | 0.0100% | 0.0050% | -0.0150% | 0.0100% | 0.0100% | 0.0100% | - | 0.0100% | 0.0086% | -0.0030% | 0.0053% |
| SOXL | 0.0000% | 0.0000% | 0.0000% | 0.0122% | 0.0000% | - | 0.0000% | 0.0006% | 0.0000% | - | 0.0000% | 0.0006%* | - | - | - | - |
| BNB | 0.0016% | 0.0100% | 0.0100% | 0.0049% | 0.0014% | 0.0100% | 0.0100% | -0.0002% | 0.0088% | 0.0089% | 0.0016% | - | 0.0000% | - | - | - |
| SPCX | 0.0000% | 0.0000% | 0.0000% | 0.0596% | 0.0000% | - | 0.0000% | -0.0002% | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| GOOGL | 0.0000% | 0.0000% | 0.0056% | 0.0668% | 0.0000% | - | 0.0000% | 0.0008% | 0.0000% | - | 0.0000% | 0.0010%* | - | - | - | - |
| DOGE | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | 0.0073% | 0.0100% | 0.0100% | 0.0100% | 0.0100% | - | 0.0057% | 0.0100% | 0.0100% | 0.0038% |
| XAUT | 0.0050%* | - | 0.0044%* | -0.0017%* | 0.0050%* | - | 0.0000% | 0.0050% | 0.0050%* | 0.0050%* | - | - | - | - | - | - |
| NEAR | 0.0100% | -0.0007% | 0.0013% | 0.0100% | 0.0100% | 0.0100% | -0.0092% | 0.0100% | 0.0072% | 0.0100% | - | - | 0.0100% | - | 0.0100% | - |
| MU | 0.0000% | 0.0000% | 0.0000% | 0.0432% | 0.0000% | - | 0.0000% | 0.0003% | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| SP500 | - | - | - | - | - | - | - | - | 0.0000% | - | - | 0.0006%* | - | - | - | - |
| XAG | 0.0035%* | 0.0125% | 0.0029%* | 0.0460%* | - | - | 0.0029%* | 0.0003% | 0.0070%* | - | - | - | - | - | - | - |
| SNDK | 0.0007% | 0.0000% | 0.0261% | 0.0571% | 0.0007% | - | 0.0000% | 0.0013% | 0.0000% | - | - | 0.0006%* | - | - | - | - |

## A5 · Long/Short Ratio

- URL: https://www.coinglass.com/LongShortRatio
- Captura: 2026-12-17T22:12:01 UTC

**Paneles de cabecera:**

| Panel | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| 1 | 2.19 Bullish | 2.46 Bullish | 1.93 Bullish | Extremely Bearish |
| 2 | 2.18 Bullish | 0.35 Extremely Bearish | 0.35 Extremely Bearish | Bearish |
| 3 | 2.18 Bullish | 2.18 Bullish | 0.98 Neutral | Extremely Bearish |

Las etiquetas `Smart Money Sentiment`, `Whale bias` y `Extremely Bullish/Bearish` son **etiqueta del sitio, contradictoria entre paneles: no citable como dirección**.

**Ranking por activo** (no es `<table>`; leído con `__txt`, 20 filas):

| # | Activo | Precio | 24h% | L/S (5m) | Long% | Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $45794.5 | +4.14% | 0.9782 | 49.45% | 50.55% | Extremely Bearish | 2.19 | Bearish | 2.18 | Extremely Bearish |
| 2 | ETH | $1486.66 | +10.09% | 0.5926 | 37.21% | 62.79% | Bearish | 1.43 | Bearish | 1.93 | Extremely Bearish |
| 3 | SOL | $57.69 | +6.50% | 0.587 | 36.99% | 63.01% | Extremely Bearish | 2.87 | Extremely Bearish | 3.20 | Extremely Bearish |
| 4 | HYPE | $63.955 | +2.27% | 2.4495 | 71.01% | 28.99% | Bearish | 1.97 | Neutral | 2.34 | Extremely Bearish |
| 5 | ANT | $137.86 | +3.92% | 1.0812 | 51.95% | 48.05% | Bullish | 0.21 | - | - | Extremely Bullish |
| 6 | XAU | $3703.06 | +1.11% | 0.5298 | 34.63% | 65.37% | Bearish | 1.81 | Extremely Bearish | 2.25 | - |
| 7 | NVDA | $136.31 | +9.97% | 0.8413 | 45.69% | 54.31% | Extremely Bullish | 2.76 | Extremely Bearish | 3.58 | Extremely Bearish |
| 8 | ZEC | $675.01 | +6.94% | 1.4044 | 58.41% | 41.59% | Extremely Bullish | 0.87 | Bullish | 1.52 | - |
| 9 | XRP | $0.778 | +6.24% | 0.9062 | 47.54% | 52.46% | Extremely Bearish | 2.22 | Bearish | 2.59 | Extremely Bearish |
| 10 | SOXL | $42.78 | +16.84% | 0.7129 | 41.62% | 58.38% | Extremely Bullish | 1.20 | Bearish | 1.28 | - |
| 11 | BNB | $445.14 | +3.86% | 1.5151 | 60.24% | 39.76% | Extremely Bearish | 2.26 | Bullish | 2.65 | - |
| 12 | SPCX | $151.57 | +2.66% | 0.5891 | 37.07% | 62.93% | Bearish | 1.53 | Bearish | 1.46 | Extremely Bearish |
| 13 | GOOGL | $278.81 | +4.46% | 0.4592 | 31.47% | 68.53% | Extremely Bearish | 5.63 | Extremely Bearish | 8.27 | Extremely Bearish |
| 14 | DOGE | $0.04707 | +7.64% | 0.4671 | 31.84% | 68.16% | Bearish | 1.76 | Extremely Bearish | 2.84 | Extremely Bearish |
| 15 | XAUT | $3681.9 | +1.07% | 0.9865 | 49.66% | 50.34% | Extremely Bullish | 0.86 | - | - | - |
| 16 | NEAR | $2.304 | +3.04% | 1.0674 | 51.63% | 48.37% | Bullish | 1.08 | Bullish | 1.46 | - |
| 17 | MU | $816.32 | +0.51% | 0.5733 | 36.44% | 63.56% | Bullish | 1.05 | Bullish | 1.09 | Extremely Bearish |
| 18 | XAG | $43.53 | +2.33% | 0.2907 | 22.52% | 77.48% | Extremely Bearish | 3.43 | Bearish | 3.15 | - |
| 19 | SNDK | $93.17 | +0.70% | 0.8783 | 46.76% | 53.24% | Extremely Bullish | 1.24 | Bearish | 1.17 | Extremely Bearish |
| 20 | QQQ | $665.17 | +3.75% | 1.2548 | 55.65% | 44.35% | Extremely Bearish | 1.54 | Neutral | 1.82 | - |

Long/Short global (barra superior de A1): 50,36% / 49,64%.

## A6 · Fear & Greed

- URL: https://www.coinglass.com/pro/i/FearGreedIndex
- Captura: 2026-12-17T22:12:19 UTC

| Régimen | Días | % |
|---|---|---|
| Extreme Fear | 447 | 13.89% |
| Fear | 1012 | 31.44% |
| Neutral | 821 | 25.50% |
| Greed | 790 | 24.54% |
| Extreme Greed | 149 | 4.63% |

Total: 3.219 días. El valor actual (**9, Extreme Fear**) viene de A1: no está en el DOM de esta página. Nota de método: `__head(18,30)` devuelve la barra lateral de categorías, no el panel; se lee con `__txt('Extreme Fear')`.

## A7 · Coinbase Premium

- URL: https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index
- Captura: 2026-12-17T22:12:37 UTC

**Current Premium:** −0,14% (variación −0,03%) · 30D Average −0,12% (+0,02%) · 1-Year Average −0,07% (−0,07%) · **1-Year Percentile 7,95%** · **Z-Score (1Y) −1,4 ("Relatively Low")** · **Negative Streak 85 días, desde 2026-09-22**

**Distribución histórica:** Negative 38,40% (384 días) · Near-Zero 44,10% (441 días) · Positive 17,50% (175 días)

**Historical Premium Extremes (20 filas):**

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | -0.27% | $77,782.75 | -23.74% |
| 2025-01-01 | -0.24% | $93,347.6 | +12.20% |
| 2026-10-31 | -0.24% | $77,180.42 | -23.19% |
| 2026-11-21 | -0.23% | $58,815.33 | - |
| 2026-02-05 | -0.23% | $72,998 | -6.70% |
| 2025-01-02 | -0.22% | $94,383.59 | +8.51% |
| 2026-11-22 | -0.22% | $60,086 | - |
| 2026-11-01 | -0.20% | $77,423.98 | -23.10% |
| 2024-10-26 | -0.20% | $66,564.51 | +47.30% |
| 2026-02-06 | -0.19% | $62,788.28 | +7.12% |
| 2026-06-04 | -0.19% | $64,018.86 | -2.34% |
| 2024-06-29 | -0.19% | $60,312.36 | +13.15% |
| 2026-12-04 | -0.19% | $52,753.09 | - |
| 2024-12-30 | -0.19% | $93,563.35 | +8.26% |
| 2024-12-31 | -0.18% | $92,620.7 | +12.02% |
| 2026-11-03 | -0.18% | $76,674.12 | -23.24% |
| 2024-12-29 | -0.18% | $95,125.59 | +7.29% |
| 2025-10-11 | +0.18% | $112,976.01 | -7.34% |
| 2026-05-28 | -0.18% | $74,316.71 | -19.26% |
| 2026-01-31 | -0.18% | $84,110.99 | -21.80% |

## Verificación cruzada entre páginas

| Métrica | A1 (barra) | Otra página | Divergencia |
|---|---|---|---|
| Liquidaciones 24h | $477,69 M | C1 $477,70 M | 0,00% ✓ |
| Volumen futuros 24h | $190,60 B | A2 $190,60 B | 0,00% ✓ |
| OI BTC | $36,11 B | A3 $36,12 B | 0,03% ✓ |
| OI BTC cambio 24h | +1,20% | A3 −2,78% | **signos opuestos → anomalía** |
| Flujo ETF último día | −6,36 K BTC | E1 −6,36 K BTC | 0,00% ✓ |
| Bitcoin Exchange Balance | 2,59 M BTC | E3 (suma de los 12 venues listados) ≈ 2,58 M BTC | ✓ |
| CME BTC Open Interest | $4,96 B | A3 CME Institutional $4,96 B · E2 18.931 contratos (otra unidad, no comparable) | ✓ |

Ninguna sección de este archivo recomienda operaciones, precios objetivo, entradas ni salidas.
