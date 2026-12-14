---
schema: 3
doc: mercado
fecha: 2026-12-10
captura_utc_inicio: 2026-12-10T21:36
captura_utc_fin: 2026-12-10T21:40
btc_precio: 47524
viewport: 1600x1200
btc_24h_pct: -5.09
btc_funding_pct: 0.0067
btc_dominance_pct: 55.28
fear_greed: 4
avg_rsi: 44.48
altcoin_season_index: 70
vol_futuros_24h: 186960000000
vol_spot_24h: 16030000000
vol_btc_futuros_24h: 68540000000
vol_btc_spot_24h: 6010000000
oi_total: 91510212539
oi_total_24h_pct: -4.22
oi_btc_total: 35800000000
oi_btc_24h_pct: -6.40
oi_venue_anomalo: dYdX On-chain
oi_venue_anomalo_pct: 80.66
options_oi: 36940000000
options_oi_24h_pct: null
long_short_global: 0.9261
coinbase_premium_pct: -0.06
coinbase_premium_30d_pct: -0.13
coinbase_premium_zscore: -0.42
coinbase_premium_percentil_1y: 35.34
coinbase_racha_negativa_dias: 78
etf_ultimo_dia: 2026-12-09
etf_flujo_ultimo_dia_btc: 3740
etf_fondo_mayor_salida: BITB
etf_fondo_mayor_salida_btc: -131.06
etf_dias_negativos_ultimos_10: 5
etf_fila_hoy_publicada: false
anomalias:
  - "A1: Options Open Interest se publica sin cambio 24h en el panel; options_oi_24h_pct va null (no es artefacto de panel, el dato simplemente no se muestra)"
  - "A3: dYdX On-chain con OI 24h +80.66% (242.87 BTC, 0.03% de cuota) — concentracion en un solo venue, no citable como evidencia"
  - "A1/A5: etiquetas Smart Money Sentiment y Whale bias contradictorias entre paneles (BTC: Retail 2.04 / Whale Account 2.40 / Whale Position 1.66, todas Bullish, y Smart Money Sentiment Extremely Bearish en el mismo panel) — no citables como direccion"
  - "A6: el valor actual del Fear & Greed no esta en el DOM de /pro/i/FearGreedIndex; se toma de A1 (=4), segun metodo"
# Cambios de schema 2 -> 3: cvd_1d_* y cvd_1d_divergencia_* se eliminan (la vista 1D media ~150 dias);
# cvd_15m_* ahora tiene ventana explicita; se agregan cvd_1h_*, cvd_4h_*, footprint_4h_*, libro_agregado_*,
# muros_*_por_venue, liqmap_*, liqlevels_*, liq_1h_share_24h, etf_fila_hoy_publicada, options_oi*, viewport;
# oc_mvrv_zscore se elimina y entra oc_addresses_in_loss; libro_*_1pct pasa a llamarse libro_binance_*_1pct
# y se agregan las vistas libro_futagg_*, libro_spotagg_*, libro_coinbase_*; entran liqmap_liquidado_24h*,
# liq_top50_piso, liq_24h_entra_top50; desde 2026-11-23 todas las horas del frontmatter estan en UTC
# (antes, por error, en UTC-3) y entran liqlevels_fuerza_*_total_tier.
---

# CoinGlass · Mercado · 2026-12-10

- **Hora local de captura (UTC-3):** 18:36 – 18:40
- **Ventana UTC:** 2026-12-10T21:36 / 2026-12-10T21:40
- **Metodo:** extraccion por JavaScript sobre el DOM, viewport 1600x1200, sesion de CoinGlass iniciada. Sin capturas de pantalla, sin OCR, sin API interna.
- **Anomalias:** 4 (ver frontmatter). Ningun dato marcado como anomalia o como concentracion en un solo venue se usa como evidencia en la sintesis.

## Para el War Room

- **BTC $47.524, −5,09% en 24 h.** Dia de liquidacion amplia: BTC pierde el area de $50k y el indice Fear & Greed marca **4 (Extreme Fear)**, uno de los registros mas bajos de su historia: el regimen Extreme Fear ocupa solo el 13,70% de los dias registrados (440 de ~3.212).
- **ETF spot de BTC — ultimo dia publicado 2026-12-09: +3.740 BTC de entrada neta.** La fila de hoy todavia no esta publicada. De los 9 dias publicados visibles, **5 fueron negativos**; el fondo que mas drena en el ultimo dia es **BITB (−131,06 BTC)**, y en la semana previa el drenaje grande fue **IBIT** (−10,00K el 12-04 y −7,14K el 12-03).
- **Coinbase Premium −0,06%**, percentil 1 año 35,34%, Z-score −0,42 ("Normal"), con **78 dias consecutivos en negativo desde el 2026-09-22**: la demanda institucional estadounidense sigue ausente, pero el premium de hoy no esta en zona extrema (el extremo historico es −0,27%).
- **Dominancia de BTC 55,28% (−1,72%)** y **Altcoin Season Index 70 (NEUTRAL)**: la caida no esta rotando hacia BTC como refugio, es venta generalizada.
- **Acciones y semis en la tabla de OI:** NVDA $125,93 **−4,88%**, MU $708,22 **−3,95%**, SNDK $85,34 **−8,66%**, SKHYNIX $918,11 **−5,61%**, GOOGL $272,03 **−3,89%**, y **SOXL $30,68 −15,04%** (el ETF apalancado de semis es el instrumento mas castigado del tablero). MSTR, COIN, CRCL, BMNR, IREN y CRWV no aparecen hoy en el top 20 por OI.
- **Contexto macro del panel:** oro futuros −3,80% ($3.686,92), plata −7,61% ($43,46), S&P500 −2,94% ($7.044,3), **U.S. Dollar Index +1,05% ($105,410)**: dolar arriba y todo lo demas abajo, incluidos los metales.
- **Volumen 24 h:** futuros $186,96B (−13,76%), spot $16,03B (−24,86%). El volumen **cae** mientras el precio cae: no hay capitulacion con volumen expansivo en el agregado de 24 h.

## Sintesis de mercado

- Lo que coincide: precio, sentimiento y amplitud apuntan al mismo lado. BTC −5,09%, Fear & Greed 4, dominancia bajando, AVG RSI 44,48 y 18 de los 20 activos del top de OI en rojo.
- Lo que se contradice: el flujo ETF del ultimo dia publicado (+3.740 BTC) y los dos dias previos (+8,82K el 12-08, +4,61K el 12-07) son **entradas**, no salidas. El canal institucional via ETF estuvo comprando hasta el 12-09 mientras el precio seguia bajando. Esa divergencia es el dato del dia.
- Segunda contradiccion: el Coinbase Premium lleva 78 dias negativo pero su percentil 1 año es 35,34% y su Z-score −0,42, es decir **ordinario**. La racha es larga, la magnitud es tibia. No se puede leer como panico estadounidense.
- Tercera: el volumen de futuros y spot cae a dos digitos en 24 h. Una caida de −5% con volumen contrayendose se parece mas a ausencia de bid que a venta masiva.
- Funding de BTC apenas positivo (0,0067% en el agregado, Binance 0,0087%): los largos todavia pagan, pero sin extremo. No hay apalancamiento eufórico que purgar por el lado del costo de carry.
- OI total −4,22% y OI de BTC en USD −6,40%: hay desapalancamiento, pero en monedas el OI de BTC solo cae −1,99% (A3). La diferencia es precio, no cierre de posiciones. El OI nominal en BTC se mantiene: **nadie esta saliendo, estan perdiendo**.
- Advertencia de dato: BingX reporta OI 24h −27,36% y 4h −22,91% con cuota de 2,37%. Esta por debajo del umbral de ±30% y por eso no se marca como concentracion, pero es el venue con el movimiento mas violento del tablero y conviene vigilarlo.
- Advertencia de dato: dYdX On-chain +80,66% en 24 h sobre una base de 242,87 BTC. Marcado como concentracion en un solo venue y excluido de toda lectura.

## A1 · Panorama global

- **URL:** https://www.coinglass.com/
- **Captura:** 2026-12-10T21:36 UTC

**Barra superior:** 24h Volume $186.930.778.015 (−13,77%) · Open Interest $91.510.212.539 (−4,22%) · 24h Liquidation $377.746.612 (−36,92%) · 24h Long/Short 48,08%/51,92%

**Indices:** Open Interest 91,50B (−4,23%) · Liquidation 377,75M (−36,92%) · AVG RSI 44,48 (NEUTRAL) · Altcoin Season Index 70 (NEUTRAL) · Gold Futures −3,80% $3.686,92 · U.S. Dollar Index +1,05% $105,410 · Bitcoin Dominance −1,72% 55,28% · Bitcoin Exchange Balance −1,14K → 2,61M · **Fear & Greed Index 4 (Extreme Fear)**

**Derivados:** Open Interest −4,22% $91,51B · Futures Volume (24h) −13,77% $186,93B · 24h Liquidation −36,92% $377,75M · **Options Open Interest $36,94B (sin cambio 24h publicado)** · CME BTC Open Interest +0,00% $4,62B

**Funding (panel):** Binance BTC/USDT (USDⓈ-M) 0,0087% · Binance BTC/USD (Token-M) 0,0066% · Bybit BTC/USDT (Token-M) 0,0046% · OKX BTC/USDT (USDⓈ-M) 0,0033%

**Long/Short (panel):** Binance BTC/USDT Top Trader Long/Short (Positions) 1,67 (+7,98%) · Binance BTC/USDT Top Trader Long/Short (Accounts) 2,4 (+51,19%) · OKX BTC Longs/Shorts (Accounts) 2,02 (+41,26%) · Binance BTC/USDT Longs/Shorts (Accounts) 2,04 (+42,52%)

**Top Gainers (4h):** 1 NESA $0,1285 +27,23% · 2 NES $0,1296 +27,04% · 3 POWER $0,12618 +14,22% · 4 VKTX $39,78 +9,35% · 5 SHELL $0,03889 +8,63%

**OI Change % (4h):** 1 SKL $3,18M +52,44% · 2 READY $56,46K +23,32% · 3 POWER $39,59M +22,23% · 4 WOO $9,49M +20,95% · 5 NES $3,47M +17,80%

**RSI (4 hour):** 1 CHF 97,25 · 2 SHELL 91,01 · 3 WOO 82,66 · 4 USDCHF 79,55 · 5 KITE 78,63

**Liquidation (24h, panel):** 1 BTC $2,03M · 2 ETH $1,84M · 3 SOXL $1,43M · 4 SOL $655,10K · 5 SNDK $501,74K
*(Nota: estas cifras del panel lateral corresponden a una ventana corta, no al total 24 h; el total por activo esta en C1.)*

**Top 20 por Open Interest**

| # | Activo | Precio | 24h% | Funding | Vol 24h | Vol 24h% | Market Cap | OI | OI 1h% | OI 24h% | Liq 24h |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47.524 | −5,09% | 0,0067% | $68,54B | −20,60% | $949,87B | $35,79B | −0,12% | −6,40% | $201,51M |
| 2 | ETH | $1.463,91 | −2,71% | 0,0036% | $26,50B | −30,55% | $178,61B | $18,37B | −0,92% | −3,60% | $47,30M |
| 3 | SOL | $58,96 | −4,84% | −0,0007% | $4,42B | −21,00% | $34,89B | $3,34B | +0,32% | +2,98% | $8,86M |
| 4 | HYPE | $60,86 | −3,25% | 0,0055% | $1,63B | −20,03% | $15,18B | $2,32B | −0,13% | −6,28% | $1,43M |
| 5 | ZEC | $762,22 | +0,47% | −0,0010% | $5,42B | +7,42% | $12,86B | $1,44B | −1,08% | −0,90% | $6,41M |
| 6 | NVDA | $125,93 | −4,88% | 0,0084% | $4,50B | +23,68% | $3,03T | $1,37B | −0,32% | −0,55% | $10,84M |
| 7 | XAU | $3.691,83 | −3,85% | 0,0007% | $7,03B | −4,12% | — | $1,36B | +0,60% | −10,78% | $6,68M |
| 8 | XRP | $0,7901 | −2,86% | 0,0024% | $1,70B | −29,67% | $50,19B | $1,31B | −0,77% | −1,78% | $1,91M |
| 9 | ANT | $115,65 | −2,90% | −0,0056% | $1,55B | +21,70% | $435,81B | $1,13B | −0,49% | +3,80% | $2,77M |
| 10 | BNB | $444,21 | −2,50% | −0,0009% | $529,29M | −25,65% | $58,24B | $820,16M | +0,03% | −4,63% | $512,87K |
| 11 | SOXL | $30,68 | −15,04% | 0,0005% | $12,88B | +22,75% | $7,03B | $695,23M | −5,80% | −13,14% | $14,39M |
| 12 | GOOGL | $272,03 | −3,89% | 0,0063% | $442,92M | +21,60% | $3,30T | $599,12M | −0,26% | +1,46% | $264,77K |
| 13 | NEAR | $2,647 | −4,89% | −0,0113% | $831,65M | −29,94% | $3,46B | $595,92M | −1,76% | −2,33% | $1,72M |
| 14 | DOGE | $0,04763 | −2,86% | −0,0021% | $823,73M | −21,81% | $7,46B | $562,71M | −0,69% | −2,97% | $1,29M |
| 15 | SPCX | $138,27 | −0,01% | 0,0011% | $977,35M | −47,39% | $1,89T | $562,17M | −1,03% | −2,85% | $389,72K |
| 16 | XAUT | $3.674 | −3,66% | 0,0048% | $395,71M | +12,01% | $2,75B | $508,95M | −0,51% | −20,57% | $135,48K |
| 17 | SP500 | $7.044,3 | −2,94% | 0,0006% | $576,59M | +23,31% | — | $464,35M | +0,59% | −5,18% | $541,29 |
| 18 | CL | $80,94 | −1,02% | −0,0437% | $517,59M | +7,05% | — | $458,97M | −2,01% | −3,02% | $192,98K |
| 19 | MU | $708,22 | −3,95% | 0,0004% | $2,86B | +29,59% | $805,54B | $429,60M | −0,83% | −17,52% | $2,47M |
| 20 | SNDK | $85,34 | −8,66% | 0,0026% | $3,32B | −9,85% | $97,25B | $370,52M | −0,19% | −6,97% | $5,51M |

**ETF Net Inflow (BTC) — 10 filas completas**

| Time (UTC) | GBTC | IBIT | FBTC | ARKB | BITB | BTCO | HODL | BRRR | EZBC | BTCW | BTC | MSBT | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-10 | − | − | − | − | − | − | − | − | − | − | − | − | 0 |
| 2026-12-09 | 0 | +1,29K | +2,75K | 0 | −131,06 | 0 | −73,99 | 0 | 0 | 0 | −88,78 | 0 | **+3,74K** |
| 2026-12-08 | −232,09 | +2,87K | +6,29K | 0 | −37,98 | 0 | 0 | 0 | 0 | 0 | −65,41 | 0 | +8,82K |
| 2026-12-07 | 0 | −2,58K | +7,34K | +646,50 | 0 | − | +73,27 | 0 | 0 | 0 | 0 | −866,31 | +4,61K |
| 2026-12-04 | −213,91 | −10,00K | 0 | +126,83 | −198,77 | 0 | 0 | 0 | 0 | 0 | +81,40 | +66,26 | −10,14K |
| 2026-12-03 | −1,01K | −7,14K | −3,46K | −81,49 | −302,21 | 0 | 0 | 0 | −50,93 | 0 | −188,45 | +76,40 | −12,15K |
| 2026-12-02 | 0 | +3,71K | −283,23 | 0 | −108,94 | 0 | 0 | 0 | 0 | 0 | −132,40 | 0 | +3,19K |
| 2026-12-01 | +703,18 | −6,69K | +352,43 | 0 | −302,08 | 0 | 0 | 0 | 0 | 0 | +568,92 | +87,27 | −5,28K |
| 2026-11-30 | 0 | −6,84K | 0 | −225,06 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −7,06K |
| 2026-11-27 | −379,89 | −5,40K | −343,55 | −94,15 | −203,16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | −6,43K |
| 2026-11-25 / 2024-01-11 (acum.) | −457,20K | +761,13K | +180,33K | +32,49K | +39,07K | +5,00K | +13,03K | +9,54K | +5,60K | +2,16K | +33,74K | +12,58K | +637,48K |
| **Total** | −458,33K | +730,35K | +192,98K | +32,86K | +37,79K | +5,00K | +13,03K | +9,54K | +5,55K | +2,16K | +33,92K | +11,94K | **+616,80K** |

**Regla ETF aplicada:** la fila 2026-12-10 trae todos los fondos en `−`/0 → **fila sin publicar**, no flujo cero. `etf_fila_hoy_publicada: false`. El ultimo dia con al menos un fondo distinto de 0 es **2026-12-09**. Dias negativos de los 10 ultimos: **5** sobre **9 filas publicadas** (12-04, 12-03, 12-01, 11-30, 11-27); la fila del 12-10 no cuenta. Faltan en la serie las filas 12-05, 12-06 y 11-28/11-29 (fines de semana y feriados de mercado).

## A2 · Volumen

- **URL:** https://www.coinglass.com/volume
- **Captura:** 2026-12-10T21:37 UTC

**Volume Overview (24h):** Futures Volume $186,96B (−13,76%) · Spot Volume $16,03B (−24,86%) · BTC Futures Volume $68,54B (−20,60%, 36,66% del volumen de futuros) · BTC Spot Volume $6,01B (−18,11%, 37,51% del volumen spot)

**Regla Spot Volume:** el cambio 24 h del spot es −24,86%, dentro de ±100% → **citable**.

**Ranking de futuros 24 h**

| Simbolo | Volumen | Cuota |
|---|---|---|
| BTC | 68,55B | 36,67% |
| ETH | 26,50B | 14,18% |
| SOXL | 12,88B | 6,89% |
| XAU | 7,03B | 3,76% |
| ZEC | 5,42B | 2,90% |
| NVDA | 4,50B | 2,41% |
| SOL | 4,42B | 2,36% |
| SNDK | 3,32B | 1,78% |
| SOXS | 2,87B | 1,53% |
| MU | 2,86B | 1,53% |

**Crypto Volume Gainers (30d):** 1 ANT $115,53 −3,13% $1,55B +21,70% / +11.742,43% · 2 FIGHT $0,031398 +8,70% $188,75M −21,20% / +6.312,24% · 3 IVV $710 −2,15% $3,05K −82,56% / +5.200,49% · 4 IGV $97,54 −3,35% $832,08K −85,94% / +3.022,32% · 5 USD1 $0,9985 −0,01% $72,42K −67,06% / +2.590,63% · 6 MMT $0,1037 −1,71% $15,53M −7,00% / +2.228,39% · 7 ZETA $0,03222 −2,42% $231,85M −77,09% / +2.090,89% · 8 POWER $0,12579 +33,08% $333,76M +85,18% / +2.079,67% · 9 MEME $0,0003548 −1,88% $24,43M +24,12% / +1.710,12% · 10 LISTA $0,07552 −5,07% $4,14M +43,99% / +1.552,83%

**Verificacion cruzada (A1 vs A2):** volumen de futuros 24 h $186,93B (A1) vs $186,96B (A2) → divergencia 0,02%, dentro de tolerancia.

## A3 · Open Interest BTC

- **URL:** https://www.coinglass.com/open-interest/BTC
- **Captura:** 2026-12-10T21:37 UTC

| # | Exchange | OI (BTC) | OI (USD) | Cuota | 5m | 1h | 4h | 24h | Vol/OI 24h | OI/MCap |
|---|---|---|---|---|---|---|---|---|---|---|
| — | **Total** | 753,26K BTC | **$35,80B** | 100,00% | −0,01% | −0,17% | −0,46% | **−1,99%** | 1,91 | 3,77% |
| 1 | Binance | 161,14K | $7,65B | 21,37% | +0,04% | +0,17% | +0,59% | +1,04% | — | 0,81% |
| 2 | CME Institutional | 97,48K | $4,62B | 12,90% | 0,00% | 0,00% | 0,00% | 0,00% | — | 0,49% |
| 3 | MEXC | 90,18K | $4,28B | 11,96% | +0,04% | +0,06% | −0,55% | −5,60% | — | 0,45% |
| 4 | Bybit | 83,77K | $3,98B | 11,11% | +0,39% | +0,36% | +0,98% | −0,23% | — | 0,42% |
| 5 | Gate | 66,90K | $3,18B | 8,87% | −0,11% | −1,13% | −0,67% | −4,35% | — | 0,33% |
| 6 | OKX | 44,19K | $2,10B | 5,86% | −0,06% | −0,24% | +0,14% | −1,59% | — | 0,22% |
| 7 | Hyperliquid On-chain | 42,99K | $2,04B | 5,70% | −0,11% | +0,04% | +0,87% | −2,66% | — | 0,21% |
| 8 | Deribit Coin-margined | 36,24K | $1,73B | 4,82% | −0,36% | −0,26% | +0,57% | +6,81% | — | 0,18% |
| 9 | Bitget | 23,81K | $1,13B | 3,15% | −0,06% | +0,34% | +0,17% | −2,82% | — | 0,12% |
| 10 | WhiteBIT | 21,47K | $1,02B | 2,85% | +0,06% | +0,06% | +0,73% | −0,05% | — | 0,11% |
| 11 | BingX | 17,86K | $848,56M | 2,37% | −0,67% | −5,37% | −22,91% | −27,36% | — | 0,09% |
| 12 | KuCoin | 13,45K | $638,97M | 1,78% | +0,03% | −0,67% | +1,75% | −1,92% | — | 0,07% |
| 13 | Crypto.com | 11,18K | $552,91M | 1,54% | −0,01% | −0,03% | −0,05% | −1,16% | — | 0,06% |
| 14 | Hotcoin | 10,79K | $512,25M | 1,43% | 0,00% | +0,71% | +0,71% | +0,33% | — | 0,05% |
| 15 | Bitfinex | 9,12K | $433,74M | 1,21% | +0,00% | +0,01% | −0,09% | −4,37% | — | 0,05% |
| 16 | Bitunix | 6,57K | $311,86M | 0,87% | +0,54% | +0,08% | −1,52% | −11,02% | — | 0,03% |
| 17 | Aster On-chain | 5,54K | $262,96M | 0,73% | −0,04% | +0,33% | −0,24% | −1,81% | — | 0,03% |
| 18 | Lighter On-chain | 3,99K | $189,79M | 0,53% | −0,29% | −0,39% | −1,09% | +10,25% | — | 0,02% |
| 19 | LBank | 2,62K | $124,65M | 0,34% | −0,71% | +1,79% | +0,78% | +3,81% | — | 0,01% |
| 20 | Kraken | 2,56K | $121,43M | 0,33% | −0,01% | +0,67% | +7,71% | +3,79% | — | 0,01% |
| 21 | HTX | 1,30K | $61,87M | 0,17% | −0,30% | −0,49% | −0,49% | −13,47% | — | <0,01% |
| 22 | dYdX On-chain | 242,87 BTC | $11,54M | 0,03% | +0,00% | −0,08% | −0,99% | **+80,66%** | — | <0,01% |

**Verificaciones:** suma de OI por exchange = $35,801B vs total declarado $35,80B → 0,003%, dentro de 0,5%. Suma de cuotas = 99,92% → dentro de 1 punto. OI total de BTC (A3, $35,80B) vs fila BTC de A1 ($35,79B) → 0,03%, dentro de tolerancia. dYdX On-chain +80,66% en 24 h → **concentracion en un solo venue**, excluido de la sintesis.

## A4 · Funding Rate

- **URL:** https://www.coinglass.com/FundingRate
- **Captura:** 2026-12-10T21:38 UTC

Matriz de funding por activo y exchange (USDⓈ-M a la izquierda; las ultimas cuatro columnas son Token-M: Binance, OKX, Bybit, Hotcoin). `*` = marca del sitio; `−` = no listado.

| Simbolo | Binance | OKX | Bybit | KuCoin | MEXC | BingX | Gate | Bitunix | Bitget | WhiteBIT | LBank | tradeXYZ | Binance (T) | OKX (T) | Bybit (T) | Hotcoin (T) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BTC (predicted) | 0,0087% | 0,0033% | 0,0046% | 0,0087% | 0,0087% | 0,0088% | 0,0055% | 0,0093% | 0,0023% | 0,0037% | 0,0087% | − | 0,0066% | 0,0056% | 0,0055% | −0,0032% |
| ETH | 0,0050% | 0,0031% | 0,0031% | 0,0027% | 0,0048% | 0,0076% | 0,0001% | 0,0046% | 0,0075% | −0,0078% | 0,0050% | − | 0,0035% | 0,0047% | 0,0067% | −0,0008% |
| SOL | 0,0071% | 0,0010% | −0,0128% | −0,0059% | 0,0071% | 0,0071% | −0,0014% | −0,0068% | −0,0043% | −0,0189% | 0,0071% | − | 0,0003% | 0,0100% | −0,0021% | 0,0010% |
| HYPE | −0,0009%* | 0,0016% | 0,0046% | −0,0047%* | −0,0011%* | 0,0022%* | 0,0025%* | 0,0035% | 0,0024%* | 0,0050%* | −0,0009%* | − | − | 0,0100% | 0,0050%* | − |
| ZEC | −0,0011% | −0,0007% | −0,0053% | −0,0053% | −0,0010% | 0,0041% | −0,0063% | −0,0002% | 0,0039% | 0,0100% | −0,0011% | − | − | − | − | − |
| NVDA | 0,0082% | 0,0229% | 0,0148% | 0,0599% | − | − | 0,0000% | 0,0057% | 0,0257% | − | 0,0081% | 0,0027%* | − | − | − | − |
| XAU | 0,0011%* | 0,0000% | 0,0000% | − | 0,0011%* | − | 0,0000% | 0,0014% | 0,0000% | − | − | − | − | − | − | − |
| XRP | 0,0065% | 0,0042% | −0,0038% | −0,0015% | 0,0064% | 0,0064% | 0,0023% | 0,0114% | 0,0017% | 0,0100% | 0,0065% | − | 0,0100% | 0,0100% | −0,0140% | 0,0029% |
| ANT | −0,0107% | − | −0,0025% | 0,0000% | − | − | 0,0000% | − | 0,0000% | − | − | −0,0017%* | − | − | − | − |
| BNB | 0,0000% | −0,0033% | −0,0026% | 0,0100% | 0,0000% | −0,0032% | −0,0017% | 0,0006% | 0,0044% | −0,0004% | 0,0000% | − | 0,0000% | − | − | − |
| SOXL | 0,0000% | 0,0003% | 0,0000% | 0,0114% | 0,0000% | − | 0,0000% | 0,0052% | 0,0000% | − | 0,0000% | 0,0036%* | − | − | − | − |
| GOOGL | 0,0095% | 0,0023% | 0,0044% | 0,0266% | 0,0095% | − | 0,0097% | 0,0107% | 0,0174% | − | 0,0095% | 0,0006%* | − | − | − | − |
| NEAR | −0,0121% | −0,0107% | −0,0073% | 0,0069% | −0,0123% | −0,0067% | −0,0180% | −0,0133% | −0,0131% | 0,0100% | − | − | 0,0007% | − | 0,0100% | − |
| DOGE | 0,0002% | −0,0019% | −0,0110% | −0,0152% | 0,0001% | 0,0001% | −0,0045% | 0,0004% | −0,0034% | 0,0067% | 0,0002% | − | 0,0055% | 0,0053% | 0,0100% | 0,0014% |
| SPCX | 0,0000% | 0,0000% | 0,0000% | 0,0067% | 0,0000% | − | 0,0000% | −0,0002% | 0,0000% | − | − | 0,0006%* | − | − | − | − |
| XAUT | 0,0050%* | − | 0,0029%* | 0,0008%* | 0,0049%* | − | 0,0078% | 0,0045% | 0,0013%* | 0,0050%* | − | − | − | − | − | − |
| SP500 | − | − | − | − | − | − | − | − | 0,0000% | − | − | 0,0006%* | − | − | − | − |
| CL | −0,0555%* | −0,0503%* | −0,0786% | −0,0500%* | 0,0148% | − | −0,0520% | −0,0550% | −0,0423%* | − | − | −0,0107%* | − | − | − | − |
| MU | 0,0000% | 0,0000% | 0,0000% | 0,0000% | 0,0000% | − | 0,0000% | 0,0005% | 0,0000% | − | − | 0,0006%* | − | − | − | − |
| SNDK | 0,0052% | 0,0059% | 0,0000% | 0,0000% | 0,0041% | − | 0,0008% | 0,0000% | 0,0000% | − | − | 0,0006%* | − | − | − | − |

## A5 · Long/Short Ratio

- **URL:** https://www.coinglass.com/LongShortRatio
- **Captura:** 2026-12-10T21:38 UTC

**Taker Buy/Sell (4H):** Long Volume $2,67B (50%) · Short Volume $2,67B (50%)

**Encuesta del sitio ("What Is Your Current BTC Sentiment?"):** Very Bullish 36% · Bullish 23% · Neutral 14% · Bearish 13% · Very Bearish 14%

**Paneles de cabecera (BTC)**

| Venue | Retail | Whale Account | Whale Position | Smart Money Sentiment |
|---|---|---|---|---|
| Binance | 2,04 (Bullish) | 2,40 (Bullish) | 1,66 (Bullish) | 🔥 Extremely Bearish |
| OKX | 2,02 (Bullish) | 0,39 (🔥 Extremely Bearish) | 0,22 (🔥 Extremely Bearish) | Bearish |
| Bybit | 1,96 (Bullish) | 1,96 (Bullish) | 0,99 (Neutral) | 🔥 Extremely Bearish |

**Regla Smart Money / Whale bias:** `Smart Money Sentiment`, `Whale bias`, `Extremely Bullish/Bearish` son **etiquetas del sitio, contradictorias entre paneles: no citables como direccion**. Lo citable son los ratios numericos (Retail, Whale Account, Whale Position y Long/Short 5m).

**Ranking por activo (20 primeras filas; la seccion NO es `<table>`, leida con `__txt`)**

| # | Activo | Precio | 24h% | L/S (5m) | Long% | Short% | Binance Whale bias | Binance Retail | OKX Whale bias | OKX Retail | Bybit Whale bias |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | BTC | $47.471,9 | −5,50% | 1,4067 | 58,45% | 41,55% | 🔥 Ext. Bearish | 2,04 | Bearish | 2,02 | 🔥 Ext. Bearish |
| 2 | ETH | $1.462,7 | −3,20% | 1,7747 | 63,96% | 36,04% | 🔥 Ext. Bearish | 1,75 | 🔥 Ext. Bearish | 2,62 | 🔥 Ext. Bearish |
| 3 | SOL | $58,93 | −5,23% | 1,2686 | 55,92% | 44,08% | 🔥 Ext. Bearish | 3,18 | 🔥 Ext. Bearish | 3,13 | 🔥 Ext. Bearish |
| 4 | HYPE | $60,733 | −3,78% | 1,2153 | 54,86% | 45,14% | Bullish | 1,78 | Neutral | 2,11 | 🔥 Ext. Bearish |
| 5 | ZEC | $760,63 | −0,20% | 1,1542 | 53,58% | 46,42% | 🔥 Ext. Bullish | 1,08 | Bullish | 1,62 | — |
| 6 | NVDA | $125,71 | −5,72% | 1,4462 | 59,12% | 40,88% | 🔥 Ext. Bearish | 8,79 | 🔥 Ext. Bearish | 7,36 | — |
| 7 | XAU | $3.690,97 | −3,83% | 1,8466 | 64,87% | 35,13% | 🔥 Ext. Bearish | 1,75 | 🔥 Ext. Bearish | 2,22 | — |
| 8 | XRP | $0,7894 | −3,30% | 1,963 | 66,25% | 33,75% | 🔥 Ext. Bearish | 2,26 | Bullish | 2,51 | 🔥 Ext. Bearish |
| 9 | ANT | $115,54 | −3,34% | 0,7724 | 43,58% | 56,42% | Bullish | 0,38 | — | — | — |
| 10 | BNB | $443,67 | −2,85% | 3,4444 | 77,50% | 22,50% | 🔥 Ext. Bearish | 2,28 | Bearish | 1,54 | — |
| 11 | SOXL | $30,61 | −15,65% | 0,9339 | 48,29% | 51,71% | 🔥 Ext. Bearish | 5,41 | 🔥 Ext. Bearish | 5,58 | — |
| 12 | GOOGL | $271,97 | −4,01% | 1,0272 | 50,67% | 49,33% | 🔥 Ext. Bearish | 4,85 | Neutral | 7,11 | — |
| 13 | NEAR | $2,644 | −5,23% | 2,3367 | 70,03% | 29,97% | Bearish | 1,32 | Bullish | 2,40 | — |
| 14 | DOGE | $0,04757 | −3,19% | 1,6788 | 62,67% | 37,33% | Bearish | 1,81 | 🔥 Ext. Bearish | 2,92 | 🔥 Ext. Bearish |
| 15 | SPCX | $138,06 | −0,33% | 0,353 | 26,09% | 73,91% | 🔥 Ext. Bearish | 2,29 | 🔥 Ext. Bearish | 2,91 | — |
| 16 | XAUT | $3.673,07 | −3,66% | 0,3196 | 24,22% | 75,78% | 🔥 Ext. Bullish | 1,08 | — | — | — |
| 17 | CL | $80,95 | −1,04% | 1,3844 | 58,06% | 41,94% | 🔥 Ext. Bearish | 3,34 | Neutral | 1,86 | — |
| 18 | MU | $707,46 | −4,25% | 1,157 | 53,64% | 46,36% | Bearish | 1,30 | Bullish | 1,19 | — |
| 19 | SNDK | $85,19 | −9,30% | 0,9459 | 48,61% | 51,39% | 🔥 Ext. Bearish | 3,87 | 🔥 Ext. Bearish | 3,49 | — |
| 20 | XAG | $43,46 | −7,61% | 0,5432 | 35,20% | 64,80% | 🔥 Ext. Bearish | 5,03 | Bearish | 3,86 | — |

*(El ranking tiene 14 paginas; se transcribe la primera, segun metodo.)*

## A6 · Fear & Greed

- **URL:** https://www.coinglass.com/pro/i/FearGreedIndex
- **Captura:** 2026-12-10T21:39 UTC

**Valor actual: 4 — Extreme Fear** (tomado de A1; esta pagina no lo expone en el DOM).

**Distribucion historica de regimenes**

| Regimen | Dias | % |
|---|---|---|
| Extreme Fear | 440 | 13,70% |
| Fear | 1.012 | 31,51% |
| Neutral | 821 | 25,56% |
| Greed | 790 | 24,60% |
| Extreme Greed | 149 | 4,64% |

Total implicito: 3.212 dias. El regimen actual (Extreme Fear) es el **segundo menos frecuente** de los cinco.

## A7 · Coinbase Premium

- **URL:** https://www.coinglass.com/pro/i/coinbase-bitcoin-premium-index
- **Captura:** 2026-12-10T21:40 UTC

**Current Premium:** −0,06% (cambio −0,04%) · **30D Average:** −0,13% (+0,02%) · **1-Year Average:** −0,07% (−0,07%) · **1-Year Percentile:** 35,34% · **Z-Score (1Y):** −0,42 (**Normal**) · **Negative Streak:** 78 dias, desde 2026-09-22

**Distribucion historica del premium:** Negativo 38,10% (381 dias) · Cercano a cero 44,40% (444 dias) · Positivo 17,50% (175 dias)

**Historical Premium Extremes (20 filas)**

| Fecha | Premium | Precio BTC | Retorno 30D |
|---|---|---|---|
| 2026-10-30 | −0,27% | $77.782,75 | −23,74% |
| 2025-01-01 | −0,24% | $93.347,6 | +12,20% |
| 2026-10-31 | −0,24% | $77.180,42 | −23,19% |
| 2026-11-21 | −0,23% | $58.815,33 | — |
| 2026-02-05 | −0,23% | $72.998 | −6,70% |
| 2025-01-02 | −0,22% | $94.383,59 | +8,51% |
| 2026-11-22 | −0,22% | $60.086 | — |
| 2026-11-01 | −0,20% | $77.423,98 | −23,10% |
| 2024-10-26 | −0,20% | $66.564,51 | +47,30% |
| 2026-02-06 | −0,19% | $62.788,28 | +7,12% |
| 2026-06-04 | −0,19% | $64.018,86 | −2,34% |
| 2024-06-29 | −0,19% | $60.312,36 | +13,15% |
| 2026-12-04 | −0,19% | $52.753,09 | — |
| 2024-12-30 | −0,19% | $93.563,35 | +8,26% |
| 2024-12-31 | −0,18% | $92.620,7 | +12,02% |
| 2026-11-03 | −0,18% | $76.674,12 | −23,24% |
| 2024-12-29 | −0,18% | $95.125,59 | +7,29% |
| 2025-10-11 | +0,18% | $112.976,01 | −7,34% |
| 2026-05-28 | −0,18% | $74.316,71 | −19,26% |
| 2026-01-31 | −0,18% | $84.110,99 | −21,80% |

**Verificacion cruzada (A1 vs C1):** liquidaciones 24 h $377,75M (barra de A1, 21:36 UTC) vs $360,41M (C1, 21:42 UTC) → divergencia 4,81%, **por debajo del umbral del 5%**: no se registra como anomalia. Las dos cifras corresponden a momentos distintos de la corrida.
